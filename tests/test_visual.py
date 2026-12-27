"""Pruebas de las mejoras visuales: mapa de memoria, Gantt, SRTF y exportacion."""

import io
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest import mock

from core.admision import Admision
from core.carga import cargar_procesos
from core.memoria import GestorMemoria
from core.proceso import Proceso
from core.presentacion import PresentacionConsola
from interfaz.estilo import (
    CODIGOS,
    a_ascii,
    acomodar_piezas,
    Estilo,
    largo_visible,
    quitar_colores,
)
from interfaz.exportar import ansi_a_html, guardar_simulacion
from interfaz.main import ejecutar_simulacion
from interfaz.panel import (
    PanelConsola,
    PlanificadorConGantt,
    _escala_gantt,
    _repartir,
)
from ayudas import simular


def _armar(procesos):
    memoria = GestorMemoria()
    admision = Admision(procesos, memoria)
    panel = PanelConsola(procesos, admision, memoria, Estilo(color=True, unicode=True))
    eventos = []
    planificador = PlanificadorConGantt(admision, memoria, eventos.append)
    panel.linea_tiempo = planificador.linea_tiempo
    return panel, planificador, eventos


class TestLineaDeTiempo(unittest.TestCase):
    def test_registra_cada_unidad_de_cpu_y_las_ociosas(self):
        procesos = [Proceso("P1", 50, 2, 2), Proceso("P2", 50, 2, 1)]
        _, planificador, _ = _armar(procesos)
        simular(planificador)
        self.assertEqual(planificador.linea_tiempo, [None, None, "P2", "P1", "P1"])

    def test_demo_coincide_con_la_traza_esperada(self):
        procesos = cargar_procesos(Path("data/procesos_demo.csv"))
        _, planificador, _ = _armar(procesos)
        simular(planificador)
        traza = "".join(pid[-1] for pid in planificador.linea_tiempo)
        self.assertEqual(traza, "1222246664444111111155333333333")


class TestAuxiliares(unittest.TestCase):
    def test_repartir_respeta_el_ancho_y_el_minimo(self):
        anchos = _repartir([100, 120, 150, 100, 80], 550, 90, minimo=3)
        self.assertEqual(sum(anchos), 90)
        self.assertTrue(all(ancho >= 3 for ancho in anchos))
        self.assertGreater(anchos[2], anchos[4])

    def test_repartir_con_huecos_muy_chicos(self):
        anchos = _repartir([100, 2, 448], 550, 60, minimo=3)
        self.assertEqual(sum(anchos), 60)
        self.assertEqual(anchos[1], 3)

    def test_escala_gantt(self):
        self.assertEqual(_escala_gantt(31, 120), (1, 3))
        self.assertEqual(_escala_gantt(100, 120), (1, 1))
        self.assertEqual(_escala_gantt(300, 100), (3, 1))

    def test_a_ascii_conserva_el_ancho(self):
        texto = "┌─┐│█░►·═"
        self.assertEqual(len(a_ascii(texto)), len(texto))
        self.assertTrue(a_ascii(texto).isascii())


class TestPanelVisual(unittest.TestCase):
    def _paso_demo(self, hasta_tiempo):
        procesos = cargar_procesos(Path("data/procesos_demo.csv"))
        panel, planificador, eventos = _armar(procesos)
        while planificador.reloj < hasta_tiempo:
            planificador.procesar_instante()
            eventos.clear()
            planificador.ejecutar_unidad()
        planificador.procesar_instante()
        salida = io.StringIO()
        with redirect_stdout(salida), mock.patch("interfaz.panel.ancho_terminal", return_value=170):
            panel.mostrar_paso(eventos, planificador.reloj, 9)
        return quitar_colores(salida.getvalue())

    def test_paso_con_fragmentacion_muestra_mapa_srtf_y_cambios(self):
        texto = self._paso_demo(13)
        self.assertIn("Mapa de memoria", texto)
        self.assertIn("Fragmentacion externa: 230K libres repartidos en 2 huecos", texto)
        self.assertIn("libre 150K", texto)
        self.assertIn("Menor tiempo restante: P1(7) < P3(9)", texto)
        self.assertIn("usa la CPU P1", texto)
        self.assertIn("► cambio de estado en este paso", texto)
        self.assertIn("█░░░░░░░ 1/8", texto)
        self.assertIn("Uso de la CPU hasta ahora", texto)

    def test_empate_srtf_se_explica(self):
        procesos = [Proceso("P1", 50, 0, 4), Proceso("P2", 50, 2, 2)]
        panel, planificador, eventos = _armar(procesos)
        for _ in range(2):
            planificador.procesar_instante()
            planificador.ejecutar_unidad()
        planificador.procesar_instante()
        salida = io.StringIO()
        with redirect_stdout(salida):
            panel.mostrar_paso(eventos, planificador.reloj, 1)
        texto = quitar_colores(salida.getvalue())
        self.assertIn("P1(2) = P2(2)", texto)
        self.assertIn("Empate de tiempo restante: el proceso que ya esta en CPU la conserva", texto)

    def test_empate_con_la_cpu_libre_se_decide_por_arribo_e_id(self):
        # Nadie "conserva" la CPU: P1 y P2 llegan juntos y gana el de menor ID.
        panel, planificador, eventos = _armar([Proceso("P2", 50, 0, 4), Proceso("P1", 50, 0, 4)])
        planificador.procesar_instante()
        salida = io.StringIO()
        with redirect_stdout(salida):
            panel.mostrar_paso(eventos, planificador.reloj, 1)
        texto = quitar_colores(salida.getvalue())
        self.assertIn("P1(4) = P2(4)", texto)
        self.assertIn("gana el de menor arribo, y luego menor ID", texto)
        self.assertNotIn("la conserva", texto)

    def test_un_proceso_llamado_so_no_se_confunde_con_el_sistema(self):
        panel, planificador, _ = _armar([Proceso("SO", 120, 0, 5)])
        planificador.procesar_instante()
        fila = next(linea for linea in map(quitar_colores, panel._tabla_particiones())
                    if "120" in linea)
        self.assertIn("Ocupada", fila)
        fila_core = next(linea for linea in PresentacionConsola.tabla_memoria(panel).splitlines()
                         if "120" in linea)
        self.assertTrue(fila_core.endswith("| 0          |"), fila_core)

    def test_fin_muestra_gantt_y_barras(self):
        procesos = cargar_procesos(Path("data/procesos_demo.csv"))
        panel, planificador, _ = _armar(procesos)
        simular(planificador)
        salida = io.StringIO()
        with redirect_stdout(salida), mock.patch("interfaz.panel.ancho_terminal", return_value=170):
            panel.mostrar_fin(planificador.reloj)
        texto = quitar_colores(salida.getvalue())
        self.assertIn("Diagrama de Gantt", texto)
        self.assertIn("Retorno y espera por proceso", texto)
        filas_gantt = [linea for linea in texto.splitlines() if linea.strip().startswith(("P1 ", "CPU "))]
        self.assertTrue(any("█" in fila for fila in filas_gantt))

    def test_tablas_con_barras_de_progreso_quedan_alineadas(self):
        procesos = cargar_procesos(Path("data/procesos_demo.csv"))
        panel, _, _ = _armar(procesos)
        lineas = panel._tabla_procesos(0, {"P1"})
        tabla = [linea for linea in lineas if "│" in linea or "┌" in linea or "└" in linea]
        self.assertGreater(len(tabla), 6)
        self.assertEqual(len({largo_visible(linea) for linea in tabla}), 1)


class TestAncho(unittest.TestCase):
    """Una terminal de Linux recien abierta tiene 80 columnas: nada se corta."""

    def test_ninguna_linea_supera_el_ancho_de_la_terminal(self):
        raiz = Path(__file__).resolve().parent.parent
        lotes = [*raiz.glob("data/*.csv"), *raiz.glob("docs/coloquio/*.csv")]
        self.assertTrue(lotes)
        for ancho in (60, 80, 100, 120):
            for lote in lotes:
                with self.subTest(lote=lote.name, ancho=ancho):
                    salida = io.StringIO()
                    with redirect_stdout(salida), mock.patch(
                        "interfaz.panel.ancho_terminal", return_value=ancho
                    ), mock.patch("interfaz.main.ancho_terminal", return_value=ancho):
                        ejecutar_simulacion(lote)
                    lineas = salida.getvalue().splitlines()
                    larga = max(lineas, key=largo_visible)
                    self.assertLessEqual(largo_visible(larga), ancho, larga)

    def test_acomodar_piezas_no_cambia_lo_que_ya_entra(self):
        texto = "  dos  espacios   y mas "
        self.assertEqual(acomodar_piezas(texto.split(" "), 60), [texto])
        self.assertEqual(acomodar_piezas(["a = 1", "b = 2", "c = 3"], 13, " | "),
                         ["a = 1 | b = 2", "c = 3"])


class TestExportar(unittest.TestCase):
    def test_todos_los_colores_del_panel_llegan_al_html(self):
        estilo = Estilo(color=True)
        for nombre in CODIGOS:
            with self.subTest(color=nombre):
                self.assertIn("<span", ansi_a_html(estilo.c("x", nombre)))

    def test_ansi_a_html(self):
        estilo = Estilo(color=True)
        html = ansi_a_html(estilo.c("P1", "amarillo", "negrita") + " <ok>")
        self.assertRegex(html, r'<span style="[^"]*color:#ffd75f[^"]*">P1</span>')
        self.assertIn("font-weight:bold", html)
        self.assertIn("&lt;ok&gt;", html)

    def test_guardar_simulacion_crea_txt_y_html(self):
        estilo = Estilo(color=True)
        with tempfile.TemporaryDirectory() as carpeta:
            ruta_txt, ruta_html = guardar_simulacion(
                [estilo.c("PASO 1", "cian"), "linea"], Path(carpeta), "lote.csv"
            )
            self.assertEqual(ruta_txt.read_text(encoding="utf-8"), "PASO 1\nlinea")
            self.assertIn("color:#4fd6e6", ruta_html.read_text(encoding="utf-8"))
            self.assertIn("simulacion_lote_", ruta_txt.name)


if __name__ == "__main__":
    unittest.main()
