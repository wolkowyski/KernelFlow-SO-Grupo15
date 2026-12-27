"""Pruebas del menu de la version completa, con teclas simuladas."""

import io
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest import mock

from interfaz import entrada, main as interfaz_main
from interfaz.estilo import quitar_colores

RAIZ = Path(__file__).resolve().parent.parent


class TestMenu(unittest.TestCase):
    def _usar(self, respuestas, teclas=(), resultados="resultados") -> str:
        """Recorre el programa con esas respuestas (Enter) y teclas; retorna lo mostrado."""
        salida = io.StringIO()
        with redirect_stdout(salida), \
                mock.patch("builtins.input", side_effect=respuestas), \
                mock.patch.object(interfaz_main, "leer_tecla", side_effect=teclas), \
                mock.patch.object(interfaz_main, "es_interactivo", return_value=True), \
                mock.patch.object(interfaz_main, "DIRECTORIO_RESULTADOS", Path(resultados)):
            self.assertEqual(interfaz_main.main([]), 0)
        return quitar_colores(salida.getvalue())

    def test_guia_modo_de_pantalla_y_opcion_invalida_vuelven_al_menu(self):
        texto = self._usar(["3", "", "4", "9", "", "0"])
        self.assertIn("GUIA RAPIDA DE KERNELFLOW", texto)
        self.assertIn("Modo de pantalla actual: PANTALLA FIJA", texto)
        self.assertIn("Opcion no valida.", texto)

    def test_elegir_un_lote_por_numero_por_ruta_y_volver(self):
        ruta = str(RAIZ / "docs" / "coloquio" / "J_empates.csv")
        texto = self._usar(["2", "0", "2", "1", "2", "r", "no_existe.csv", "", "r", ruta, "0"],
                           teclas=["q", "\r", "q", "\r"])
        self.assertIn("Archivo: catedra_lote_1.csv", texto)
        self.assertIn("No se encontro el archivo 'no_existe.csv'", texto)
        self.assertIn("Archivo: J_empates.csv", texto)

    def test_avanzar_volver_y_guardar(self):
        with tempfile.TemporaryDirectory() as carpeta:
            # Lote de demostracion: 12 pasos. Se vuelve uno atras y se retoma.
            teclas = [" ", " ", "b", "", " ", *[" "] * 11, "g", "\r"]
            texto = self._usar(["1", "0"], teclas, carpeta)
            guardados = sorted(ruta.suffix for ruta in Path(carpeta).iterdir())
        self.assertIn("REVISANDO EL PASO 1", texto)
        self.assertIn("SIMULACION FINALIZADA", texto)
        self.assertEqual(guardados, [".html", ".txt"])

    def test_filas_descartadas_se_avisan_y_se_puede_no_simular(self):
        ruta = str(RAIZ / "data" / "catedra_lote_5.csv")
        texto = self._usar(["2", "r", ruta, "q", "0"])
        self.assertIn("requiere 451K", " ".join(texto.split()))
        self.assertNotIn("PROCESOS CARGADOS", texto)


class TestContarProcesos(unittest.TestCase):
    def _contar(self, contenido: bytes) -> str:
        with tempfile.TemporaryDirectory() as carpeta:
            ruta = Path(carpeta) / "lote.csv"
            ruta.write_bytes(contenido)
            return entrada.contar_procesos(ruta)

    def test_no_cuenta_encabezado_ni_comentarios(self):
        self.assertEqual(self._contar(b"# lote\nid;kb;arribo;irr\nP1;10;0;2\n\n"), "1 proceso(s)")

    def test_un_csv_de_excel_se_puede_leer(self):
        # Codificacion de Windows: el simulador lo carga, la lista tambien.
        self.assertEqual(self._contar("PÑ;100;0;3\nP2;50;1;2\n".encode("cp1252")), "2 proceso(s)")

    def test_cuenta_tambien_las_filas_que_se_van_a_descartar(self):
        self.assertEqual(entrada.contar_procesos(RAIZ / "data" / "catedra_lote_6.csv"), "12 proceso(s)")

    def test_archivo_sin_procesos(self):
        self.assertEqual(self._contar(b""), "sin procesos validos")


if __name__ == "__main__":
    unittest.main()
