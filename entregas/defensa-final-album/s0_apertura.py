import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from manim import *  # noqa: E402,F403

from estilo import *  # noqa: E402,F403


class Apertura(Base):
    seccion = "Defensa final"
    peso = ""
    bloque = "apertura"

    def construct(self):
        self.portada()
        self.problema()
        self.tres_ideas()
        self.condicion_previa()
        self.agenda()

    # ------------------------------------------------------------------
    def portada(self):
        self.diapo(
            "Portada. Presentarse en una línea: grupo 10, cuatro integrantes. "
            "Anticipar que la defensa es una demo con fallas a propósito, sobre AKS."
        )
        arriba = T("Arquitectura de Microservicios · 2026 · Grupo 10", size=20, color=MUTED)
        titulo = T("Álbum de Figuritas", size=66, weight="SEMIBOLD")
        sub = T("Mundial 2026 — defensa final", size=32, color=FG)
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
        self.titular("El problema", "Una copia es la unidad de valor del sistema")
        c = copia("ARG-10", ident="copia 7f3a", w=1.2, h=1.55, size=24)
        c.move_to(UP * 1.35)
        self.play(FadeIn(c, scale=0.8), run_time=0.6)

        # Tres amenazas
        xs = [-4.3, 0, 4.3]
        etiquetas = ["se duplica", "se pierde", "queda apartada\npara siempre"]
        amenazas = VGroup()
        for x, et in zip(xs, etiquetas):
            t = T(et, size=24, color=BAD)
            t.move_to(np.array([x, -1.75, 0]))
            amenazas.add(t)

        # 1. duplicación
        fantasma = c.copy().set_opacity(0.45)
        self.play(fantasma.animate.move_to(np.array([-4.3, -0.55, 0])).scale(0.6), FadeIn(amenazas[0]),
                  run_time=0.8)
        x1 = cruz(s=0.6).move_to(fantasma)
        # 2. pérdida
        perdida = c.copy()
        self.play(perdida.animate.move_to(np.array([0, -0.55, 0])).scale(0.6).set_opacity(0.12),
                  FadeIn(amenazas[1]), run_time=0.8)
        q = T("?", size=40, color=BAD).move_to(perdida)
        # 3. reserva eterna
        trabada = c.copy()
        self.play(trabada.animate.move_to(np.array([4.3, -0.55, 0])).scale(0.6), FadeIn(amenazas[2]),
                  run_time=0.8)
        lock = candado(WARN, s=0.42, etiqueta="∞", size=24).move_to(trabada.get_corner(UR) + np.array([0.15, 0.1, 0]))
        self.play(FadeIn(q), FadeIn(lock, scale=1.4), run_time=0.6)

        frase = MK(
            f"Ninguna copia se {b('pierde')}, se {b('duplica')} ni queda {b('apartada para siempre')}"
            " —\naunque falle la red, un servicio o el cliente.",
            size=28, line_spacing=1.0)
        frase.to_edge(DOWN, buff=0.75)
        tachas = VGroup(x1, cruz(s=0.6).move_to(perdida), cruz(s=0.6).move_to(trabada))
        self.diapo("Leer la frase. Es lo que el resto de la presentación demuestra.")
        self.play(LaggedStart(*[Create(x) for x in tachas], lag_ratio=0.25), run_time=0.9)
        self.play(FadeIn(frase, shift=UP * 0.15), run_time=0.8)
        self.pie("Invariante de oro · RF-39 de la consigna funcional v1.1")

    # ------------------------------------------------------------------
    def tres_ideas(self):
        self.diapo(
            "Las tres ideas que sostienen todo. Volvemos a ellas al cierre. "
            "Cada una tiene su bloque y su demo."
        )
        self.despejar()
        self.titular("Tres ideas sostienen el diseño")
        datos = [
            ("1", "Un único dueño\npor dato", "Ninguna base compartida.\nLos demás piden por gRPC\no escuchan eventos.", C_COL),
            ("2", "Reserva → confirmación\n→ compensación", "Saga orquestada con\npunto de no retorno\ny recuperador.", C_INT),
            ("3", "Todo es\nidempotente", "API, comandos internos\ny consumidores: repetir\nno cambia nada.", C_RET),
        ]
        cols = VGroup()
        for num, cab, cuerpo, color in datos:
            n = T(num, size=54, color=color, weight=BOLD)
            h = T(cab, size=28, weight="SEMIBOLD", line_spacing=0.9)
            cpo = T(cuerpo, size=21, color=MUTED, line_spacing=0.9)
            g = VGroup(n, h, cpo).arrange(DOWN, buff=0.3, aligned_edge=LEFT)
            ajustar(g, 3.4)
            fondo = RoundedRectangle(width=4.0, height=4.3, corner_radius=0.18, stroke_color=color,
                                     stroke_width=2, fill_color=color, fill_opacity=0.06)
            g.move_to(fondo).align_to(fondo, UP).shift(DOWN * 0.35)
            g.align_to(fondo, LEFT).shift(RIGHT * 0.35)
            cols.add(VGroup(fondo, g))
        cols.arrange(RIGHT, buff=0.35).shift(DOWN * 0.25)
        self.play(LaggedStart(*[FadeIn(cc, shift=UP * 0.2) for cc in cols], lag_ratio=0.3), run_time=1.6)
        conc = MK(f"Por eso una copia {b('nunca se pierde, no se duplica y no queda apartada para siempre')}.",
                  size=22, color=FG)
        conc.to_edge(DOWN, buff=0.45)
        self.play(FadeIn(conc, shift=UP * 0.1), run_time=0.6)

    # ------------------------------------------------------------------
    def condicion_previa(self):
        self.diapo(
            "Condición previa de la cátedra: sin esto no se evalúa. Mostrarlo rápido; "
            "la evidencia en vivo va en el bloque de CI/CD."
        )
        self.despejar()
        self.titular("Condición previa: lo que ya corre",
                     "RNF-01 a RNF-06 y GitOps pull · sin esto la entrega no se evalúa")
        filas = [
            ["", "Requisito", "Cómo se cumple"],
            ["RNF-01", "Compila y prueba en cada cambio", "build, lint, unitarios y funcionales en Docker, cobertura ≥ 80 %"],
            ["RNF-02", "Despliegue automático a staging", "el pipeline escribe el digest en Git y ArgoCD sincroniza"],
            ["RNF-03", "Integración en staging como gate", "IT-01 a IT-36 + invariante de oro; si fallan, prod no cambia"],
            ["RNF-04/05", "Producción en AKS, solo por pipeline", "aprobación de otra persona; prod lee una rama que escribe el bot"],
            ["RNF-06", "Login real con Google", "OAuth 2.0 / OIDC, sin userId por header; cliente propio para prod"],
            ["GitOps", "Pull, nunca push al cluster", "el CI no tiene credenciales del cluster: ni kubectl ni helm"],
        ]
        tb = tabla(filas, [1.6, 4.4, 7.0], size=19, colores=[HL, FG, MUTED],
                   fuentes=["mono", None, None])
        tb.next_to(self._titulo, DOWN, buff=0.45).set_x(0)
        self.play(FadeIn(tb[0]), run_time=0.3)
        ticks = VGroup()
        for fila in tb[1:]:
            tk = tilde(s=0.3).next_to(fila, LEFT, buff=0.15)
            ticks.add(tk)
        self.play(LaggedStart(*[AnimationGroup(FadeIn(f, shift=UP * 0.05), Create(tk))
                                for f, tk in zip(tb[1:], ticks)], lag_ratio=0.18), run_time=2.0)
        cifras = VGroup(
            chip("6 servicios reales", C_COL, size=18, font=SANS),
            chip("3 ambientes: dev · staging · prod", C_INT, size=18, font=SANS),
            chip("1 cluster AKS", C_PAN, size=18, font=SANS),
            chip("36 IT + invariante por pipeline", C_RET, size=18, font=SANS),
        ).arrange(RIGHT, buff=0.25)
        ajustar(cifras, 13.2)
        cifras.to_edge(DOWN, buff=0.45)
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.1) for c in cifras], lag_ratio=0.15), run_time=0.9)

    # ------------------------------------------------------------------
    def agenda(self):
        self.diapo(
            "Agenda de 28 minutos con el peso de cada criterio. El 60 % está en fronteras, "
            "coordinación e idempotencia: ahí va la mayor parte del tiempo y de la demo."
        )
        self.despejar()
        self.titular("Agenda", "28 minutos · el tiempo sigue al peso de cada criterio")
        bloques = [
            ("Arquitectura y fronteras", 4, "20 %", C_COL, "arquitectura", True),
            ("Modelo de dominio", 3, "15 %", C_COL, "dominio", False),
            ("Coordinación distribuida", 8, "20 %", C_INT, "coordinacion", True),
            ("Idempotencia y consistencia", 5, "20 %", C_RET, "idempotencia", True),
            ("Observabilidad y demo", 3, "15 %", C_PAN, "observabilidad", False),
            ("CI/CD y GitOps", 3, "gate", C_SUP, "cicd", False),
            ("Decisiones y cierre", 2, "10 %", HL, "cierre", False),
        ]
        unidad = 0.72
        filas = VGroup()
        for nombre, mins, peso, color, clave, clave60 in bloques:
            n = T(nombre, size=22, color=FG if clave60 else MUTED, weight="SEMIBOLD" if clave60 else "NORMAL")
            p = T(peso, size=20, color=color)
            o = T(ORADORES.get(clave, ""), size=18, color=MUTED)
            barra = Rectangle(width=unidad * mins, height=0.42, stroke_width=0, fill_color=color,
                              fill_opacity=0.8 if clave60 else 0.45)
            m = T(f"{mins} min", size=17, color=BG, weight=BOLD).move_to(barra)
            n.move_to(np.array([-6.4, 0, 0]), aligned_edge=LEFT)
            p.move_to(np.array([-1.2, 0, 0]))
            o.move_to(np.array([0.2, 0, 0]))
            barra.move_to(np.array([1.05, 0, 0]), aligned_edge=LEFT)
            m.move_to(barra)
            filas.add(VGroup(n, p, o, barra, m))
        filas.arrange(DOWN, buff=0.22, aligned_edge=LEFT).next_to(self._titulo, DOWN, buff=0.55).set_x(0)
        self.play(LaggedStart(*[AnimationGroup(FadeIn(f[:3]), GrowFromEdge(f[3], LEFT), FadeIn(f[4]))
                                for f in filas], lag_ratio=0.15), run_time=2.0)
        marcos = VGroup(*[SurroundingRectangle(filas[i], color=HL, buff=0.07, stroke_width=2)
                          for i in (0, 2, 3)])
        nota = MK(f"{b('60 % de la nota')}: fronteras, coordinación e idempotencia", size=22, color=HL)
        nota.next_to(filas, DOWN, buff=0.35)
        self.play(Create(marcos), FadeIn(nota, shift=UP * 0.1), run_time=0.9)
        regla = MK("Primero el fallo, después el camino feliz: el camino feliz muestra que se programó; "
                   "el fallo, que se diseñó.", size=19, color=MUTED)
        ajustar(regla, 13)
        regla.to_edge(DOWN, buff=0.35)
        self.play(FadeIn(regla), run_time=0.5)
