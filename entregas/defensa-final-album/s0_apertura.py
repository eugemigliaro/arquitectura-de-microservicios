import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from manim import *  # noqa: E402,F403

from estilo import *  # noqa: E402,F403


class Apertura(Base):
    seccion = "Álbum de Figuritas"

    def construct(self):
        self.portada()
        self.problema()
        self.tres_ideas()
        self.lo_que_corre()
        self.agenda()

    # ------------------------------------------------------------------
    def portada(self):
        self.diapo(
            "Portada. Presentarse en una línea: grupo 10, cuatro integrantes. "
            "Anticipar que la defensa es una demo con fallas a propósito, sobre AKS."
        )
        arriba = T("Arquitectura de Microservicios · 2026 · Grupo 10", size=20, color=MUTED)
        titulo = T("Álbum de Figuritas", size=66, weight="SEMIBOLD")
        sub = T("Mundial 2026", size=32, color=FG)
        gente = T(INTEGRANTES, size=20, color=MUTED)
        bloque = VGroup(arriba, titulo, sub, gente).arrange(DOWN, buff=0.3)
        bloque.shift(UP * 0.7)
        chips = VGroup(*[chip(n, c, size=15) for n, c in SERVICIOS.items()])
        chips.arrange_in_grid(rows=2, cols=3, buff=(0.25, 0.2))
        chips.next_to(bloque, DOWN, buff=0.7)
        self.play(FadeIn(arriba, shift=DOWN * 0.1), Write(titulo), run_time=1.2)
        self.play(FadeIn(sub, shift=UP * 0.1), FadeIn(gente), run_time=0.7)
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.15) for c in chips], lag_ratio=0.12),
                  run_time=1.2)

    # ------------------------------------------------------------------
    def problema(self):
        self.diapo(
            "Empezar por el problema, no por la tecnología. La copia es la unidad de valor: "
            "si se duplica, se pierde o queda apartada, el álbum deja de ser confiable. "
            "Es el invariante de oro (RF-39)."
        )
        self.despejar(titulo=False)
        self.encabezado()
        self.titular("El problema")
        c = copia("ARG-10", ident="copia 7f3a", w=1.2, h=1.55, size=24)
        c.move_to(UP * 1.25)
        self.play(FadeIn(c, scale=0.8), run_time=0.6)

        # Tres amenazas
        xs = [-4.3, 0, 4.3]
        etiquetas = ["se duplica", "se pierde", "queda apartada\npara siempre"]
        amenazas = VGroup()
        for x, et in zip(xs, etiquetas):
            t = T(et, size=24, color=BAD)
            t.move_to(np.array([x, -1.75, 0])).align_to(np.array([0, -1.45, 0]), UP)
            amenazas.add(t)

        # 1. duplicación: la misma copia aparece dos veces
        dobles = VGroup(c.copy(), c.copy())
        self.play(dobles[0].animate.move_to(np.array([-4.75, -0.6, 0])).scale(0.6),
                  dobles[1].animate.move_to(np.array([-3.85, -0.6, 0])).scale(0.6), FadeIn(amenazas[0]),
                  run_time=0.8)
        # 2. pérdida: queda solo el contorno punteado donde estaba la copia
        hueco = DashedVMobject(RoundedRectangle(corner_radius=0.06, width=0.72, height=0.93,
                                                stroke_color=BAD, stroke_width=2), num_dashes=22)
        hueco.move_to(np.array([0, -0.6, 0]))
        perdida = c.copy()
        self.play(perdida.animate.move_to(np.array([0, -0.6, 0])).scale(0.6).set_opacity(0),
                  FadeIn(hueco), FadeIn(amenazas[1]), run_time=0.8)
        q = T("?", size=34, color=BAD).move_to(hueco)
        # 3. reserva eterna: el candado va arriba de la copia, sin tocar su borde
        trabada = c.copy()
        self.play(trabada.animate.move_to(np.array([4.3, -0.6, 0])).scale(0.6), FadeIn(amenazas[2]),
                  run_time=0.8)
        lock = candado(WARN, s=0.34, etiqueta="∞", size=22).next_to(trabada, UP, buff=0.12)
        self.play(FadeIn(q), FadeIn(lock, scale=1.4), run_time=0.6)

        frase = MK(
            f"Ninguna copia se {b('pierde')}, se {b('duplica')} ni queda {b('apartada para siempre')},\n"
            "aunque falle la red, un servicio o el cliente.",
            size=28, line_spacing=1.0)
        frase.to_edge(DOWN, buff=0.75)
        self.diapo("Leer la frase. Es lo que el resto de la presentación demuestra.")
        self.play(FadeIn(frase, shift=UP * 0.15), run_time=0.8)

    # ------------------------------------------------------------------
    def tres_ideas(self):
        self.diapo(
            "Las tres ideas que sostienen todo. Volvemos a ellas al cierre. "
            "Cada una tiene su bloque y su demo."
        )
        self.despejar()
        self.titular("Tres ideas")
        datos = [
            ("1", "Un único dueño\npor dato", "Ninguna base compartida.\nLos demás piden por gRPC\no escuchan eventos.", C_COL),
            ("2", "Reserva →\nconfirmación →\ncompensación", "Saga orquestada con\npunto de no retorno\ny recuperador.", C_INT),
            ("3", "Todo es\nidempotente", "API, comandos internos\ny consumidores: repetir\nno cambia nada.", C_RET),
        ]
        cols = VGroup()
        textos = []
        for num, cab, cuerpo, color in datos:
            n = T(num, size=54, color=color, weight=BOLD)
            h = T(cab, size=28, weight="SEMIBOLD", line_spacing=0.9)
            cpo = T(cuerpo, size=21, color=MUTED, line_spacing=0.9)
            textos.append(VGroup(n, h, cpo).arrange(DOWN, buff=0.3, aligned_edge=LEFT))
        # la misma escala en las tres tarjetas, para que los tamaños de letra coincidan
        escala = min(1.0, *[min(3.3 / g.width, 3.6 / g.height) for g in textos])
        for g, (_, _, _, color) in zip(textos, datos):
            g.scale(escala)
            fondo = RoundedRectangle(width=4.0, height=4.3, corner_radius=0.18, stroke_color=color,
                                     stroke_width=2, fill_color=color, fill_opacity=0.06)
            g.move_to(fondo).align_to(fondo, UP).shift(DOWN * 0.35)
            g.align_to(fondo, LEFT).shift(RIGHT * 0.35)
            cols.add(VGroup(fondo, g))
        cols.arrange(RIGHT, buff=0.35).shift(DOWN * 0.35)
        self.play(LaggedStart(*[FadeIn(cc, shift=UP * 0.2) for cc in cols], lag_ratio=0.3), run_time=1.6)

    # ------------------------------------------------------------------
    def lo_que_corre(self):
        self.diapo(
            "Contexto rápido de lo que corre hoy (es la condición previa de la cátedra: RNF-01 a RNF-06 y GitOps). "
            "La evidencia en vivo va en el bloque de CI/CD."
        )
        self.despejar()
        self.titular("Lo que corre hoy")
        datos = [
            ("6", "servicios", C_COL),
            ("3", "ambientes\ndev · staging · prod", C_INT),
            ("1", "cluster AKS", C_PAN),
            ("36", "pruebas de integración\nen cada pipeline", C_RET),
        ]
        tiles = VGroup()
        for num, txt, color in datos:
            fondo = RoundedRectangle(width=2.9, height=2.6, corner_radius=0.16, stroke_color=color,
                                     stroke_width=2, fill_color=color, fill_opacity=0.06)
            n = T(num, size=72, color=color, weight=BOLD)
            t = T(txt, size=20, color=FG, line_spacing=0.9)
            ajustar(t, 2.5)
            # números a la misma altura en las cuatro tarjetas; el rótulo cuelga debajo
            n.move_to(fondo.get_center() + UP * 0.38)
            t.next_to(n, DOWN, buff=0.22)
            tiles.add(VGroup(fondo, n, t))
        tiles.arrange(RIGHT, buff=0.3).shift(UP * 0.35)
        self.play(LaggedStart(*[FadeIn(t_, shift=UP * 0.15) for t_ in tiles], lag_ratio=0.15), run_time=1.2)
        extra = VGroup(
            VGroup(tilde(s=0.3), T("Login con Google", size=24)).arrange(RIGHT, buff=0.2),
            VGroup(tilde(s=0.3), T("GitOps: el pipeline nunca toca el cluster", size=24)).arrange(RIGHT, buff=0.2),
        ).arrange(RIGHT, buff=0.9)
        extra.next_to(tiles, DOWN, buff=0.7)
        self.play(FadeIn(extra, shift=UP * 0.1), run_time=0.6)

    # ------------------------------------------------------------------
    def agenda(self):
        self.diapo(
            "Agenda. Tiempos de E07 (28 minutos): arquitectura 4, dominio 3, coordinación 8, idempotencia 5, "
            "observabilidad 3, CI/CD 3, cierre 2. El 60 % de la nota está en fronteras, coordinación e "
            "idempotencia. Quién presenta cada bloque está en guion.md."
        )
        self.despejar()
        self.titular("Agenda")
        bloques = [
            ("Arquitectura", C_COL),
            ("Modelo de dominio", C_COL),
            ("Coordinación distribuida", C_INT),
            ("Idempotencia y consistencia", C_RET),
            ("Observabilidad", C_PAN),
            ("CI/CD y GitOps", C_SUP),
            ("Decisiones", HL),
        ]
        filas = VGroup()
        for i, (nombre, color) in enumerate(bloques):
            base = 2.0 - i * 0.68
            n = T(f"{i + 1}", size=26, color=color, weight=BOLD)
            t = T(nombre, size=30, color=FG)
            # número en una columna, texto en otra, las dos sobre la misma línea base
            n.move_to(np.array([0, 0, 0]), aligned_edge=RIGHT).shift(UP * (base - n[0].get_bottom()[1]))
            t.move_to(np.array([0.45, 0, 0]), aligned_edge=LEFT).shift(UP * (base - t[0].get_bottom()[1]))
            filas.add(VGroup(n, t))
        filas.set_x(0).shift(DOWN * 0.3)
        self.play(LaggedStart(*[FadeIn(f, shift=RIGHT * 0.1) for f in filas], lag_ratio=0.12), run_time=1.4)
