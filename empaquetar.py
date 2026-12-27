"""Genera el paquete de entrega de KernelFlow.

Uso (desde la raiz del proyecto):

    python3 -m pip install -r requirements-empaquetado.txt
    python3 empaquetar.py                  (deja el paquete en entrega/)
    python3 empaquetar.py otra_carpeta     (elige la carpeta de salida)

PyInstaller no compila para otro sistema operativo: el ejecutable de Linux se
genera en Linux y el de Windows en Windows. El resultado queda en
``entrega/KernelFlow-<sistema>.zip`` con esta estructura:

    KernelFlow-<sistema>/
    |-- HOWTO.txt
    |-- HOWTO_KernelFlow_Grupo15.docx   (guia con capturas)
    |-- ejecutable/
    |   |-- KernelFlow(.exe)
    |   `-- data/            (lotes CSV y logo)
    `-- codigo_fuente/       (codigo, pruebas, datos y documentacion)
"""

import platform
import shutil
import subprocess
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent
ARCHIVOS_FUENTE = (
    "main.py",
    "kernelflow.spec",
    "empaquetar.py",
    "requirements-empaquetado.txt",
    "README.md",
    "README.es.md",
    "HOWTO.txt",
    "LICENSE",
)
CARPETAS_FUENTE = ("core", "interfaz", "data", "tests", "docs")


def _nombre_sistema() -> str:
    sistema = platform.system().lower()
    return {"darwin": "macos"}.get(sistema, sistema)


def _ignorar(_directorio, nombres):
    """Lo que no va en el paquete: la cache de Python y las imagenes del README."""
    return {"__pycache__", "img"}.intersection(nombres)


def main(argumentos=None) -> int:
    argumentos = sys.argv[1:] if argumentos is None else argumentos
    carpeta_salida = RAIZ / (argumentos[0] if argumentos else "entrega")

    print("1/4 Ejecutando las pruebas...")
    pruebas = subprocess.run(
        [sys.executable, "-m", "unittest", "discover", "-s", "tests"],
        cwd=RAIZ,
    )
    if pruebas.returncode != 0:
        print("Las pruebas fallaron: no se genera el paquete.")
        return 1

    print("2/4 Generando el ejecutable con PyInstaller...")
    try:
        subprocess.run(
            [sys.executable, "-m", "PyInstaller", "--noconfirm", "--clean",
             "kernelflow.spec"],
            cwd=RAIZ,
            check=True,
        )
    except (subprocess.CalledProcessError, FileNotFoundError):
        print(
            "No se pudo ejecutar PyInstaller. Instalelo con:\n"
            "    python3 -m pip install -r requirements-empaquetado.txt"
        )
        return 1

    nombre_ejecutable = "KernelFlow.exe" if sys.platform == "win32" else "KernelFlow"
    ejecutable = RAIZ / "dist" / nombre_ejecutable
    if not ejecutable.is_file():
        print(f"No se encontro el ejecutable esperado: {ejecutable}")
        return 1

    print("3/4 Armando la carpeta de entrega...")
    nombre_paquete = f"KernelFlow-{_nombre_sistema()}"
    destino = carpeta_salida / nombre_paquete
    if destino.exists():
        shutil.rmtree(destino)

    carpeta_ejecutable = destino / "ejecutable"
    carpeta_ejecutable.mkdir(parents=True)
    shutil.copy2(ejecutable, carpeta_ejecutable / nombre_ejecutable)
    shutil.copytree(RAIZ / "data", carpeta_ejecutable / "data")

    carpeta_fuente = destino / "codigo_fuente"
    carpeta_fuente.mkdir()
    for archivo in ARCHIVOS_FUENTE:
        if (RAIZ / archivo).is_file():
            shutil.copy2(RAIZ / archivo, carpeta_fuente / archivo)
    for carpeta in CARPETAS_FUENTE:
        if (RAIZ / carpeta).is_dir():
            shutil.copytree(RAIZ / carpeta, carpeta_fuente / carpeta, ignore=_ignorar)

    shutil.copy2(RAIZ / "HOWTO.txt", destino / "HOWTO.txt")
    guia = RAIZ / "docs" / "HOWTO_KernelFlow_Grupo15.docx"
    if guia.is_file():
        shutil.copy2(guia, destino / guia.name)

    print("4/4 Comprimiendo...")
    archivo_zip = shutil.make_archive(
        str(destino), "zip", root_dir=destino.parent, base_dir=nombre_paquete
    )
    print(f"\nPaquete listo: {archivo_zip}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
