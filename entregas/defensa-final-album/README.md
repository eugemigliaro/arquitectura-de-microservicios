# Defensa final del TP: Álbum 2026

Presentación de la defensa final, hecha con [manim-slides](https://github.com/jeertmans/manim-slides) 5.7
(manim 0.21). Sigue la guía de la cátedra para la defensa (`E07`): el reparto de tiempo, los criterios de la
rúbrica, el guion de demo de 13 pasos y las 14 preguntas probables. El resumen está en
`wiki/temas/presentacion-final-album.md`.

El contenido sale del repositorio del TP: `docs/arquitectura.md`, `docs/analisis-ddd.md`, `docs/cicd.md`,
`docs/adr/` y el código de `services/` e `integration/`. Cada diapositiva cita su fuente al pie.

## Escenas

| Orden | Escena | Archivo | Bloque de la rúbrica | Tiempo | Diapositivas |
|---:|---|---|---|---:|---:|
| 1 | `Apertura` | `s0_apertura.py` | Portada, problema, tres ideas, condición previa y agenda | 1 min | 6 |
| 2 | `Arquitectura` | `s1_arquitectura.py` | Fronteras y arquitectura, 20 % | 4 min | 11 |
| 3 | `Dominio` | `s2_dominio.py` | Modelo de dominio, 15 % | 3 min | 9 |
| 4 | `Saga` | `s3_coordinacion.py` | Coordinación distribuida, 20 %: estilo, máquina de estados y camino feliz | 3 min | 12 |
| 5 | `Fallas` | `s3_coordinacion.py` | Coordinación distribuida: rechazo, compensación, caídas, carreras y respuesta perdida | 5 min | 14 |
| 6 | `Idempotencia` | `s4_idempotencia.py` | Idempotencia y consistencia, 20 % | 5 min | 10 |
| 7 | `Observabilidad` | `s5_observabilidad.py` | Observabilidad y demo, 15 % | 3 min | 7 |
| 8 | `CiCd` | `s6_cicd.py` | CI/CD y GitOps, condición previa | 3 min | 7 |
| 9 | `Cierre` | `s7_cierre.py` | Justificación, 10 %, y preguntas | 2 min | 5 |
| 10 | `Respaldo` | `s8_respaldo.py` | Apéndice: una diapositiva por pregunta probable | — | 15 |

Los tiempos son los de `E07` para 25 a 30 minutos. Cada bloque con demo termina en una diapositiva
**DEMO EN VIVO** con los pasos del guion oficial que le tocan y qué tiene que verse. `guion.md` tiene el
detalle: qué decir, qué comandos correr y el plan B de cada paso.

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
make html             # respaldo: un HTML autocontenido; la tecla S abre las notas
make pdf              # respaldo estático: el último cuadro de cada diapositiva
```

`manim-slides present` reproduce cada animación y se detiene al final de la diapositiva. Las notas de
cada diapositiva son el texto que dice el orador; se ven en la ventana de información (`make present-doble`)
o en el HTML.

## Quién presenta

`estilo.py` define `ORADORES`, que aparece arriba a la derecha de cada diapositiva. Es una **sugerencia** según
quién trabajó cada parte; la guía pide que cada integrante hable de algo que construyó. Para cambiarla,
editar el diccionario y volver a renderizar.

## Archivos

| Archivo | Contenido |
|---|---|
| `estilo.py` | Paleta (un color por servicio), tipografías, helpers de dibujo y la clase `Base` con encabezado, título, pie de fuente, notas y diapositiva de demo |
| `s0_…s8_*.py` | Una escena por bloque |
| `guion.md` | Tiempos, oradores, guion de la demo con comandos, plan B y pendientes antes de la defensa |
| `Makefile` | Render, presentación y exportación |

`media/`, `slides/` y `salida/` son generados y están en `.gitignore`.
