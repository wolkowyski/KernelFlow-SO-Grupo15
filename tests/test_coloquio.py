"""Los CSV de docs/coloquio muestran lo que dice core/00_LEEME.md.

La guia de lectura de core/ manda a correr cada uno de estos lotes para
seguir en el codigo una regla concreta. Si un cambio deja de mostrarla, la
guia quedaria mintiendo: estas pruebas lo detectan.
"""
import io
import unittest
from contextlib import redirect_stdout
from pathlib import Path

from core.main import ejecutar_simulacion

CARPETA = Path("docs/coloquio")


def correr(nombre: str) -> str:
    salida = io.StringIO()
    with redirect_stdout(salida):
        codigo = ejecutar_simulacion(CARPETA / nombre)
    assert codigo == 0
    # Se unen los espacios porque la salida corta las lineas segun el ancho.
    return " ".join(salida.getvalue().split())


class PruebasCsvColoquio(unittest.TestCase):
    def test_b_el_cupo_de_5_deja_al_sexto_en_nuevo(self):
        texto = correr("B_multiprog_llena.csv")
        self.assertIn("P5 llega y pasa a LISTO", texto)
        self.assertIn("P6 llega y permanece en NUEVO (sin cupo de multiprogramacion", texto)
        self.assertIn("MULTIPROGRAMACION: 5/5", texto)

    def test_c_sin_memoria_libre_queda_suspendido(self):
        texto = correr("C_memoria_llena.csv")
        self.assertIn("P2 llega y pasa a LISTO_SUSPENDIDO (requiere 10K y solo hay 0K libres)", texto)
        self.assertIn("P2 pasa de LISTO_SUSPENDIDO a LISTO", texto)

    def test_d_hay_memoria_pero_no_contigua(self):
        texto = correr("D_frag_externa.csv")
        self.assertIn("P5 llega y pasa a LISTO_SUSPENDIDO (requiere 200K; hay 250K libres", texto)
        self.assertIn("(fragmentacion externa)", texto)

    def test_e_cada_fila_con_error_se_descarta_con_su_motivo(self):
        texto = correr("E_errores.csv")
        self.assertIn("el campo 'tamanio' ('abc') debe ser un numero entero sin signo. Se descarta.", texto)
        self.assertIn("el ID de proceso 'P1' esta duplicado. Se descarta.", texto)
        self.assertIn("requiere 500K y la memoria de usuario tiene 450K", texto)

    def test_j_en_un_empate_el_proceso_en_cpu_la_conserva(self):
        texto = correr("J_empates.csv")
        self.assertIn("t = 1 | P3 llega y pasa a LISTO", texto)
        self.assertIn("TIEMPO: 1 ut CPU: P1 (T. restante: 3 ut", texto)
        self.assertNotIn("apropia la CPU", texto)


if __name__ == "__main__":
    unittest.main()
