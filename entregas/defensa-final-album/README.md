# Defensa final del TP: Álbum 2026

Presentación de la defensa final, hecha con [manim-slides](https://github.com/jeertmans/manim-slides) 5.7
(manim 0.21). El resumen de la guía de la defensa está en `wiki/temas/presentacion-final-album.md`.

Las diapositivas son **apoyo visual**: en pantalla van diagramas, títulos cortos y frases breves. Lo que se
dice, los tiempos, quién presenta, el paso a paso de la demo y las referencias a la documentación del TP van
en las notas del presentador, en `guion-hablado.md` y en `guion.md`, nunca en la diapositiva.

Para ensayar: [`guion-hablado.md`](guion-hablado.md) tiene lo que dice cada orador, diapositiva por
diapositiva, y las respuestas a las preguntas probables. Está pensado para leerlo en el celular.

El contenido sale del repositorio del TP: `docs/arquitectura.md`, `docs/analisis-ddd.md`, `docs/cicd.md`,
`docs/adr/` y el código de `services/` e `integration/`.

## Escenas

| Orden | Escena | Archivo | Contenido | Tiempo | Diapositivas |
|---:|---|---|---|---:|---:|
| 1 | `Apertura` | `s0_apertura.py` | Portada, lo que no puede pasar, tres ideas y lo que corre hoy | 1 min | 5 |
| 2 | `Arquitectura` | `s1_arquitectura.py` | Contextos, contenedores, propiedad de los datos, comunicación | 4 min | 11 |
| 3 | `Dominio` | `s2_dominio.py` | Figurita y copia, última copia, reglas y agregados | 3 min | 9 |
| 4 | `Saga` | `s3_coordinacion.py` | Saga orquestada, estados de la operación, intercambio exitoso | 3 min | 12 |
| 5 | `Fallas` | `s3_coordinacion.py` | Rechazo, compensación, caídas, carreras y respuesta perdida | 5 min | 14 |
| 6 | `Idempotencia` | `s4_idempotencia.py` | Clave de idempotencia, duplicados, orden, outbox, concurrencia | 5 min | 10 |
| 7 | `Observabilidad` | `s5_observabilidad.py` | Propagación, traces, invariante de oro, vista del operador | 3 min | 7 |
| 8 | `CiCd` | `s6_cicd.py` | Pipeline y GitOps, gates, una imagen en tres ambientes, rollback | 3 min | 7 |
| 9 | `Cierre` | `s7_cierre.py` | Decisiones, límites, cambios, conclusión | 2 min | 5 |
| 10 | `Respaldo` | `s8_respaldo.py` | Una diapositiva por tema de las preguntas probables | — | 13 |

Cada bloque con demo termina en una diapositiva **Demo en vivo** que solo nombra lo que se va a ver; el
paso a paso, los comandos y el plan B están en `guion.md` y en las notas de esa diapositiva.

## Requisitos

- `manim-slides` con PySide6, instalado por ejemplo con `uv tool install "manim-slides[pyside6-full]"`.
- Tipografías Inter y Ubuntu Mono instaladas en el sistema.
- `pdftoppm` solo para revisar las diapositivas como imágenes.

## Uso

```sh
make preview          # todas las escenas en 480p, para revisar (unos 15 minutos)
make render           # 1080p, para la defensa
make Saga CALIDAD=l   # una escena sola
make present          # pantalla completa; flechas o espacio para avanzar
make present-doble    # diapositivas en el proyector y notas del presentador en la laptop
make respaldo N=4     # solo el respaldo, desde su cuarta diapositiva (mapa en guion.md)
make html             # respaldo: un HTML autocontenido; la tecla S abre las notas, Esc la vista general
make pdf              # respaldo estático: el último cuadro de cada diapositiva
```

`manim-slides present` reproduce cada animación y se detiene al final de la diapositiva. Las notas se ven
en la ventana de información (`make present-doble`) o en el HTML.

## Revisión del layout

`revision.py` revisa el último estado de cada diapositiva mientras se renderiza. Se activa con una variable
de entorno:

```sh
REVISAR_LAYOUT=1 make preview
```

Deja un informe por escena en `salida/revision/<Escena>.txt`, numerado como las páginas de `make pdf`, con:

- texto que cruza el borde de una caja o queda pegado a él, por dentro o por fuera;
- cajas que se pisan sin que una contenga a la otra;
- textos superpuestos;
- flechas cuya punta cae sobre un texto, que atraviesan un texto o que no llegan a ningún objeto;
- objetos fuera del cuadro.

Es una heurística sobre rectángulos alineados a los ejes: marca candidatos que después se miran en el PDF.

## Archivos

| Archivo | Contenido |
|---|---|
| `estilo.py` | Paleta (un color por servicio), tipografías, helpers de dibujo y la clase `Base` con encabezado de sección, título, notas, diapositiva de demo y el gancho de revisión |
| `revision.py` | Verificador del layout que se activa con `REVISAR_LAYOUT=1` |
| `s0_…s8_*.py` | Una escena por bloque |
| `guion-hablado.md` | Lo que dice cada orador, con un clic por diapositiva, la narración de la demo y las respuestas a las preguntas |
| `guion.md` | Tiempos, quién presenta, guion de la demo con comandos, plan B, mapa del respaldo y pendientes |
| `Makefile` | Render, presentación y exportación |

`media/`, `slides/` y `salida/` son generados y están en `.gitignore`.
