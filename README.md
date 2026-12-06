# KernelFlow

[![Tests](https://github.com/wolkowyski/KernelFlow-SO-Grupo15/actions/workflows/tests.yml/badge.svg)](https://github.com/wolkowyski/KernelFlow-SO-Grupo15/actions/workflows/tests.yml)
[![Python](https://img.shields.io/badge/Python-3.8%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Plataformas](https://img.shields.io/badge/plataformas-Linux%20%7C%20Windows-555)](#compatibilidad)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

Simulador de asignación de memoria y planificación de procesos por consola,
desarrollado en Python 3 para el TPI de **Sistemas Operativos** (UTN Facultad
Regional Resistencia, 2026, Comisión K 2.1 Turno Tarde, **Grupo 15**).

Carga hasta 10 procesos desde un CSV, administra 450K de memoria de usuario
con particiones variables (MVT) y Best-Fit, y planifica la CPU con SRTF
apropiativo. Los primeros 100K quedan reservados para el sistema operativo.
La simulación avanza paso a paso: se detiene cada vez que llega o termina un
proceso.

Trabajo del **Grupo 15**, del que formé parte (Braian Wolkowyski).

![Un paso de la simulación: eventos, mapa de memoria con Best-Fit, colas y uso de la CPU](docs/capturas/paso.png)

<details>
<summary>Pantalla final: informe estadístico y diagrama de Gantt</summary>

![Informe estadístico, retorno y espera por proceso y diagrama de Gantt](docs/capturas/final.png)

</details>

## Cómo funciona

```mermaid
flowchart LR
    CSV["CSV de procesos"] --> C["carga.py<br/>valida y descarta filas"]
    C --> A["admision.py<br/>NUEVO → LISTO / LISTO_SUSPENDIDO<br/>multiprogramación 5"]
    A <--> M["memoria.py<br/>MVT + Best-Fit<br/>fusión de huecos"]
    A --> P["planificador.py<br/>reloj y SRTF apropiativo"]
    P --> E["estadisticas.py<br/>retorno, espera, rendimiento"]
    P --> S1["core/presentacion.py<br/>versión base (texto)"]
    P --> S2["interfaz/<br/>colores, Gantt, exportación"]
```

El reloj avanza de a una unidad de tiempo. En cada instante se procesan
las finalizaciones y los arribos, se admite lo que entre en memoria y se
elige el proceso con menor tiempo restante. La pantalla se detiene solo
cuando algo cambia (llega o termina un proceso).

## Descargas

Los paquetes de la [última versión](https://github.com/wolkowyski/KernelFlow-SO-Grupo15/releases/latest) los arma GitHub Actions a partir del código etiquetado. La entrega final a la cátedra es el [release v1.0](https://github.com/wolkowyski/KernelFlow-SO-Grupo15/releases/tag/v1.0).

| Archivo | Qué es |
|---|---|
| [`KernelFlow-linux.zip`](https://github.com/wolkowyski/KernelFlow-SO-Grupo15/releases/latest/download/KernelFlow-linux.zip) | Ejecutable para **Linux** + lotes de prueba + código fuente + HOWTO |
| [`KernelFlow-windows.zip`](https://github.com/wolkowyski/KernelFlow-SO-Grupo15/releases/latest/download/KernelFlow-windows.zip) | Ejecutable para **Windows 10/11** + lo mismo |
| [`SHA256SUMS.txt`](https://github.com/wolkowyski/KernelFlow-SO-Grupo15/releases/latest/download/SHA256SUMS.txt) | Sumas para verificar los ZIP (`sha256sum -c SHA256SUMS.txt`) |
| [`docs/Informe_Simulaciones_Grupo15.docx`](docs/Informe_Simulaciones_Grupo15.docx) | Informe con capturas de todos los lotes |
| [`docs/HOWTO_KernelFlow_Grupo15.docx`](docs/HOWTO_KernelFlow_Grupo15.docx) | Guía de ejecución con capturas |
| [`HOWTO.md`](HOWTO.md) | Guía rápida de ejecución (texto) |

**Para probarlo rápido:** descargar el ZIP de tu sistema, descomprimirlo y
abrir `ejecutable/KernelFlow` (Linux: `./KernelFlow` en una terminal) o
`ejecutable\KernelFlow.exe` (Windows: doble clic). No hace falta instalar
Python. Para correrlo desde el código: `python3 main.py`.

## Estructura

```text
KernelFlow-SO-Grupo15/
├── main.py              # Arranca la versión completa (la del ejecutable)
├── core/                # Lógica del simulador: la versión base del TPI, comentada
│   ├── main.py          #   menú simple y ciclo de la simulación paso a paso
│   ├── proceso.py       #   modelo de proceso
│   ├── estados.py       #   estados y transiciones permitidas
│   ├── carga.py         #   lectura y validación del CSV
│   ├── memoria.py       #   memoria MVT con Best-Fit
│   ├── admision.py      #   admisión, colas y multiprogramación 5
│   ├── planificador.py  #   reloj y planificación SRTF
│   ├── estadisticas.py  #   retorno, espera, promedios y rendimiento
│   └── presentacion.py  #   salida de texto
├── interfaz/            # Presentación extra (no forma parte de la consigna)
│   ├── main.py          #   menú completo, navegación entre pasos y guardado
│   ├── panel.py         #   tablas, mapa de memoria, gráficos y Gantt
│   ├── estilo.py        #   colores ANSI y tablas con bordes
│   ├── entrada.py       #   lectura de teclas y elección del CSV
│   └── exportar.py      #   guardado en TXT y HTML
├── data/                # Lotes de prueba
├── tests/               # Pruebas automáticas
├── docs/                # HOWTO, informe con capturas (Word) y CSV del coloquio
│   └── desarrollo/      #   guía de desarrollo e historias de usuario
├── empaquetar.py        # Genera el ejecutable y el ZIP de entrega
└── kernelflow.spec      # Configuración de PyInstaller
```

### Por qué está dividido en `core/` e `interfaz/`

Lo pidieron los docentes en la revisión de la segunda entrega: separar la
**versión base del TPI** de la **presentación extra**.

- `core/` es el simulador que pide la consigna. Cada módulo tiene una sola
  responsabilidad (carga, memoria, admisión, planificador, estadísticas,
  salida), así se puede leer, probar y defender por partes, en vez de un único
  archivo `.py` gigante.
- `interfaz/` solo cambia **cómo se muestra** el estado: colores, mapa de
  memoria, Gantt, navegación entre pasos y exportación. No tiene reglas de
  negocio: usa la misma carga, memoria, admisión y planificador de `core/`.
- La regla se verifica con una prueba (`tests/test_separacion.py`): ningún
  módulo de `core/` importa nada de `interfaz/`, y las dos versiones producen
  exactamente la misma simulación en todos los lotes.

## Ejecución

Con el ejecutable del paquete de entrega:

```bash
./KernelFlow            # Linux (carpeta "ejecutable")
KernelFlow.exe          # Windows (doble clic)
```

Desde el código fuente (Python 3.8 o superior, sin librerías externas):

```bash
python3 main.py                        # versión completa
python3 main.py data/lote_1_best_fit.csv
python3 -m core                        # versión base, solo texto
python3 -m core data/lote_1_best_fit.csv
```

En Windows se usa `py` en lugar de `python3`.

Opciones de la versión completa: `--sin-color` (sin colores),
`--pantalla-fija` (limpia la pantalla en cada paso) y `--exportar` (guarda la
simulación en `resultados/` al terminar).

### Controles

| Versión completa | Versión base | Acción |
|---|---|---|
| Espacio / Enter | Enter | Avanza al siguiente cambio |
| B | — | Vuelve al paso anterior |
| F | — | Alterna historial y pantalla fija |
| Q | `q` + Enter | Vuelve al menú |
| G (al terminar) | — | Guarda la simulación en TXT y HTML |

## Formato del CSV

Una fila por proceso con el orden `id_proceso,tamanio,t_arribo,t_irrupcion`:

```csv
P1,120,0,8
P2,150,1,4
P3,100,2,9
```

| Campo | Valores válidos |
|---|---|
| `id_proceso` | Único, hasta 10 caracteres: letras, números, `_`, `-` o `.` |
| `tamanio` | Entero en KB, de 1 a 450 (memoria de usuario) |
| `t_arribo` | Entero de 0 a 999 |
| `t_irrupcion` | Entero de 1 a 999 |

También se aceptan `;` o tabulación como separador (Excel en español guarda
con `;`), una fila de encabezado, líneas vacías, comentarios que empiezan con
`#` y archivos guardados con la codificación de Windows.

### Validación y filas con errores

El simulador **nunca corrige ni inventa datos**. Cada fila con un problema se
**descarta con un aviso** que indica la línea y el motivo, y se simulan los
procesos válidos (antes de empezar se pide confirmación):

- campos vacíos, letras, decimales, negativos o fuera de rango;
- cantidad de columnas incorrecta, ID vacío, inválido o repetido;
- un proceso de más de 450K, que nunca podría cargarse en memoria;
- a partir del proceso 11, porque la consigna permite como máximo 10.

Si el archivo no existe, no es de texto o no tiene ningún proceso válido, se
informa el motivo y no se simula. Los tiempos tienen un tope de 999 para que
un valor exagerado no deje al simulador avanzando el reloj sin fin.

## Comportamiento

- **Estados:** `NUEVO`, `LISTO`, `LISTO_SUSPENDIDO`, `EJECUCION` y
  `TERMINADO` (sin E/S ni `BLOQUEADO`).
- **Multiprogramación:** como máximo 5 procesos entre `EJECUCION`, `LISTO` y
  `LISTO_SUSPENDIDO`. Un proceso sin cupo permanece en `NUEVO`; uno con cupo
  pero sin hueco de memoria pasa a `LISTO_SUSPENDIDO`.
- **Memoria:** Best-Fit elige el hueco libre más chico donde entra el
  proceso. Al liberar una partición se fusionan los huecos contiguos y se
  reintentan primero los suspendidos (en orden de llegada) y luego los nuevos
  que esperan cupo.
- **SRTF:** se ejecuta el proceso con menor tiempo restante; una llegada con
  menor tiempo restante apropia la CPU. Ante un empate, el proceso que ya está
  en CPU la conserva. Con la CPU libre se elige por menor tiempo restante,
  luego menor arribo y luego menor ID.
- **Salida:** en cada paso se muestran los eventos con su motivo, el proceso
  en CPU, las colas `LISTO` y `LISTO_SUSPENDIDO`, la tabla de procesos y la
  tabla de particiones (ID, dirección de comienzo, tamaño, proceso y
  fragmentación interna, que en MVT es siempre 0K).
- **Informe final:** tiempo de retorno (finalización − arribo) y de espera
  (retorno − irrupción) de cada proceso, sus promedios, tiempo de respuesta y
  rendimiento (trabajos terminados / tiempo total).

## Lotes de prueba

| Archivo | Qué muestra |
|---|---|
| `procesos_demo.csv` | Apropiación SRTF, suspensión por memoria y fragmentación externa |
| `lote_1_best_fit.csv` | Best-Fit elige el hueco más chico aunque haya uno más grande antes |
| `lote_2_cupo_10_procesos.csv` | 10 procesos: cupo de multiprogramación y memoria llenos |
| `lote_3_cpu_ociosa_memoria_exacta.csv` | CPU ociosa entre arribos y un proceso de 450K exactos |
| `lote_4_empate_srtf.csv` | Empate de tiempo restante: el proceso en CPU la conserva |

El lote de demostración termina en t = 31 con retorno promedio 14.00 ut,
espera promedio 8.83 ut y rendimiento 0.1935 trabajos por unidad de tiempo.

### Lotes de la cátedra

Los seis lotes enviados por los docentes están en `data/catedra_lote_*.csv`:

| Archivo | Procesos | Avisos | Fin | Retorno prom. | Espera prom. | Rendimiento |
|---|---|---|---|---|---|---|
| `catedra_lote_1.csv` | 5 | 0 | 22 | 2.60 | 0.40 | 0.2273 |
| `catedra_lote_2.csv` | 5 | 0 | 56 | 26.20 | 15.00 | 0.0893 |
| `catedra_lote_3.csv` | 8 | 0 | 55 | 20.00 | 13.12 | 0.1455 |
| `catedra_lote_4.csv` | 10 | 0 | 56 | 15.90 | 10.30 | 0.1786 |
| `catedra_lote_5.csv` | 2 | 1 | 9 | 6.00 | 1.50 | 0.2222 |
| `catedra_lote_6.csv` | 10 | 2 | 45 | 19.40 | 14.90 | 0.2222 |

En el lote 5 se descarta P2 (451K: nunca entra en los 450K de usuario) y en
el lote 6, P11 y P12 (la consigna permite como máximo 10 procesos).

## Pruebas

```bash
python3 -m unittest discover -s tests -v
```

GitHub Actions las corre en cada push: en Linux y en Windows con Python 3.15, y en Windows también con 3.8, la versión mínima. Antes pasa [ruff](ruff.toml) como lint.

Además de las pruebas de cada módulo:

- **Simulador de referencia** (`tests/test_robustez.py`): un segundo
  simulador, escrito aparte con las mismas reglas, se compara instante por
  instante con el real en 800 lotes al azar, en los lotes de `data/` y en
  casos límite (memoria exacta, 10 procesos, empates, CPU ociosa).
- **Invariantes en cada instante:** memoria contigua de 100K a 550K sin
  solapamientos, huecos unidos y sin fragmentación interna; como máximo 5
  procesos entre `EJECUCION`, `LISTO` y `LISTO_SUSPENDIDO`; una sola CPU; el
  proceso en CPU siempre tiene el menor tiempo restante; ningún proceso se
  atiende antes de su arribo ni queda olvidado en `NUEVO` habiendo cupo, y
  ningún suspendido espera si entra en un hueco.
- **Carga tolerante** (`tests/test_carga_tolerante.py`): formatos de Excel,
  filas con errores, tiempos enormes, archivos binarios o vacíos.
- **Sin consola** (`tests/test_terminal.py`): con la entrada y la salida
  redirigidas (también a `NUL` en Windows), las dos versiones simulan hasta
  el final sin esperar teclas.
- **CSV del coloquio** (`tests/test_coloquio.py`): cada lote de
  `docs/coloquio/` sigue mostrando la regla que le asigna la guía de `core/`.

## Compatibilidad

Funciona en **Linux** y en **Windows 10/11** con Python 3.8 o superior, sin
librerías externas. Las pruebas y la simulación se verificaron en los dos
sistemas, y se entrega un ejecutable para cada uno.

## Paquete de entrega

```bash
python3 -m pip install -r requirements-empaquetado.txt
python3 empaquetar.py
```

Corre las pruebas, genera el ejecutable y deja
`entrega/KernelFlow-<sistema>.zip` con el ejecutable y la carpeta `data/`,
el código fuente, `HOWTO.txt` y la guía con capturas. PyInstaller no genera
ejecutables para otro sistema: el de Linux se arma en Linux y el de Windows
en Windows.

Al subir una etiqueta `v*`, [`release.yml`](.github/workflows/release.yml)
hace lo mismo en Ubuntu 22.04 y en Windows, prueba cada ejecutable con un
lote y publica los dos ZIP con sus sumas SHA-256 en un release.

## Documentación

- [`core/00_LEEME.md`](core/00_LEEME.md): cómo leer el código de `core/`, que
  está comentado para el coloquio (orden de lectura, quién llama a quién, las
  10 funciones clave y preguntas posibles). Los CSV para practicar están en
  [`docs/coloquio/`](docs/coloquio).
- `docs/HOWTO_KernelFlow_Grupo15.docx`: guía de ejecución con capturas.
- `docs/Informe_Simulaciones_Grupo15.docx`: capturas de cada paso de los
  cinco lotes, validaciones y versión base.
- `docs/GUIA_INFORME.md`: cómo se armó el informe.

## Proceso de desarrollo

El equipo trabajó por sprints, con historias de usuario y un tablero de Trello (privado del equipo).

- [`docs/desarrollo/HU1.md`](docs/desarrollo/HU1.md): HU-01, carga de procesos desde CSV.
- [`docs/desarrollo/HU2.md`](docs/desarrollo/HU2.md): HU-02, asignación de memoria con MVT y Best-Fit.
- [`docs/desarrollo/GUIA_TECNICA.md`](docs/desarrollo/GUIA_TECNICA.md): guía técnica del repositorio (reglas de la consigna, estructura y convenciones).
- [Diagrama de flujo (draw.io)](https://drive.google.com/file/d/1SHgLzj9BOfEBwsSJKS4dxIwl1VEnXMCb/view?usp=sharing)
- [Video del Sprint 1](https://youtu.be/IwoRyFjnta0)

## Límites

- **Modelo de la consigna:** una sola CPU, sin E/S ni estado `BLOQUEADO`,
  como máximo 10 procesos y tiempos enteros (unidades de tiempo). Une los
  huecos contiguos al liberar memoria, pero no reubica procesos
  (compactación) ni maneja prioridades.
- **Solo consola:** la interfaz es de texto. `--sin-color` quita los
  colores, y si la salida no es una terminal con Unicode los bordes pasan a
  ASCII.
- **Ejecutables:** el de Linux se arma en Ubuntu 22.04, así que necesita
  glibc 2.35 o más nueva. El de Windows no está firmado, por lo que
  SmartScreen puede pedir confirmación la primera vez.

## Licencia

[MIT](LICENSE).

---

Parte del portafolio de [Braian Wolkowyski](https://github.com/wolkowyski).
