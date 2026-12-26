# FDE en la práctica: De datos sucios e imprevistos a la entrega de agentes de IA - Listados de código

[English](README.md) | [日本語](README.ja.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | [Deutsch](README.de.md) | Español

## Sobre este libro

Los proyectos de IA suelen funcionar en el entorno de demostración, pero en la sede del cliente aparecen problemas: los datos sucios no se asumen, los permisos de los agentes no están restringidos, los resultados no tienen una regla de eval con la que medirse, no hay vuelta atrás tras un incidente y en el traspaso solo queda un montón de documentos. Este libro gira en torno a esa cadena de entrega y toma cuatro repositorios lab que lo acompañan como esqueleto; en cuatro volúmenes y 28 capítulos convierte la ingesta de datos sucios, los permisos y guardarraíles, el eval y la regresión, y la vuelta atrás y el traspaso ante fallos en ingeniería verificable, paso a paso; cada capítulo ofrece un entregable verificable y un conjunto de cifras medidas comparativas antes y después del experimento.

Este libro se dirige a ingenieros de soluciones, ingenieros de entrega e ingenieros de aplicaciones de IA que ya entregan proyectos de IA pero carecen de métodos de ingeniería, y también a ingenieros de backend y de datos de nivel intermedio-avanzado que quieran orientarse hacia el rol FDE. Todo el libro se centra en la propia entrega de ingeniería; la percepción del puesto, la búsqueda de empleo y la retribución quedan fuera de su alcance. Todas las cifras medidas proceden de los cuatro repositorios lab que acompañan al libro; los datos sintéticos usan una semilla fija y pueden volver a ejecutarse sin conexión, sin servicios externos ni acceso a internet.

Al terminar el libro te llevarás una cadena completa de entregables: una capa de ingesta con contratos y alertas, una batería de pruebas de escalada de privilegios reproducible, un registro de eval con lecturas de cobertura y tasa de intercepción, guiones de vuelta atrás y runbooks y, por último, la firma punto por punto de una lista de cinco piezas: IaC, evals, servidor MCP, runbook y owner capacitado.

## Características del libro

- Cuatro repositorios lab que acompañan al libro recorren toda la obra: el entregable de cada capítulo aterriza en un repositorio ejecutable y las lecturas medidas pueden volver a obtenerse con una etiqueta congelada (fde-dirty-data, fde-agent-sandbox, fde-eval-kit, fde-chaos-rollback).
- Un entregable verificable por capítulo: contrato, tabla de autorización, conjunto de casos de prueba, guion de vuelta atrás, runbook o lista de verificación; al terminar, el lector tiene algo ejecutable en la mano.
- Cifras comparativas antes y después del experimento en cada capítulo: tasa de omisión, tasa de intercepción, tiempo de recuperación y tasa de aprobación se tabulan punto por punto; no hay afirmaciones sin números.
- Disciplina de medición uniforme en todo el libro: los datos sintéticos son reproducibles con la semilla fija 20261219, los argumentos públicos se citan en cada lugar y se presentan en una columna separada de las lecturas del lab, y las lecturas reales de reloj se anotan como medidas en esa ejecución y variarán al repetirla.
- Los dos pasos que más se suelen omitir tienen su propio volumen: construir conjuntos de eval y consolidar la generalización ocupan un volumen entero (capítulos 15-21), al mismo nivel que la ingesta y los guardarraíles.
- La obra cierra con un mapa de capacidades de entrega: los capítulos 27-28 hacen la conciliación conjunta de los cuatro repositorios, el capítulo 27 coteja los entregables línea por línea y el lector localiza, según sus carencias autoevaluadas, los capítulos a releer.

## Repositorios de ejemplo

Este repositorio contiene extractos de código desglosados por capítulo; los proyectos completos y ejecutables están en los cuatro repositorios lab siguientes, y todos los entregables del libro se rigen por la etiqueta congelada.

| Repositorio | Descripción |
| :--- | :--- |
| fde-dirty-data | Volumen 1: ingesta de datos sucios (capítulos 1-7), repositorio de medición, etiqueta congelada v0.2.0-20261220, https://github.com/zcqiand/fde-dirty-data |
| fde-agent-sandbox | Volumen 2: permisos y guardarraíles (capítulos 8-14), repositorio de medición, etiqueta congelada v0.2.0-20261220, https://github.com/zcqiand/fde-agent-sandbox |
| fde-eval-kit | Volumen 3: eval y regresión (capítulos 15-21), repositorio de medición, etiqueta congelada v0.2.1-20261220, https://github.com/zcqiand/fde-eval-kit |
| fde-chaos-rollback | Volumen 4: fallos, vuelta atrás y traspaso (capítulos 22-26), repositorio de medición, etiqueta congelada v0.2.0-20261220, https://github.com/zcqiand/fde-chaos-rollback |

> Los capítulos 27-28 son capítulos de resumen conjunto de los cuatro repositorios; las lecturas provienen de la conciliación conjunta de reports/summary.json de los cuatro repositorios.

## Sobre los listados de código

Todos los listados de código del libro están reunidos en este directorio y corresponden a los bloques de título "代码清单 N-M" (Listado N-M) del manuscrito.

### Entorno de ejecución

```bash
- Python 3.11 o superior (entorno medido en los cuatro repositorios: 3.11.7).
- Dependencias de ejecución: pandas 2.3.3, numpy 2.4.6, pyarrow 26.0.1.
- Dependencias de desarrollo: pytest 9.2.0, ruff 0.15.21, mypy 1.20.2; solo para desarrollo, no entran en la ejecución.
- Repetición sin conexión: en cada repositorio, ejecuta python scripts/make_reports.py para regenerar todas las lecturas, semilla fija 20261219; sin servicios externos, sin Docker, sin internet, sin API key.
- Las lecturas de puntuación por nivel de modelo del capítulo 17 provienen de la reproducción sin conexión de fixtures grabados (MiniMax-M3, endpoint compatible con OpenAI); al repetir no se llama a ningún modelo real.
```

### Estructura de directorios

```
src/
├── 代码清单1-* … 代码清单27-*   # Capítulos 1-27, 111 archivos de listado en total (nombre 「代码清单N-M_ 描述.扩展名」, es decir, ListingN-M_description.ext)
└── extracted_code_manifest.json   # Índice de todos los listados (title/lang/chapter_file/line/extracted_file/source)
```
