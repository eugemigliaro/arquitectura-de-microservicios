# Presentación de la defensa final del Álbum 2026 (manim-slides 5.7).
# `make preview` renderiza rápido (480p); `make render` en 1080p para la defensa.

ESCENAS := Apertura Arquitectura Dominio Saga Fallas Idempotencia Observabilidad CiCd Cierre Respaldo
ARCHIVO_Apertura := s0_apertura.py
ARCHIVO_Arquitectura := s1_arquitectura.py
ARCHIVO_Dominio := s2_dominio.py
ARCHIVO_Saga := s3_coordinacion.py
ARCHIVO_Fallas := s3_coordinacion.py
ARCHIVO_Idempotencia := s4_idempotencia.py
ARCHIVO_Observabilidad := s5_observabilidad.py
ARCHIVO_CiCd := s6_cicd.py
ARCHIVO_Cierre := s7_cierre.py
ARCHIVO_Respaldo := s8_respaldo.py

# Calidad de manim: l (480p), m (720p), h (1080p), k (4K). Va en forma larga a propósito:
# manim-slides toma la h de `-qh` como su propio -h y solo muestra la ayuda.
CALIDAD ?= h

.PHONY: preview render present present-doble respaldo html pdf limpiar $(ESCENAS)

# Una escena sola: `make Saga CALIDAD=l`
$(ESCENAS):
	manim-slides render --quality=$(CALIDAD) $(ARCHIVO_$@) $@

render:
	@for e in $(ESCENAS); do $(MAKE) --no-print-directory $$e CALIDAD=$(CALIDAD) || exit 1; done

preview:
	$(MAKE) render CALIDAD=l

# Pantalla completa en el proyector; las notas van en la ventana de información.
present:
	manim-slides present --full-screen --hide-mouse $(ESCENAS)

# Con dos pantallas: diapositivas en la 1 y notas del presentador en la 0.
present-doble:
	manim-slides present --full-screen --hide-mouse --screen 1 --show-info-window --info-window-screen 0 $(ESCENAS)

# Solo el respaldo, desde la diapositiva N (1 es la primera): `make respaldo N=4`
N ?= 1
respaldo:
	manim-slides present --full-screen --hide-mouse --start-at-slide-number $$(($(N) - 1)) Respaldo

# Respaldo sin manim-slides: un HTML autocontenido (reveal.js, notas con la tecla S) y un PDF estático.
html:
	mkdir -p salida
	manim-slides convert --to html --one-file -cshow_notes=true $(ESCENAS) salida/defensa.html

pdf:
	mkdir -p salida
	manim-slides convert --to pdf $(ESCENAS) salida/defensa.pdf

limpiar:
	rm -rf media slides salida __pycache__
