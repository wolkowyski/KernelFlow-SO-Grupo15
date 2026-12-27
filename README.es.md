<div align="center">

<img src="docs/img/logo.svg" alt="Una columna de memoria donde un proceso termina y otro ocupa su hueco" width="120">

# KernelFlow

**Mirá cómo un sistema operativo reparte la memoria y la CPU, una decisión por vez.**

Le das hasta 10 procesos. Reparte la memoria con Best-Fit y la CPU con SRTF,<br>y en cada paso dice por qué. Funciona en la terminal, en Windows y en Linux.

<a href="https://github.com/wolkowyski/KernelFlow-SO-Grupo15/releases/latest/download/KernelFlow-windows.zip"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/es/download-windows-dark.svg"><img src="docs/img/es/download-windows-light.svg" alt="Descargar para Windows" height="46"></picture></a>
<a href="https://github.com/wolkowyski/KernelFlow-SO-Grupo15/releases/latest/download/KernelFlow-linux.zip"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/es/download-linux-dark.svg"><img src="docs/img/es/download-linux-light.svg" alt="Descargar para Linux" height="46"></picture></a>

<a href="https://github.com/wolkowyski/KernelFlow-SO-Grupo15/releases/latest"><img src="https://img.shields.io/github/v/release/wolkowyski/KernelFlow-SO-Grupo15?style=flat-square&color=0B7285&label=versi%C3%B3n" alt="versión"></a>
<a href="https://github.com/wolkowyski/KernelFlow-SO-Grupo15/actions/workflows/tests.yml"><img src="https://img.shields.io/github/actions/workflow/status/wolkowyski/KernelFlow-SO-Grupo15/tests.yml?branch=main&style=flat-square&label=tests" alt="tests"></a>
<a href="LICENSE"><img src="https://img.shields.io/badge/licencia-MIT-6e7681?style=flat-square" alt="licencia: MIT"></a>

<img src="https://img.shields.io/badge/Python%203.8%2B-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python 3.8+">
<img src="https://img.shields.io/badge/GitHub%20Actions-2088FF?style=flat-square&logo=githubactions&logoColor=white" alt="GitHub Actions">

[English](README.md) · **Español**

[El problema](#-el-problema) &nbsp;·&nbsp;
[Qué hace](#-qué-hace) &nbsp;·&nbsp;
[Instalación](#-instalación) &nbsp;·&nbsp;
[Funciones](#-funciones) &nbsp;·&nbsp;
[Teclas](#-teclas) &nbsp;·&nbsp;
[El archivo CSV](#-el-archivo-csv) &nbsp;·&nbsp;
[Cómo funciona](#-cómo-funciona) &nbsp;·&nbsp;
[Límites](#-límites) &nbsp;·&nbsp;
[El grupo](#-el-grupo)

<picture>
  <source media="(max-width: 600px)" srcset="docs/img/demo-phone.webp">
  <img src="docs/img/demo.webp" alt="La demo, paso a paso: el mapa de memoria se llena con P1, P2, P3 y P4, P5 queda afuera, los huecos aparecen y se unen, y termina con el informe y el diagrama de Gantt" width="100%">
</picture>

<sub>La demo, del primer proceso al informe. Es una corrida real: cada imagen es un toque de la barra espaciadora.</sub>

</div>

## <picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/problem-dark.svg"><img src="docs/img/icons/problem-light.svg" alt="" width="26" align="absmiddle"></picture> El problema

En Sistemas Operativos, la memoria y la CPU son dos ejercicios, cada uno con su tabla. En una computadora pasan juntas, y ahí cuesta seguirlas:

| <picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/chip-dark.svg"><img src="docs/img/icons/chip-light.svg" alt="" width="36" align="absmiddle"></picture><br>Una decide por la otra | <picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/notes-dark.svg"><img src="docs/img/icons/notes-light.svg" alt="" width="36" align="absmiddle"></picture><br>Un error arruina el resto | <picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/questions-dark.svg"><img src="docs/img/icons/questions-light.svg" alt="" width="36" align="absmiddle"></picture><br>El resultado no se explica solo |
|:---:|:---:|:---:|
| El proceso más corto tendría que ir primero, pero si no entra en memoria ni siquiera hace la fila. | A mano, un hueco que no se unió o un empate mal resuelto cambia todas las filas que siguen. | Una tabla dice que un proceso esperó 16 unidades. No dice si fue por la CPU, por memoria o por un cupo. |

## <picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/what-dark.svg"><img src="docs/img/icons/what-light.svg" alt="" width="26" align="absmiddle"></picture> Qué hace

<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="docs/img/es/memory-phone-dark.svg">
  <source media="(max-width: 600px)" srcset="docs/img/es/memory-phone-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="docs/img/es/memory-dark.svg">
  <img src="docs/img/es/memory-light.svg" alt="La memoria en cada paso de la demo. P5 necesita 200K y espera de t = 4 a t = 20: en t = 13 hay 230K libres, pero en dos pedazos" width="100%">
</picture>

1. **Carga los procesos** de un archivo CSV: cuánta memoria pide cada uno, cuándo llega y cuánto tiempo usa la CPU.
2. **Hace correr el reloj** y se detiene cuando algo cambia: alguien llega, termina, consigue memoria o pierde la CPU.
3. **Dice por qué.** Cada evento viene con su motivo, al lado del mapa de memoria, las colas y el estado de cada proceso.
4. **Termina con el informe:** tiempo de retorno, de espera y de respuesta de cada proceso, promedios, rendimiento y un diagrama de Gantt.

## <picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/install-dark.svg"><img src="docs/img/icons/install-light.svg" alt="" width="26" align="absmiddle"></picture> Instalación

<details open>
<summary><b>Windows</b></summary>

1. Descargá [`KernelFlow-windows.zip`](https://github.com/wolkowyski/KernelFlow-SO-Grupo15/releases/latest/download/KernelFlow-windows.zip) y descomprimilo.
2. Abrí la carpeta `ejecutable` y hacé doble clic en `KernelFlow.exe`.

No hay que instalar nada más. El programa no está firmado, así que la primera vez Windows puede preguntar: *Más información*, *Ejecutar de todas formas*.

</details>

<details>
<summary><b>Linux</b></summary>

```bash
curl -LO https://github.com/wolkowyski/KernelFlow-SO-Grupo15/releases/latest/download/KernelFlow-linux.zip
unzip KernelFlow-linux.zip
cd KernelFlow-linux/ejecutable
./KernelFlow
```

Necesita un sistema de 64 bits con glibc 2.35 o más nueva: Ubuntu 22.04, Debian 12, Fedora 36 en adelante.

</details>

<details>
<summary><b>Desde el código fuente</b></summary>

Con [Python](https://www.python.org/downloads/) 3.8 o más nuevo, y sin librerías. En Windows, escribí `py` en lugar de `python3`.

```bash
git clone https://github.com/wolkowyski/KernelFlow-SO-Grupo15.git
cd KernelFlow-SO-Grupo15
python3 main.py
```

</details>

Después elegí `1` en el menú: es la demo de la animación de arriba. `2` lista los otros 10 lotes que trae, y abre los tuyos.

## <picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/features-dark.svg"><img src="docs/img/icons/features-light.svg" alt="" width="26" align="absmiddle"></picture> Funciones

### ¿Por qué le tocó ese hueco, y la CPU?

<picture>
  <source media="(max-width: 600px)" srcset="docs/img/best-fit-phone.webp">
  <img src="docs/img/best-fit.webp" alt="P6 necesita 90K. Hay huecos de 150K y de 100K, y Best-Fit le da el de 100K. Además le saca la CPU a P2, porque necesita 4 unidades y a P2 le faltan 9" width="100%">
</picture>

P6 entra en los dos huecos, y Best-Fit le da el más chico: los 150K quedan enteros para alguien más grande. La línea `[SRTF]` compara el tiempo que le falta a cada candidato. Si hay un empate, también dice qué regla decidió.

### ¿Por qué sigue esperando?

<picture>
  <source media="(max-width: 600px)" srcset="docs/img/fragmentation-phone.webp">
  <img src="docs/img/fragmentation.webp" alt="P5 necesita 200K y hay 230K libres, pero el hueco más grande tiene 150K: fragmentación externa" width="100%">
</picture>

Un proceso puede quedar fuera de la memoria por tres motivos, y el programa los distingue: no hay cupo (5 procesos como máximo), no alcanza la memoria libre, o alcanza pero está en pedazos, que es la fragmentación externa.

<details>
<summary><b>Todo lo que muestra un paso</b></summary>

<picture>
  <source media="(max-width: 600px)" srcset="docs/img/step-phone.webp">
  <img src="docs/img/step.webp" alt="El mapa de memoria, los procesos con su avance, la tabla de particiones, la CPU, las dos colas y el uso de la CPU hasta el momento" width="100%">
</picture>

</details>

### ¿Cuánto esperó cada uno?

<picture>
  <source media="(max-width: 600px)" srcset="docs/img/gantt-phone.webp">
  <img src="docs/img/gantt.webp" alt="Diagrama de Gantt de la demo: cuándo usó la CPU cada proceso y cuándo esperó" width="100%">
</picture>

Los bloques llenos usan la CPU y los grises esperan. P3 llega en 2 y arranca en 22, porque todos los demás eran más cortos. El informe trae los tiempos de cada proceso y los promedios:

<picture>
  <source media="(max-width: 600px)" srcset="docs/img/report-phone.webp">
  <img src="docs/img/report.webp" alt="Informe: arribo, irrupción, inicio, finalización, retorno, espera y respuesta de cada proceso, con los promedios 14.00, 8.83 y 6.33" width="100%">
</picture>

### ¿Y si mi archivo tiene errores?

<picture>
  <source media="(max-width: 600px)" srcset="docs/img/errors-phone.webp">
  <img src="docs/img/errors.webp" alt="Cada fila con un error se descarta con un aviso que dice la línea y el motivo" width="100%">
</picture>

Cada fila mala queda afuera, con su línea y su motivo, y antes de empezar pregunta si querés seguir con las buenas. Nunca corrige ni inventa un número.

### Y además

<table><tr><td><picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/back-dark.svg"><img src="docs/img/icons/back-light.svg" alt="" width="22" align="absmiddle"></picture> &nbsp;<b>Volver&nbsp;atrás</b></td><td><code>B</code> vuelve a mostrar los pasos anteriores, sin empezar de nuevo.</td></tr><tr><td><picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/report-dark.svg"><img src="docs/img/icons/report-light.svg" alt="" width="22" align="absmiddle"></picture> &nbsp;<b>Guardarla</b></td><td><code>G</code> guarda toda la corrida como texto y como página web con sus colores.</td></tr><tr><td><picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/window-dark.svg"><img src="docs/img/icons/window-light.svg" alt="" width="22" align="absmiddle"></picture> &nbsp;<b>Terminales&nbsp;chicas</b></td><td>Las tablas se adaptan desde 60 columnas.</td></tr><tr><td><picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/terminal-dark.svg"><img src="docs/img/icons/terminal-light.svg" alt="" width="22" align="absmiddle"></picture> &nbsp;<b>Una&nbsp;versión&nbsp;simple</b></td><td><code>python3 -m core</code> corre la misma simulación en texto, sin colores ni gráficos.</td></tr></table>

<details>
<summary><b>La versión simple</b></summary>

<img src="docs/img/base.webp" alt="El paso 9 de la demo en texto simple, con sus eventos, sus colas, la tabla de procesos y la tabla de particiones" width="100%">

</details>

## <picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/keys-dark.svg"><img src="docs/img/icons/keys-light.svg" alt="" width="26" align="absmiddle"></picture> Teclas

| Tecla | Qué hace |
|:---:|---|
| `Espacio` o `Enter` | Avanza hasta el próximo cambio |
| `B` | Vuelve al paso anterior |
| `F` | Deja los pasos uno debajo del otro, o limpia la pantalla en cada uno |
| `Q` | Corta y vuelve al menú |
| `G` | Al terminar, o después de `Q`, guarda la corrida en `resultados/` |

La versión simple usa solo `Enter`, y `q` con `Enter` para salir. Para saltear el menú:

```bash
python3 main.py data/lote_1_best_fit.csv     # ese archivo
python3 main.py --exportar                   # guarda la corrida al terminar
python3 main.py --pantalla-fija              # limpia la pantalla en cada paso
python3 main.py --sin-color                  # sin colores
```

## <picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/csv-dark.svg"><img src="docs/img/icons/csv-light.svg" alt="" width="26" align="absmiddle"></picture> El archivo CSV

Una fila por proceso: nombre, memoria en KB, cuándo llega y cuánto tiempo necesita la CPU.

```csv
P1,120,0,8
P2,150,1,4
P3,100,2,9
```

| Columna | Valores |
|---|---|
| `id_proceso` | Hasta 10 letras, números, `_`, `-` o `.`, sin repetir |
| `tamanio` | De 1 a 450 |
| `t_arribo` | De 0 a 999 |
| `t_irrupcion` | De 1 a 999 |

También lee lo que guarda Excel: `;` o tabulaciones entre columnas, un encabezado, líneas vacías y la codificación de Windows. Una línea que empieza con `#` es un comentario.

<details>
<summary><b>Los lotes que trae, y sus resultados</b></summary>

| Archivo en `data/` | Qué muestra | Fin | Retorno | Espera | Rendimiento |
|---|---|---:|---:|---:|---:|
| `procesos_demo.csv` | Apropiación, suspensión y fragmentación | 31 | 14.00 | 8.83 | 0.1935 |
| `lote_1_best_fit.csv` | Gana el hueco más chico, aunque haya uno más grande antes | 47 | 17.86 | 11.14 | 0.1489 |
| `lote_2_cupo_10_procesos.csv` | 10 procesos: sin cupo y sin memoria | 28 | 13.30 | 10.50 | 0.3571 |
| `lote_3_cpu_ociosa_memoria_exacta.csv` | La CPU ociosa, y un proceso de 450K justos | 17 | 2.20 | 0.20 | 0.2941 |
| `lote_4_empate_srtf.csv` | Un empate: el que está en la CPU la conserva | 34 | 14.50 | 8.83 | 0.1765 |
| `catedra_lote_1.csv` | De la cátedra | 22 | 2.60 | 0.40 | 0.2273 |
| `catedra_lote_2.csv` | De la cátedra | 56 | 26.20 | 15.00 | 0.0893 |
| `catedra_lote_3.csv` | De la cátedra | 55 | 20.00 | 13.12 | 0.1455 |
| `catedra_lote_4.csv` | De la cátedra | 56 | 15.90 | 10.30 | 0.1786 |
| `catedra_lote_5.csv` | De la cátedra. P2 pide 451K y se descarta | 9 | 6.00 | 1.50 | 0.2222 |
| `catedra_lote_6.csv` | De la cátedra. P11 y P12 se descartan: 10 como máximo | 45 | 19.40 | 14.90 | 0.2222 |

</details>

## <picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/how-dark.svg"><img src="docs/img/icons/how-light.svg" alt="" width="26" align="absmiddle"></picture> Cómo funciona

<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="docs/img/es/states-phone-dark.svg">
  <source media="(max-width: 600px)" srcset="docs/img/es/states-phone-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="docs/img/es/states-dark.svg">
  <img src="docs/img/es/states-light.svg" alt="Los estados de un proceso: NUEVO, LISTO, LISTO_SUSPENDIDO, EJECUCION y TERMINADO, y qué tiene que pasar para ir de uno a otro" width="100%">
</picture>

La memoria tiene 550K: 100K para el sistema y 450K que se parten en particiones del tamaño exacto de cada proceso (MVT). Cuando un proceso termina, todo pasa en el mismo instante y en este orden:

1. Su partición pasa a ser un hueco, y se une con los huecos de los costados.
2. Los suspendidos vuelven a probar, en el orden en que entraron a la cola. Si el primero no entra, el siguiente igual prueba.
3. Entran los nuevos que esperaban un cupo, y después los que llegan en ese momento.
4. SRTF elige al que menos tiempo le falta. La CPU nunca queda ociosa si hay alguien listo.

<details>
<summary><b>Qué pasa en un empate</b></summary>

| Empate | Quién gana |
|---|---|
| Tiempo restante, contra el que está en la CPU | El que está en la CPU: cambiar no ganaría nada |
| Tiempo restante, entre los que esperan | El que llegó primero, y después por nombre en orden alfabético: `P10` va antes que `P2` |
| Dos huecos del mismo tamaño | El de menor dirección |
| Dos llegadas al mismo tiempo | El orden del archivo |

</details>

<details>
<summary><b>Cómo está organizado el código</b></summary>

```mermaid
flowchart TB
    main["main.py · menú y ciclo del reloj"] --> carga["carga.py · lee el CSV"]
    main --> plan["planificador.py · SRTF y el reloj"]
    plan --> adm["admision.py · colas y los 5 cupos"]
    adm --> mem["memoria.py · MVT y Best-Fit"]
    plan --> mem
    adm --> est["estados.py · qué cambios se permiten"]
    main --> pres["presentacion.py · texto simple"]
    pres --> stats["estadisticas.py · el informe"]
    interfaz["interfaz/ · colores, gráficos, guardado"] -.-> main
    interfaz -.-> pres
```

Los docentes pidieron separar dos partes. `core/` es lo que pide la consigna, con un archivo por responsabilidad, e `interfaz/` solo cambia cómo se muestra. Una [prueba](tests/test_separacion.py) controla que `core/` no importe nada de `interfaz/`, y que las dos den la misma simulación.

`core/` está comentado línea por línea, para estudiarlo para el coloquio: [`00_LEEME.md`](core/00_LEEME.md) dice en qué orden leerlo, y [`docs/coloquio`](docs/coloquio) tiene un archivo para probar cada regla.

</details>

## <picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/limits-dark.svg"><img src="docs/img/icons/limits-light.svg" alt="" width="26" align="absmiddle"></picture> Límites

- **Sigue la consigna:** una CPU, sin entrada y salida (por eso no hay estado `BLOQUEADO`), 10 procesos como máximo y unidades de tiempo enteras.
- **Une los huecos, pero no mueve procesos.** No hay compactación, así que la fragmentación puede durar hasta que alguien termine.
- **Los colores están pensados para una terminal oscura.** En una clara se lee todo, pero los nombres en amarillo quedan pálidos: `--sin-color` los saca.
- **Un paso es más largo que una ventana chica.** Puede hacer falta subir para ver sus eventos, así que conviene maximizarla.

## <picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/dev-dark.svg"><img src="docs/img/icons/dev-light.svg" alt="" width="26" align="absmiddle"></picture> Contribuir

```bash
python3 -m unittest discover -s tests
```

Son 95 pruebas y tardan unos 2 segundos. Una compara el simulador, instante por instante, con un [segundo simulador](tests/test_robustez.py) escrito aparte con las mismas reglas, en 800 lotes al azar. GitHub Actions las corre en Windows y en Linux con cada cambio, arma los dos programas y los abre.

<details>
<summary><b>Armar el programa</b></summary>

```bash
python3 -m pip install -r requirements-empaquetado.txt
python3 empaquetar.py
```

Corre las pruebas, arma el ejecutable con PyInstaller y deja el ZIP en `entrega/`. Cada sistema arma el suyo.

</details>

## <picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/report-dark.svg"><img src="docs/img/icons/report-light.svg" alt="" width="26" align="absmiddle"></picture> El grupo

Trabajo integrador del **Grupo 15** para *Sistemas Operativos*, Ingeniería en Sistemas de Información, UTN Facultad Regional Resistencia, 2026, comisión K 2.1. Lo hicimos Cain Abel Bader Soraire, Carlos Alfredo Gonzalez, Agustin Nazareno Leiva Romero, Mauricio Guillermo Seelaff, Alejandro Valentin Torres, [Braian Leonel Wolkowyski](https://github.com/wolkowyski) y Lucas Maximiliano Zurano Lang.

Lo que entregamos es la [versión 1.0](https://github.com/wolkowyski/KernelFlow-SO-Grupo15/releases/tag/v1.0), con el [informe de las simulaciones](docs/Informe_Simulaciones_Grupo15.docx) y la [guía de uso](docs/HOWTO_KernelFlow_Grupo15.docx). También están el [diagrama de flujo](https://drive.google.com/file/d/1SHgLzj9BOfEBwsSJKS4dxIwl1VEnXMCb/view?usp=sharing), el [video del primer sprint](https://youtu.be/IwoRyFjnta0) y las [notas del desarrollo](docs/desarrollo).

## <picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/license-dark.svg"><img src="docs/img/icons/license-light.svg" alt="" width="26" align="absmiddle"></picture> Licencia

[MIT](LICENSE) © 2026 los siete integrantes del Grupo 15. Los archivos `data/catedra_lote_*.csv` son de los docentes de la materia.
