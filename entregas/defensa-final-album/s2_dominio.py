import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from manim import *  # noqa: E402,F403

from estilo import *  # noqa: E402,F403


class Dominio(Base):
    seccion = "Modelo de dominio"
    color_seccion = C_COL

    def construct(self):
        self.encabezado(animar=False)
        self.figurita_y_copia()
        self.ofertas_no_apartan()
        self.ultima_copia()
        self.agregados()
        self.tamanos_y_glosario()
        self.cue_demo()

    # ------------------------------------------------------------------
    def figurita_y_copia(self):
        self.diapo(
            "Figurita es el tipo del catálogo, identificado por número. Copia es la unidad que posee un "
            "coleccionista, con su propio copiaId. Una tenencia agrupa las copias de una figurita de un "
            "coleccionista."
        )
        self.titular("Figurita y copia")
        fig = VGroup(
            DashedVMobject(RoundedRectangle(width=1.7, height=1.7, corner_radius=0.1, stroke_color=MUTED,
                                            stroke_width=2.5), num_dashes=32),
            ajustar(M("ARG-10", size=24, color=FG), 1.3),
        )
        fig[1].move_to(fig[0])
        fig.move_to(np.array([-5.6, 0.4, 0]))
        fig_t = T("Figurita\ntipo del catálogo", size=18, color=MUTED, line_spacing=0.9).next_to(fig, DOWN, buff=0.2)

        # Tenencia
        ten = RoundedRectangle(width=5.4, height=3.8, corner_radius=0.16, stroke_color=C_COL, stroke_width=2,
                               fill_color=C_COL, fill_opacity=0.04)
        ten.move_to(np.array([-0.9, -0.3, 0]))
        ten_t = T("Tenencia de A · ARG-10", size=17, color=C_COL, weight=BOLD)
        ten_t.next_to(ten.get_corner(UL), DOWN + RIGHT, buff=0.15)
        divisor = DashedLine(ten.get_left() + RIGHT * 0.15 + DOWN * 0.35, ten.get_right() + LEFT * 0.15 + DOWN * 0.35,
                             stroke_color=DIM, dash_length=0.08)
        z_disp = T("disponibles", size=14, color=MUTED).next_to(divisor, UP, buff=0.06).align_to(divisor, LEFT)
        z_apar = T("apartadas", size=14, color=WARN).next_to(divisor, DOWN, buff=0.06).align_to(divisor, LEFT)
        ids = ["7f3a", "91c2", "b0e5"]
        copias = VGroup(*[copia("ARG-10", ident=f"copia {i}") for i in ids]).arrange(RIGHT, buff=0.35)
        # corridas a la derecha: las flechas de las ofertas bajan lejos del título de la tenencia
        copias.move_to(ten.get_center() + UP * 0.62 + RIGHT * 0.45)
        self.ten = VGroup(ten, ten_t, divisor, z_disp, z_apar)
        self.copias = copias

        self.play(FadeIn(fig), FadeIn(fig_t), run_time=0.6)
        self.play(Create(ten), FadeIn(ten_t), run_time=0.6)
        self.play(LaggedStart(*[TransformFromCopy(fig, c) for c in copias], lag_ratio=0.2), run_time=1.2)
        self.play(FadeIn(divisor), FadeIn(z_disp), FadeIn(z_apar), run_time=0.4)
        cop_t = T("Copia: unidad poseída,\ncon su copiaId", size=18, color=MUTED, line_spacing=0.9)
        cop_t.next_to(ten, DOWN, buff=0.18)
        self.play(FadeIn(cop_t), run_time=0.4)

        # Contadores
        self.diapo(
            "Las cantidades se derivan de las copias y sus reservas; nunca se guardan sueltas ni pueden ser "
            "negativas. Leer las tres fórmulas: son las de la consigna."
        )
        nombres = ["poseídas", "disponibles", "apartadas", "repetidas", "ofrecibles"]
        formulas = ["= disponibles + apartadas", "", "", "= max(poseídas − 1, 0)", "= max(disponibles − 1, 0)"]
        valores = [3, 3, 0, 2, 2]
        colores = [FG, OK, WARN, MUTED, C_INT]
        filas = VGroup()
        self.cont = {}
        for nom, fo, v, c in zip(nombres, formulas, valores, colores):
            ln = M(nom, size=20, color=c)
            val = numero(v, size=32, color=c)
            fm = M(fo, size=15, color=MUTED)
            ln.move_to(np.array([0, 0, 0]), aligned_edge=LEFT)
            val.move_to(np.array([2.0, 0, 0]))
            fm.move_to(np.array([2.45, 0, 0]), aligned_edge=LEFT)
            filas.add(VGroup(ln, val, fm))
            self.cont[nom] = val
        filas.arrange(DOWN, buff=0.28, aligned_edge=LEFT)
        # el panel toma el ancho de su contenido, con aire a los dos lados
        caja_c = panel(filas.width + 0.6, filas.height + 0.85, color=GRID, titulo="Para A y ARG-10", size=15)
        filas.move_to(caja_c).shift(DOWN * 0.17)
        g = VGroup(caja_c, filas)
        g.move_to(np.array([3.85, -0.1, 0]))
        self.panel_c = g
        self.play(FadeOut(fig), FadeOut(fig_t),
                  VGroup(self.ten, self.copias, cop_t).animate.shift(LEFT * 1.9), run_time=0.6)
        self.cop_t = cop_t
        self.play(FadeIn(caja_c), LaggedStart(*[FadeIn(f, shift=LEFT * 0.1) for f in filas], lag_ratio=0.15),
                  run_time=1.2)

    # ------------------------------------------------------------------
    def ofertas_no_apartan(self):
        self.diapo(
            "A publica dos ofertas respaldadas por la misma copia. Publicar valida que la copia exista, sea "
            "suya y sea ofrecible, pero no la aparta: las cantidades no cambian. Una oferta es intención, "
            "no reserva."
        )
        objetivo = self.copias[1]
        self.play(FadeOut(self.cop_t), run_time=0.3)
        o1 = caja("Oferta O1", C_INT, w=1.75, h=0.55, size=16, font=SANS)
        o2 = caja("Oferta O2", C_INT, w=1.75, h=0.55, size=16, font=SANS)
        # O1 justo encima de la copia y O2 a su derecha: las flechas no cruzan el título de la tenencia
        o1.next_to(self.ten, UP, buff=0.22).set_x(objetivo.get_x())
        o2.next_to(o1, RIGHT, buff=0.45)
        l1 = flecha(o1.get_bottom(), objetivo.get_top(), color=C_INT, punteada=True, buff=0.06, grosor=2)
        l2 = flecha(o2.get_bottom(), objetivo.get_top(), color=C_INT, punteada=True, buff=0.06, grosor=2)
        self.play(FadeIn(o1, shift=DOWN * 0.1), Create(l1), run_time=0.6)
        self.play(FadeIn(o2, shift=DOWN * 0.1), Create(l2), run_time=0.6)
        sc = chip("sin cambios", OK, size=16, font=SANS).next_to(self.panel_c[0], UP, buff=0.12)
        self.play(FadeIn(sc), Indicate(self.panel_c[1], color=OK, scale_factor=1.03), run_time=0.8)
        cap = MK(f"Publicar {b('no aparta')}: una copia ofrecible puede respaldar varias ofertas.",
                 size=20, color=FG)
        cap.to_edge(DOWN, buff=0.8)
        self.play(FadeIn(cap), run_time=0.4)
        self.ofertas = VGroup(o1, o2, l1, l2)

        self.diapo(
            "B acepta O1: nace la operación P1, y recién ahí la copia pasa de disponible a apartada, "
            "solo para P1. O2 sigue activa: si P1 fracasa, la copia vuelve a disponible. Un apartado "
            "temporal nunca cierra otra oferta."
        )
        p1 = chip("operación P1", C_INT, size=15, font=SANS).next_to(o1, LEFT, buff=0.25)
        self.play(FadeOut(sc), FadeOut(cap), FadeIn(p1, shift=RIGHT * 0.1), run_time=0.5)
        lock = candado(WARN, s=0.26, etiqueta="P1", size=14)
        destino = objetivo.copy().move_to(np.array([objetivo.get_x(), self.ten[2].get_y() - 0.8, 0]))
        lock.next_to(destino, RIGHT, buff=0.12).align_to(destino, UP)
        self.play(objetivo.animate.move_to(destino), FadeOut(l1), FadeOut(l2), run_time=0.8)
        self.play(FadeIn(lock, scale=1.4), run_time=0.4)
        self.play(ChangeDecimalToValue(self.cont["disponibles"], 2),
                  ChangeDecimalToValue(self.cont["apartadas"], 1),
                  ChangeDecimalToValue(self.cont["ofrecibles"], 1), run_time=0.8)
        nota = VGroup(tilde(s=0.25), T("poseídas y repetidas no cambian:\nla copia sigue siendo de A",
                                       size=18, color=MUTED, line_spacing=0.9)).arrange(RIGHT, buff=0.15)
        ajustar(nota, self.panel_c[0].width)
        nota.next_to(self.panel_c[0], DOWN, buff=0.18).align_to(self.panel_c[0], LEFT)
        cap2 = MK(f"Recién {b('una aceptación')} aparta la copia, y solo para {b('esa operación')}.",
                  size=20, color=FG)
        cap2.to_edge(DOWN, buff=0.8)
        self.play(FadeIn(nota), FadeIn(cap2), run_time=0.5)
        self.extra = VGroup(p1, lock, nota, cap2)

    # ------------------------------------------------------------------
    def ultima_copia(self):
        self.diapo(
            "Regla de la última copia: ofrecibles es disponibles menos uno. Con una sola copia disponible no se "
            "puede ofrecer ni apartar: publicar se rechaza con su motivo (escenario 14) y aceptar con esa copia, "
            "también."
        )
        self.despejar()
        self.titular("Última copia")
        ten = panel(4.6, 2.3, color=C_COL, titulo="Tenencia de A · BRA-7", color_titulo=C_COL, size=15)
        ten.move_to(np.array([-3.9, 0.55, 0]))
        c = copia("BRA-7", ident="copia 44d1").move_to(ten).shift(DOWN * 0.15)
        c.align_to(ten, LEFT).shift(RIGHT * 0.4)
        cont = VGroup(
            VGroup(M("disponibles", size=20, color=OK), numero(1, size=30, color=OK)).arrange(RIGHT, buff=0.3),
            VGroup(M("ofrecibles ", size=20, color=C_INT), numero(0, size=30, color=C_INT)).arrange(RIGHT, buff=0.3),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2).next_to(c, RIGHT, buff=0.45)
        self.play(FadeIn(ten), FadeIn(c), FadeIn(cont), run_time=0.7)
        pub = caja("PUT /v1/publicaciones/{id}", C_INT, w=4.4, h=0.6, size=17)
        pub.move_to(np.array([3.2, 0.9, 0]))
        f = flecha(pub.get_left(), ten[0].get_right(), color=C_INT, buff=0.15)
        self.play(FadeIn(pub), GrowArrow(f), run_time=0.6)
        x = cruz(s=0.4).move_to(f)
        rech = MK(f"{col('422', BAD)} rechazada con su motivo\nnada se publica · el reintento repite el rechazo",
                  size=18, color=MUTED).next_to(pub, DOWN, buff=0.3)
        self.play(Create(x), FadeIn(rech), run_time=0.6)
        otras = viñetas([
            "Tampoco se puede apartar ni transferir la última copia.",
            "Al aceptar se revalida: la copia pudo dejar de ser ofrecible desde que se publicó.",
            "Poseer una copia cuenta para el álbum aunque otra esté apartada.",
        ], size=20, buff=0.2)
        otras.to_edge(DOWN, buff=0.9).set_x(0)
        self.play(LaggedStart(*[FadeIn(o) for o in otras], lag_ratio=0.2), run_time=1.0)

    # ------------------------------------------------------------------
    def agregados(self):
        self.diapo(
            "Qué agregado sostiene cada regla. La pregunta clave es la última: que una copia nunca se acredite a "
            "dos usuarios no la garantiza ningún agregado solo; la sostiene la combinación de la saga, la reserva "
            "exclusiva, la transferencia atómica y la idempotencia."
        )
        self.despejar()
        self.titular("Reglas y agregados")
        filas = [
            ["Regla", "La sostiene", "Mecanismo"],
            ["Cantidades válidas,\nnunca negativas", "Tenencia de figurita", "se derivan de copias y reservas;\nCAS por versión y CHECK"],
            ["La última copia no se\nofrece ni se aparta", "Tenencia de figurita", "ofrecibles = max(disponibles − 1, 0)"],
            ["Varias ofertas por copia,\nuna sola reserva", "Oferta + Tenencia", "la oferta no reserva;\nreserva única por copia"],
            ["Un único resultado por oferta", "Oferta", "elige un ganador con versión optimista"],
            ["No reabrir un sobre ni\nduplicar su contenido", "Sobre + Solicitud\nde apertura", "resultado conservado por solicitudId"],
            [b("Una copia nunca se acredita\na dos usuarios"), col(b("ningún agregado solo"), HL),
             "saga, reserva única, transferencia\natómica e idempotencia"],
        ]
        tb = tabla(filas, [4.4, 3.2, 5.4], size=20, pad=0.12, colores=[FG, C_COL, MUTED])
        tb.next_to(self._titulo, DOWN, buff=0.45).set_x(0)
        self.play(FadeIn(tb[0]), run_time=0.3)
        self.play(LaggedStart(*[FadeIn(f, shift=UP * 0.06) for f in tb[1:-1]], lag_ratio=0.12), run_time=1.4)
        self.diapo("Ahora la regla que cruza agregados: es el puente hacia el bloque de coordinación.")
        marco = SurroundingRectangle(tb[-1], color=HL, buff=0.08, stroke_width=2.5)
        self.play(FadeIn(tb[-1], shift=UP * 0.06), Create(marco), run_time=0.8)

    # ------------------------------------------------------------------
    def tamanos_y_glosario(self):
        self.diapo(
            "Por qué los agregados tienen ese tamaño, y el glosario único: el mismo término en el código, "
            "en los endpoints, en los eventos y en esta presentación."
        )
        self.despejar()
        self.titular("Tamaño de los agregados")
        tam = viñetas([
            f"{b('Tenencia = coleccionista × figurita')}: la contención queda en una fila chica;\ndos figuritas distintas nunca compiten.",
            f"{b('Oferta separada de Operación')}: la oferta vive días; cada intento vive segundos,\ncon su estado, su plazo y sus reservas.",
            f"{b('Álbum separado de Tenencia')}: registra cada figurita obtenida una vez (porcentaje),\nsin depender de las reservas.",
            f"{b('Sobre + Solicitud de apertura')}: el sobre fija dueño y contenido sellado;\nla solicitud conserva el intento y su resultado.",
        ], size=22, buff=0.32)
        tam.next_to(self._titulo, DOWN, buff=0.5).to_edge(LEFT, buff=0.8)
        self.play(LaggedStart(*[FadeIn(t, shift=UP * 0.08) for t in tam], lag_ratio=0.2), run_time=1.4)
        glos = VGroup(*[chip(t_, c_, size=19, font=SANS, fill=0.1) for t_, c_ in [
            ("Copia", C_COL), ("Tenencia", C_COL), ("Sobre", C_COL), ("Oferta", C_INT), ("Operación", C_INT),
            ("Reserva", WARN)]]).arrange(RIGHT, buff=0.22)
        gt = T("Mismos nombres en código, API y eventos", size=20, color=MUTED)
        gg = VGroup(gt, glos).arrange(DOWN, buff=0.25, aligned_edge=LEFT)
        gg.to_edge(DOWN, buff=0.75).to_edge(LEFT, buff=0.8)
        self.play(FadeIn(gt), LaggedStart(*[FadeIn(g_) for g_ in glos], lag_ratio=0.12), run_time=1.0)

    # ------------------------------------------------------------------
    def cue_demo(self):
        self.demo(
            ["dos ofertas, una copia", "oferta inválida"],
            notas="Demo, bloque Dominio (guion.md), paso 3, escenario 14. Mostrar GET /v1/coleccion antes y después "
                  "de publicar dos ofertas con la misma copia: disponibles, apartadas y ofrecibles no cambian. "
                  "Publicar con la última copia o con una copia ajena se rechaza con su motivo (422).",
        )
