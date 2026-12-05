"""Pruebas de la deteccion de consola: sin consola real no se esperan teclas."""

import os
import subprocess
import sys
import unittest
from pathlib import Path

from core.main import es_terminal

RAIZ = Path(__file__).resolve().parent.parent
LOTE = RAIZ / "data" / "lote_1_best_fit.csv"


class TestEsTerminal(unittest.TestCase):
    def test_dispositivo_nulo_no_es_consola(self):
        # En Windows, isatty() da True para NUL: es el caso que colgaba.
        with open(os.devnull, "r") as entrada, open(os.devnull, "w") as salida:
            self.assertFalse(es_terminal(entrada))
            self.assertFalse(es_terminal(salida))

    def test_objeto_sin_isatty_no_es_consola(self):
        self.assertFalse(es_terminal(object()))

    def test_archivo_cerrado_no_es_consola(self):
        with open(os.devnull, "w") as salida:
            pass
        self.assertFalse(es_terminal(salida))


class TestSinConsola(unittest.TestCase):
    """Con entrada y salida en el dispositivo nulo, ambas versiones terminan solas."""

    def _ejecutar(self, *argumentos: str) -> int:
        proceso = subprocess.run(
            [sys.executable, *argumentos, str(LOTE)],
            cwd=RAIZ,
            stdin=subprocess.DEVNULL,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            timeout=60,
        )
        return proceso.returncode

    def test_version_completa_no_espera_teclas(self):
        self.assertEqual(self._ejecutar("main.py", "--sin-color"), 0)

    def test_version_base_no_espera_teclas(self):
        self.assertEqual(self._ejecutar("-m", "core"), 0)


if __name__ == "__main__":
    unittest.main()
