import subprocess
import tempfile
import unittest
from pathlib import Path

from scripts.verificar_documentacion import documentos_modificados


class DocumentosModificadosTests(unittest.TestCase):
    def setUp(self):
        temporal = tempfile.TemporaryDirectory()
        self.addCleanup(temporal.cleanup)
        self.raiz = Path(temporal.name)
        self.git('init', '-q', '-b', 'main')
        self.git('config', 'user.name', 'CI')
        self.git('config', 'user.email', 'ci@example.invalid')
        (self.raiz / 'original.md').write_text('Original', encoding='utf-8')
        self.base = self.commit('Versión inicial')

    def git(self, *args):
        return subprocess.check_output(['git', *args], cwd=self.raiz, text=True).strip()

    def commit(self, mensaje):
        self.git('add', '.')
        self.git('commit', '-qm', mensaje)
        return self.git('rev-parse', 'HEAD')

    def test_pr_con_checkout_de_merge_sin_origin_main(self):
        self.git('switch', '-qc', 'mejora')
        (self.raiz / 'guía.md').write_text('Cambio del PR', encoding='utf-8')
        self.commit('Guía')
        self.git('switch', '-q', 'main')
        (self.raiz / 'equipo.md').touch()
        base_pr = self.commit('Cambio independiente en main')
        self.git('merge', '-q', '--no-ff', 'mejora', '-m', 'Merge de prueba')
        self.git('checkout', '-q', '--detach')
        self.assertEqual(documentos_modificados(base_pr, self.raiz), ['guía.md'])

    def test_push_con_varios_commits_y_origin_main_en_head(self):
        (self.raiz / 'primero.md').touch()
        self.commit('Primer cambio')
        (self.raiz / 'segundo.md').touch()
        (self.raiz / 'original.md').unlink()
        head = self.commit('Segundo cambio')
        self.git('update-ref', 'refs/remotes/origin/main', head)
        self.assertEqual(documentos_modificados(self.base, self.raiz), ['primero.md', 'segundo.md'])

    def test_primer_push_y_cambios_locales(self):
        self.git('update-ref', 'refs/remotes/origin/main', self.base)
        (self.raiz / 'nuevo.md').touch()
        (self.raiz / 'datos.txt').touch()
        self.assertEqual(documentos_modificados('0' * 40, self.raiz), ['nuevo.md', 'original.md'])
        self.assertEqual(documentos_modificados('origin/main', self.raiz), ['nuevo.md'])
