<div align="center">

<img src="docs/img/logo.svg" alt="A column of memory where a process ends and another one takes its hole" width="120">

# KernelFlow

**See how an operating system shares out its memory and its CPU, one decision at a time.**

You give it up to 10 processes. It shares out the memory with Best-Fit and the CPU with SRTF,<br>and says why at every step. It runs in the terminal, on Windows and Linux, and speaks Spanish.

<a href="https://github.com/wolkowyski/KernelFlow-SO-Grupo15/releases/latest/download/KernelFlow-windows.zip"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/en/download-windows-dark.svg"><img src="docs/img/en/download-windows-light.svg" alt="Download for Windows" height="46"></picture></a>
<a href="https://github.com/wolkowyski/KernelFlow-SO-Grupo15/releases/latest/download/KernelFlow-linux.zip"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/en/download-linux-dark.svg"><img src="docs/img/en/download-linux-light.svg" alt="Download for Linux" height="46"></picture></a>

<a href="https://github.com/wolkowyski/KernelFlow-SO-Grupo15/releases/latest"><img src="https://img.shields.io/github/v/release/wolkowyski/KernelFlow-SO-Grupo15?style=flat-square&color=0B7285&label=version" alt="version"></a>
<a href="https://github.com/wolkowyski/KernelFlow-SO-Grupo15/actions/workflows/tests.yml"><img src="https://img.shields.io/github/actions/workflow/status/wolkowyski/KernelFlow-SO-Grupo15/tests.yml?branch=main&style=flat-square&label=tests" alt="tests"></a>
<a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-6e7681?style=flat-square" alt="license: MIT"></a>

<img src="https://img.shields.io/badge/Python%203.8%2B-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python 3.8+">
<img src="https://img.shields.io/badge/GitHub%20Actions-2088FF?style=flat-square&logo=githubactions&logoColor=white" alt="GitHub Actions">

**English** · [Español](README.es.md)

[The problem](#-the-problem) &nbsp;·&nbsp;
[What it does](#-what-it-does) &nbsp;·&nbsp;
[Installation](#-installation) &nbsp;·&nbsp;
[Features](#-features) &nbsp;·&nbsp;
[Keys](#-keys) &nbsp;·&nbsp;
[The CSV file](#-the-csv-file) &nbsp;·&nbsp;
[How it works](#-how-it-works) &nbsp;·&nbsp;
[Limits](#-limits) &nbsp;·&nbsp;
[The group](#-the-group)

<picture>
  <source media="(max-width: 600px)" srcset="docs/img/demo-phone.webp">
  <img src="docs/img/demo.webp" alt="The demo, step by step: the memory map fills with P1, P2, P3 and P4, P5 is left out, the holes appear and join, and the run ends with the report and the Gantt chart" width="100%">
</picture>

<sub>The demo, from the first process to the report. It is a real run: each picture is one press of the space bar.</sub>

</div>

## <picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/problem-dark.svg"><img src="docs/img/icons/problem-light.svg" alt="" width="26" align="absmiddle"></picture> The problem

In an Operating Systems course, memory and CPU are two exercises, each with its own table. In a computer they happen together, and that is where it gets hard to follow:

| <picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/chip-dark.svg"><img src="docs/img/icons/chip-light.svg" alt="" width="36" align="absmiddle"></picture><br>One decides for the other | <picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/notes-dark.svg"><img src="docs/img/icons/notes-light.svg" alt="" width="36" align="absmiddle"></picture><br>One slip spoils the rest | <picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/questions-dark.svg"><img src="docs/img/icons/questions-light.svg" alt="" width="36" align="absmiddle"></picture><br>The result does not explain itself |
|:---:|:---:|:---:|
| The shortest process should run first, but if it does not fit in memory it cannot even stand in line. | By hand, a hole that was not joined or a tie solved the wrong way changes every row that follows. | A table says that a process waited 16 units. It does not say if it was for the CPU, for memory or for a slot. |

## <picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/what-dark.svg"><img src="docs/img/icons/what-light.svg" alt="" width="26" align="absmiddle"></picture> What it does

<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="docs/img/en/memory-phone-dark.svg">
  <source media="(max-width: 600px)" srcset="docs/img/en/memory-phone-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="docs/img/en/memory-dark.svg">
  <img src="docs/img/en/memory-light.svg" alt="Memory at each step of the demo. P5 needs 200K and waits from t = 4 to t = 20: at t = 13 there are 230K free, but in two pieces" width="100%">
</picture>

1. **It loads the processes** from a CSV file: how much memory each one needs, when it arrives and how long it uses the CPU.
2. **It runs the clock** and stops when something changes: somebody arrives, ends, gets memory or loses the CPU.
3. **It says why.** Each event comes with its reason, next to the map of memory, the queues and the state of every process.
4. **It ends with the report:** turnaround, waiting and response time of each process, averages, throughput and a Gantt chart.

## <picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/install-dark.svg"><img src="docs/img/icons/install-light.svg" alt="" width="26" align="absmiddle"></picture> Installation

<details open>
<summary><b>Windows</b></summary>

1. Download [`KernelFlow-windows.zip`](https://github.com/wolkowyski/KernelFlow-SO-Grupo15/releases/latest/download/KernelFlow-windows.zip) and extract it.
2. Open the `ejecutable` folder and double click `KernelFlow.exe`.

There is nothing else to install. The program is not signed, so the first time Windows may ask: *More info*, *Run anyway*.

</details>

<details>
<summary><b>Linux</b></summary>

```bash
curl -LO https://github.com/wolkowyski/KernelFlow-SO-Grupo15/releases/latest/download/KernelFlow-linux.zip
unzip KernelFlow-linux.zip
cd KernelFlow-linux/ejecutable
./KernelFlow
```

It needs a 64-bit system with glibc 2.35 or newer: Ubuntu 22.04, Debian 12, Fedora 36 and later.

</details>

<details>
<summary><b>From the source code</b></summary>

With [Python](https://www.python.org/downloads/) 3.8 or newer, and no libraries. On Windows, write `py` instead of `python3`.

```bash
git clone https://github.com/wolkowyski/KernelFlow-SO-Grupo15.git
cd KernelFlow-SO-Grupo15
python3 main.py
```

</details>

Then choose `1` in the menu: it is the demo of the animation above. `2` lists the other 10 sets of processes that come with it, and opens yours.

## <picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/features-dark.svg"><img src="docs/img/icons/features-light.svg" alt="" width="26" align="absmiddle"></picture> Features

### Why did it get that hole, and the CPU?

<picture>
  <source media="(max-width: 600px)" srcset="docs/img/best-fit-phone.webp">
  <img src="docs/img/best-fit.webp" alt="P6 needs 90K. There are holes of 150K and 100K, and Best-Fit gives it the one of 100K. It also takes the CPU from P2, because it needs 4 units and P2 still needs 9" width="100%">
</picture>

P6 fits in both holes, and Best-Fit gives it the smallest one: the 150K stay whole for somebody bigger. The `[SRTF]` line compares the time that each candidate still needs. If two are tied, it also says which rule decided.

### Why is it still waiting?

<picture>
  <source media="(max-width: 600px)" srcset="docs/img/fragmentation-phone.webp">
  <img src="docs/img/fragmentation.webp" alt="P5 needs 200K and there are 230K free, but the largest hole has 150K: external fragmentation" width="100%">
</picture>

A process can stay out of memory for three reasons, and the program tells them apart: there is no slot (5 processes at most), there is not enough free memory, or there is enough but split into pieces, which is external fragmentation.

<details>
<summary><b>Everything that a step shows</b></summary>

<picture>
  <source media="(max-width: 600px)" srcset="docs/img/step-phone.webp">
  <img src="docs/img/step.webp" alt="The map of memory, the processes with their progress, the table of partitions, the CPU, both queues and the use of the CPU so far" width="100%">
</picture>

</details>

### How long did each one wait?

<picture>
  <source media="(max-width: 600px)" srcset="docs/img/gantt-phone.webp">
  <img src="docs/img/gantt.webp" alt="Gantt chart of the demo: when each process used the CPU, and when it waited" width="100%">
</picture>

The solid blocks use the CPU and the grey ones wait. P3 arrives at 2 and starts at 22, because all the others were shorter. The report has the times of each process and the averages:

<picture>
  <source media="(max-width: 600px)" srcset="docs/img/report-phone.webp">
  <img src="docs/img/report.webp" alt="Report: arrival, burst, start, end, turnaround, waiting and response time of each process, with the averages 14.00, 8.83 and 6.33" width="100%">
</picture>

### What if my file has mistakes?

<picture>
  <source media="(max-width: 600px)" srcset="docs/img/errors-phone.webp">
  <img src="docs/img/errors.webp" alt="Each row with a mistake is dropped with a notice that gives the line and the reason" width="100%">
</picture>

Each bad row is left out with its line and its reason, and before it starts it asks if you want to go on with the good ones. It never corrects or makes up a number.

### And also

<table><tr><td><picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/back-dark.svg"><img src="docs/img/icons/back-light.svg" alt="" width="22" align="absmiddle"></picture> &nbsp;<b>Go&nbsp;back</b></td><td><code>B</code> shows the previous steps again, without starting over.</td></tr><tr><td><picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/report-dark.svg"><img src="docs/img/icons/report-light.svg" alt="" width="22" align="absmiddle"></picture> &nbsp;<b>Save&nbsp;it</b></td><td><code>G</code> saves the whole run as text and as a web page with its colors.</td></tr><tr><td><picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/window-dark.svg"><img src="docs/img/icons/window-light.svg" alt="" width="22" align="absmiddle"></picture> &nbsp;<b>Small&nbsp;terminals</b></td><td>The tables adapt from 60 columns up.</td></tr><tr><td><picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/terminal-dark.svg"><img src="docs/img/icons/terminal-light.svg" alt="" width="22" align="absmiddle"></picture> &nbsp;<b>A&nbsp;plain&nbsp;version</b></td><td><code>python3 -m core</code> runs the same simulation in plain text, without colors or charts.</td></tr></table>

<details>
<summary><b>The plain version</b></summary>

<img src="docs/img/base.webp" alt="Step 9 of the demo in plain text, with its events, its queues, the table of processes and the table of partitions" width="100%">

</details>

## <picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/keys-dark.svg"><img src="docs/img/icons/keys-light.svg" alt="" width="26" align="absmiddle"></picture> Keys

| Key | What it does |
|:---:|---|
| `Space` or `Enter` | Goes on until the next change |
| `B` | Goes back to the previous step |
| `F` | Keeps the steps one under the other, or clears the screen at each one |
| `Q` | Stops and returns to the menu |
| `G` | At the end, or after `Q`, saves the run in `resultados/` |

The plain version uses only `Enter`, and `q` with `Enter` to leave. To skip the menu:

```bash
python3 main.py data/lote_1_best_fit.csv     # that file
python3 main.py --exportar                   # saves the run when it ends
python3 main.py --pantalla-fija              # clears the screen at each step
python3 main.py --sin-color                  # no colors
```

## <picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/csv-dark.svg"><img src="docs/img/icons/csv-light.svg" alt="" width="26" align="absmiddle"></picture> The CSV file

One row for each process: name, memory in KB, when it arrives and how long it needs the CPU.

```csv
P1,120,0,8
P2,150,1,4
P3,100,2,9
```

| Column | Values |
|---|---|
| `id_proceso` | Up to 10 letters, numbers, `_`, `-` or `.`, without repeating |
| `tamanio` | From 1 to 450 |
| `t_arribo` | From 0 to 999 |
| `t_irrupcion` | From 1 to 999 |

It also reads what Excel saves: `;` or tabs between columns, a heading, empty lines and the encoding of Windows. A line that starts with `#` is a comment.

<details>
<summary><b>The sets of processes that come with it, and their results</b></summary>

| File in `data/` | What it shows | End | Turnaround | Waiting | Throughput |
|---|---|---:|---:|---:|---:|
| `procesos_demo.csv` | Preemption, suspension and fragmentation | 31 | 14.00 | 8.83 | 0.1935 |
| `lote_1_best_fit.csv` | The smallest hole wins, even if a bigger one comes first | 47 | 17.86 | 11.14 | 0.1489 |
| `lote_2_cupo_10_procesos.csv` | 10 processes: no slots and no memory | 28 | 13.30 | 10.50 | 0.3571 |
| `lote_3_cpu_ociosa_memoria_exacta.csv` | An idle CPU, and a process of exactly 450K | 17 | 2.20 | 0.20 | 0.2941 |
| `lote_4_empate_srtf.csv` | A tie: the one on the CPU keeps it | 34 | 14.50 | 8.83 | 0.1765 |
| `catedra_lote_1.csv` | From the teachers | 22 | 2.60 | 0.40 | 0.2273 |
| `catedra_lote_2.csv` | From the teachers | 56 | 26.20 | 15.00 | 0.0893 |
| `catedra_lote_3.csv` | From the teachers | 55 | 20.00 | 13.12 | 0.1455 |
| `catedra_lote_4.csv` | From the teachers | 56 | 15.90 | 10.30 | 0.1786 |
| `catedra_lote_5.csv` | From the teachers. P2 asks for 451K and is dropped | 9 | 6.00 | 1.50 | 0.2222 |
| `catedra_lote_6.csv` | From the teachers. P11 and P12 are dropped: 10 at most | 45 | 19.40 | 14.90 | 0.2222 |

</details>

## <picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/how-dark.svg"><img src="docs/img/icons/how-light.svg" alt="" width="26" align="absmiddle"></picture> How it works

<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="docs/img/en/states-phone-dark.svg">
  <source media="(max-width: 600px)" srcset="docs/img/en/states-phone-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="docs/img/en/states-dark.svg">
  <img src="docs/img/en/states-light.svg" alt="The states of a process: NUEVO, LISTO, LISTO_SUSPENDIDO, EJECUCION and TERMINADO, and what has to happen to go from one to another" width="100%">
</picture>

The memory has 550K: 100K for the system and 450K that are split into partitions of the exact size of each process (MVT). When a process ends, everything happens in the same instant and in this order:

1. Its partition becomes a hole, and joins the holes at its sides.
2. The suspended ones try again, in order of arrival to the queue. If the first one does not fit, the next one still gets its try.
3. The new ones that were waiting for a slot come in, and then the ones that arrive right now.
4. SRTF picks the one with the least time left. The CPU is never idle if somebody is ready.

<details>
<summary><b>What happens in a tie</b></summary>

| Tie | Who wins |
|---|---|
| Time left, against the one on the CPU | The one on the CPU: changing would gain nothing |
| Time left, among those who wait | The one that arrived first, and then by name in alphabetical order: `P10` goes before `P2` |
| Two holes of the same size | The one with the lowest address |
| Two arrivals at the same time | The order of the file |

</details>

<details>
<summary><b>How the code is organized</b></summary>

```mermaid
flowchart TB
    main["main.py · menu and clock loop"] --> carga["carga.py · reads the CSV"]
    main --> plan["planificador.py · SRTF and the clock"]
    plan --> adm["admision.py · queues and the 5 slots"]
    adm --> mem["memoria.py · MVT and Best-Fit"]
    plan --> mem
    adm --> est["estados.py · which changes are allowed"]
    main --> pres["presentacion.py · plain text"]
    pres --> stats["estadisticas.py · the report"]
    interfaz["interfaz/ · colors, charts, saving"] -.-> main
    interfaz -.-> pres
```

The teachers asked for two parts. `core/` is what the assignment requires, with one file for each responsibility, and `interfaz/` only changes how it is shown. A [test](tests/test_separacion.py) checks that `core/` imports nothing from `interfaz/`, and that both give the same simulation.

`core/` is commented line by line, to study it for the oral exam: [`00_LEEME.md`](core/00_LEEME.md) says in which order to read it, and [`docs/coloquio`](docs/coloquio) has a file to try each rule. The code and its comments are in Spanish.

</details>

## <picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/limits-dark.svg"><img src="docs/img/icons/limits-light.svg" alt="" width="26" align="absmiddle"></picture> Limits

- **It follows the assignment:** one CPU, no input or output (so there is no `BLOQUEADO` state), 10 processes at most and whole units of time.
- **It joins holes, but it does not move processes.** There is no compaction, so fragmentation can last until somebody ends.
- **The colors are meant for a dark terminal.** On a light one everything can be read, but the yellow names look pale: `--sin-color` turns them off.
- **A step is longer than a small window.** You may have to scroll up to see its events, so it is better maximized.

## <picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/dev-dark.svg"><img src="docs/img/icons/dev-light.svg" alt="" width="26" align="absmiddle"></picture> Contributing

```bash
python3 -m unittest discover -s tests
```

They are 95 tests and take about 2 seconds. One of them compares the simulator, instant by instant, with a [second one](tests/test_robustez.py) written apart from the same rules, over 800 random sets of processes. GitHub Actions runs them on Windows and Linux with each change, builds both programs and opens them.

<details>
<summary><b>Build the program</b></summary>

```bash
python3 -m pip install -r requirements-empaquetado.txt
python3 empaquetar.py
```

It runs the tests, makes the executable with PyInstaller and leaves the ZIP in `entrega/`. Each system builds its own.

</details>

## <picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/report-dark.svg"><img src="docs/img/icons/report-light.svg" alt="" width="26" align="absmiddle"></picture> The group

Final project of **Group 15** for *Sistemas Operativos* (Operating Systems), Information Systems Engineering, UTN Facultad Regional Resistencia, 2026, section K 2.1. It was written by Cain Abel Bader Soraire, Carlos Alfredo Gonzalez, Agustin Nazareno Leiva Romero, Mauricio Guillermo Seelaff, Alejandro Valentin Torres, [Braian Leonel Wolkowyski](https://github.com/wolkowyski) and Lucas Maximiliano Zurano Lang.

What we handed in is [version 1.0](https://github.com/wolkowyski/KernelFlow-SO-Grupo15/releases/tag/v1.0), with the [report of the simulations](docs/Informe_Simulaciones_Grupo15.docx) and the [user guide](docs/HOWTO_KernelFlow_Grupo15.docx). There are also the [flowchart](https://drive.google.com/file/d/1SHgLzj9BOfEBwsSJKS4dxIwl1VEnXMCb/view?usp=sharing), the [video of the first sprint](https://youtu.be/IwoRyFjnta0) and the [notes of the development](docs/desarrollo), all in Spanish.

## <picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/license-dark.svg"><img src="docs/img/icons/license-light.svg" alt="" width="26" align="absmiddle"></picture> License

[MIT](LICENSE) © 2026 the seven members of Group 15. The files `data/catedra_lote_*.csv` were written by the teachers of the course.
