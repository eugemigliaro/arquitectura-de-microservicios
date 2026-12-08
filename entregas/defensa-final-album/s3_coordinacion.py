import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from manim import *  # noqa: E402,F403

from estilo import *  # noqa: E402,F403

C_ENC = C_INT
C_CONF = OK
C_LIB = WARN


def tarjeta(titulo: str, lineas: list[str], color=C_INT, w: float = 2.95, h: float = 1.3):
    r = RoundedRectangle(width=w, height=h, corner_radius=0.1, stroke_color=color, stroke_width=2,
                         fill_color=color, fill_opacity=0.08)
    t = T(titulo, size=15, weight=BOLD)
    ls = [M(x, size=15, color=MUTED) for x in lineas]
    g = VGroup(t, *ls).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
    g.move_to(r).align_to(r, LEFT).shift(RIGHT * 0.15)
    return VGroup(r, g), ls


def linea_nueva(vieja, texto: str, color=FG):
    n = M(texto, size=15, color=color)
    n.move_to(vieja, aligned_edge=LEFT)
    return Transform(vieja, n)


def etiqueta_bg(texto: str, color=FG, size: float = 14):
    lab = M(texto, size=size, color=color)
    bg = BackgroundRectangle(lab, color=BG, fill_opacity=0.92, buff=0.06)
    return VGroup(bg, lab)


class Tablero:
    """Dos servicios, una oferta, una operación y las colecciones de A y B."""

    def __init__(self, sc: Base, op: str = "P1", con_detalle: bool = True):
        self.sc = sc
        self.op_id = op
        self.p_int = panel(6.5, 2.0, color=C_INT, titulo="intercambios", color_titulo=C_INT, size=15)
        self.p_int.move_to(np.array([-3.35, 1.42, 0]))
        self.p_col = panel(6.5, 3.0, color=C_COL, titulo="coleccion-y-sobres", color_titulo=C_COL, size=15)
        self.p_col.move_to(np.array([-3.35, -1.72, 0]))
        self.oferta, self.of_lin = tarjeta("Oferta O · publica A", ["ACTIVA · v7", "en curso: —"])
        self.oferta.move_to(np.array([-4.95, 1.25, 0]))
        self.op, self.op_lin = tarjeta(f"Operación {op} · acepta B", ["—", "plazo 60 s"])
        self.op.move_to(np.array([-1.75, 1.25, 0]))
        self.c_a = panel(2.95, 2.25, color=GRID, titulo="colección de A", size=13)
        self.c_a.move_to(np.array([-4.95, -1.92, 0]))
        self.c_b = panel(2.95, 2.25, color=GRID, titulo="colección de B", size=13)
        self.c_b.move_to(np.array([-1.75, -1.92, 0]))
        self.a1 = copia("ARG-10", ident="7f3a")
        self.a2 = copia("ARG-10", ident="91c2")
        VGroup(self.a1, self.a2).arrange(RIGHT, buff=0.3).move_to(self.c_a).shift(DOWN * 0.15)
        self.b1 = copia("BRA-7", ident="c810")
        self.b2 = copia("BRA-7", ident="e2d4")
        VGroup(self.b1, self.b2).arrange(RIGHT, buff=0.3).move_to(self.c_b).shift(DOWN * 0.15)
        self.locks: dict[int, VGroup] = {}
        self.detalle = None
        self.det_panel = None
        self.con_detalle = con_detalle
        if con_detalle:
            self.det_panel = panel(6.3, 2.45, color=GRID, titulo="en la base · simplificado", size=13)
            self.det_panel.move_to(np.array([3.75, -1.95, 0]))

    def mobjects(self):
        g = VGroup(self.p_int, self.p_col, self.oferta, self.op, self.c_a, self.c_b,
                   self.a1, self.a2, self.b1, self.b2)
        if self.det_panel is not None:
            g.add(self.det_panel)
        return g

    def entrar(self, run_time: float = 1.0):
        self.sc.play(FadeIn(self.mobjects(), lag_ratio=0.05), run_time=run_time)

    # -- acciones -------------------------------------------------------
    def estado(self, nombre: str, color):
        return linea_nueva(self.op_lin[0], nombre, color)

    def comando(self, texto: str, destino, color=C_INT, desde=None, lado=RIGHT):
        desde = desde if desde is not None else self.op
        f = Arrow(desde.get_bottom(), destino.get_top(), buff=0.08, color=color, stroke_width=3,
                  tip_length=0.16, max_tip_length_to_length_ratio=0.2)
        lab = etiqueta_bg(texto, color=color)
        lab.move_to(f.point_from_proportion(0.45)).shift(lado * (lab.width / 2 + 0.1))
        return VGroup(f, lab)

    def candado(self, c, op: str, color=WARN):
        lk = candado(color, s=0.24, etiqueta=op, size=13)
        lk.move_to(c.get_corner(UR) + np.array([0.12, 0.06, 0]))
        self.locks[id(c)] = lk
        return lk

    def quitar_candado(self, c):
        lk = self.locks.pop(id(c), None)
        return FadeOut(lk, scale=0.6) if lk is not None else Wait(0.01)

    def mostrar_detalle(self, lineas: list[str], color=FG):
        if self.det_panel is None:
            return []
        if not lineas:
            anims = [FadeOut(self.detalle)] if self.detalle is not None else [Wait(0.01)]
            self.detalle = None
            return anims
        txt = VGroup(*[M(x, size=14, color=color if not x.startswith("--") else MUTED) for x in lineas])
        txt.arrange(DOWN, aligned_edge=LEFT, buff=0.09)
        ajustar(txt, 5.9, 1.85)
        txt.move_to(self.det_panel).align_to(self.det_panel, LEFT).shift(RIGHT * 0.2 + DOWN * 0.12)
        anims = []
        if self.detalle is not None:
            anims.append(FadeOut(self.detalle))
        anims.append(FadeIn(txt))
        self.detalle = txt
        return anims


def lista_pasos(pasos: list[str], size: float = 17) -> VGroup:
    items = VGroup()
    for i, p in enumerate(pasos, 1):
        n = T(str(i), size=size, color=DIM, weight=BOLD)
        t = MK(p, size=size, color=DIM)
        items.add(VGroup(n, t).arrange(RIGHT, buff=0.18, aligned_edge=UP))
    items.arrange(DOWN, aligned_edge=LEFT, buff=0.15)
    return items


class Saga(Base):
    seccion = "Coordinación distribuida"
    peso = "20 %"
    bloque = "coordinacion"
    color_seccion = C_INT

    def construct(self):
        self.encabezado(animar=False)
        self.por_que_orquestada()
        self.maquina_de_estados()
        self.camino_feliz()

    # ------------------------------------------------------------------
    def por_que_orquestada(self):
        self.diapo(
            "El corazón técnico. Elegimos una saga orquestada por intercambios: la decisión del intercambio "
            "necesita un único dueño. La Oferta define qué operación gana; la Operación guarda el punto de no "
            "retorno. Así quien recupera una operación interrumpida sabe si liberar o transferir."
        )
        self.titular("Saga orquestada por intercambios", "La decisión del intercambio tiene un único dueño")
        elegida = viñetas([
            f"{b('Máquina de estados persistida')}\nen la Operación de intercambio.",
            f"La {b('Oferta')} decide qué operación gana\n(escritura condicional).",
            f"{b('Comandos gRPC síncronos e idempotentes')}\na colección: apartar, revalidar, transferir, liberar.",
            f"{b('Recuperador')} periódico: retoma o compensa\nlo interrumpido.",
        ], size=19, punto=OK, buff=0.28, ancho=6.4)
        t1 = T("Elegimos", size=22, color=OK, weight=BOLD)
        g1 = VGroup(t1, elegida).arrange(DOWN, buff=0.3, aligned_edge=LEFT)
        g1.move_to(np.array([-3.3, -0.2, 0]))
        descartadas = viñetas([
            f"{b('Coreografía')}: cada servicio reacciona a eventos ajenos;\nla compensación queda repartida, sin responsable.",
            f"{b('Motor durable (Temporal)')}: timers y reintentos hechos,\npero otro servidor con su base y el estado partido\nentre el motor y el agregado.",
            f"{b('Intercambio por mensajes')}: aceptar respondería siempre\n«en curso», con timers durables en cada paso.",
        ], size=19, punto=BAD, buff=0.28, ancho=6.4)
        t2 = T("Descartamos", size=22, color=BAD, weight=BOLD)
        g2 = VGroup(t2, descartadas).arrange(DOWN, buff=0.3, aligned_edge=LEFT)
        g2.move_to(np.array([3.6, -0.2, 0])).align_to(g1, UP)
        self.play(FadeIn(t1), LaggedStart(*[FadeIn(x, shift=UP * 0.08) for x in elegida], lag_ratio=0.2),
                  run_time=1.4)
        self.play(FadeIn(t2), LaggedStart(*[FadeIn(x, shift=UP * 0.08) for x in descartadas], lag_ratio=0.2),
                  run_time=1.2)
        self.pie("ADR-0005 (coordinación) · ADR-0002 (estilo de comunicación)")

    # ------------------------------------------------------------------
    def maquina_de_estados(self):
        self.diapo(
            "La máquina de estados completa. EN_CURSO tiene tres pasos internos que no son estados de dominio: "
            "el progreso son las reservas obtenidas. CONFIRMANDO y LIBERANDO son decisiones ya tomadas que solo "
            "avanzan: nunca vuelven a EN_CURSO ni pasan una a la otra."
        )
        self.despejar()
        self.titular("Máquina de estados de la operación", "Quién dispara cada transición, plazos y punto de no retorno")
        en = RoundedRectangle(width=3.9, height=2.5, corner_radius=0.2, stroke_color=C_ENC, stroke_width=2.5,
                              fill_color=C_ENC, fill_opacity=0.08)
        en.move_to(np.array([-4.6, -0.05, 0]))
        en_t = M("EN_CURSO", size=22, color=C_ENC).next_to(en.get_top(), DOWN, buff=0.15)
        sub = VGroup(
            T("1  apartar lote ofrecido", size=17, color=FG),
            T("2  apartar lote aportado", size=17, color=FG),
            T("3  revalidar oferta y reservas", size=17, color=FG),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.22).next_to(en_t, DOWN, buff=0.3)
        conf = estado("CONFIRMANDO", C_CONF, w=2.7)
        comp = estado("COMPLETADA", C_CONF, w=2.5)
        lib = estado("LIBERANDO", C_LIB, w=2.7)
        noc = estado("NO_CONCRETADA", C_LIB, w=2.5)
        conf.move_to(np.array([1.55, 1.1, 0]))
        comp.move_to(np.array([5.3, 1.1, 0]))
        lib.move_to(np.array([1.55, -1.1, 0]))
        noc.move_to(np.array([5.3, -1.1, 0]))
        inicio = Dot(en.get_top() + UP * 0.6, color=FG, radius=0.08)
        f0 = Arrow(inicio.get_center(), en.get_top(), buff=0.05, color=FG, stroke_width=3, tip_length=0.15)
        f_conf = Arrow(np.array([en.get_right()[0], 1.1, 0]), conf.get_left(), buff=0.05, color=C_CONF,
                       stroke_width=3, tip_length=0.18)
        f_lib = Arrow(np.array([en.get_right()[0], -1.1, 0]), lib.get_left(), buff=0.05, color=C_LIB,
                      stroke_width=3, tip_length=0.18)
        f_comp = Arrow(conf.get_right(), comp.get_left(), buff=0.05, color=C_CONF, stroke_width=3, tip_length=0.18)
        f_noc = Arrow(lib.get_right(), noc.get_left(), buff=0.05, color=C_LIB, stroke_width=3, tip_length=0.18)
        l_conf = T("revalidación OK +\nla Oferta se cierra\ncon esta operación", size=13, color=MUTED, line_spacing=0.8)
        l_conf.next_to(f_conf, UP, buff=0.08).shift(LEFT * 0.15)
        l_lib = T("apartado rechazado\nrevalidación fallida\noferta cerrada o vencida\nplazo de 60 s vencido", size=13,
                  color=MUTED, line_spacing=0.8)
        l_lib.next_to(f_lib, DOWN, buff=0.1).shift(LEFT * 0.15)
        l_comp = T("transferencia\naplicada", size=13, color=MUTED, line_spacing=0.8).next_to(f_comp, UP, buff=0.08)
        l_noc = T("reservas\nliberadas", size=13, color=MUTED, line_spacing=0.8).next_to(f_noc, DOWN, buff=0.08)
        l0 = T("aceptación", size=13, color=MUTED).next_to(f0, RIGHT, buff=0.1)
        self.play(FadeIn(inicio), GrowArrow(f0), FadeIn(l0), Create(en), FadeIn(en_t), run_time=0.8)
        self.play(LaggedStart(*[FadeIn(s, shift=RIGHT * 0.1) for s in sub], lag_ratio=0.2), run_time=0.8)

        self.diapo(
            "Camino feliz: revalidación correcta y decisión atómica en la Oferta, que la cierra con esta operación. "
            "Ese es el punto de no retorno. Después, la transferencia se reintenta hasta aplicarse."
        )
        self.play(GrowArrow(f_conf), FadeIn(conf), FadeIn(l_conf), run_time=0.7)
        nr = DashedLine(np.array([-0.05, 2.2, 0]), np.array([-0.05, 0.35, 0]), stroke_color=HL, dash_length=0.1,
                        stroke_width=3)
        nr_t = T("punto de\nno retorno", size=15, color=HL, line_spacing=0.8).next_to(nr, DOWN, buff=0.08)
        self.play(Create(nr), FadeIn(nr_t), run_time=0.6)
        self.play(GrowArrow(f_comp), FadeIn(comp), FadeIn(l_comp), run_time=0.6)

        self.diapo(
            "Camino de falla: cualquier condición que falle antes de decidir lleva a LIBERANDO, que libera lo "
            "apartado y termina NO_CONCRETADA. La compensación solo existe antes del punto de no retorno."
        )
        self.play(GrowArrow(f_lib), FadeIn(lib), FadeIn(l_lib), run_time=0.7)
        self.play(GrowArrow(f_noc), FadeIn(noc), FadeIn(l_noc), run_time=0.6)

        self.diapo(
            "Plazos y quién dispara cada transición: el orquestador en el camino normal, el recuperador cuando "
            "algo quedó trabado. El plazo de 60 s rige solo antes de decidir."
        )
        chips = VGroup(
            chip("plazo 60 s · solo en EN_CURSO", C_ENC, size=15, font=SANS),
            chip("gRPC: deadline 2 s · 3 reintentos (100/200/400 ms)", MUTED, size=15, font=SANS),
            chip("recuperador cada 15 s · una instancia por lease", HL, size=15, font=SANS),
            chip("CONFIRMANDO y LIBERANDO solo avanzan", C_CONF, size=15, font=SANS),
        ).arrange_in_grid(rows=2, cols=2, buff=(0.25, 0.15))
        ajustar(chips, 13)
        chips.to_edge(DOWN, buff=0.7)
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.08) for c in chips], lag_ratio=0.15), run_time=0.9)
        # recorrido de una ficha
        ficha = Dot(radius=0.12, color=HL).move_to(inicio)
        camino = VMobject()
        camino.set_points_as_corners([inicio.get_center(), en.get_top(), en.get_center() + RIGHT * 0.4,
                                      np.array([en.get_right()[0], 1.1, 0]), conf.get_center(), comp.get_center()])
        self.play(FadeIn(ficha), run_time=0.2)
        self.play(MoveAlongPath(ficha, camino), run_time=2.2, rate_func=smooth)
        self.play(Flash(comp, color=OK), FadeOut(ficha), run_time=0.5)
        self.pie("docs/arquitectura.md §5 (máquina de estados) · ADR-0005 · ADR-0015")
        self.maquina = VGroup()

    # ------------------------------------------------------------------
    def camino_feliz(self):
        self.diapo(
            "El escenario 3, paso a paso. A publicó la oferta O: entrega una ARG-10 y pide una BRA-7. "
            "B la acepta con la operación P1. Arriba, intercambios; abajo, colección con las dos colecciones."
        )
        self.despejar()
        self.titular("Escenario 3: intercambio 1:1 exitoso", "Cada paso es una transacción local corta")
        tb = Tablero(self, op="P1")
        self.tb = tb
        pasos = lista_pasos([
            f"aceptar: la Oferta registra {b('P1')}, P1 nace {mono('EN_CURSO')}",
            "apartar el lote ofrecido (copia de A)",
            "apartar el lote aportado (copia de B)",
            "revalidar oferta, copias y reservas",
            f"decidir: Oferta cerrada + P1 {mono('CONFIRMANDO')}",
            "transferir: una sola transacción",
            f"P1 {mono('COMPLETADA')} + eventos por outbox",
        ])
        pasos.move_to(np.array([3.75, 1.35, 0]))
        ajustar(pasos, 6.3)
        pasos.move_to(np.array([3.75, 1.35, 0])).align_to(np.array([0.65, 0, 0]), LEFT)
        tb.entrar()
        self.play(FadeIn(pasos), run_time=0.5)

        def activar(i):
            anims = [pasos[i].animate.set_color(FG)]
            anims.append(pasos[i][0].animate.set_color(HL))
            if i > 0:
                anims.append(pasos[i - 1].animate.set_color(MUTED))
            return anims

        # 1. aceptar
        self.play(*activar(0), tb.estado("EN_CURSO", C_ENC), linea_nueva(tb.of_lin[1], "en curso: P1", FG),
                  linea_nueva(tb.of_lin[0], "ACTIVA · v8", FG),
                  *tb.mostrar_detalle([
                      "UPDATE oferta SET operaciones_en_curso += P1",
                      "  WHERE estado = 'ACTIVA' AND vence_en > now()",
                      "INSERT operacion (P1, 'EN_CURSO', plazo 60 s)",
                      "-- una transacción en intercambios",
                  ]), run_time=0.9)

        # 2. apartar ofrecido
        self.diapo("Apartar el lote ofrecido: colección inserta una reserva única por copia, para P1.")
        c1 = tb.comando("Apartar(P1, ofrecido)", tb.a2)
        self.play(*activar(1), GrowArrow(c1[0]), FadeIn(c1[1]), run_time=0.7)
        self.play(FadeIn(tb.candado(tb.a2, "P1"), scale=1.4), *tb.mostrar_detalle([
            "INSERT reserva (copia 91c2, operacion P1)",
            "-- copia_id es PRIMARY KEY: una reserva por copia",
            "CAS tenencia: conserva una disponible",
            "operacion_local P1 → ACTIVA",
        ]), run_time=0.6)
        self.play(FadeOut(c1), run_time=0.3)

        # 3. apartar aportado
        self.diapo("Apartar el lote aportado por B, con el mismo mecanismo.")
        c2 = tb.comando("Apartar(P1, aportado)", tb.b2, lado=LEFT)
        self.play(*activar(2), GrowArrow(c2[0]), FadeIn(c2[1]), run_time=0.7)
        self.play(FadeIn(tb.candado(tb.b2, "P1"), scale=1.4), *tb.mostrar_detalle([
            "INSERT reserva (copia e2d4, operacion P1)",
            "-- mismo comando, mismo dueño de los datos",
            "CAS tenencia: B conserva una disponible",
            "operacion_local P1 ya existe: ON CONFLICT DO NOTHING",
        ]), run_time=0.5)
        self.play(FadeOut(c2), run_time=0.3)

        # 4. revalidar
        self.diapo(
            "Revalidar (RF-15): la oferta sigue activa, las copias siguen siendo de sus dueños y siguen apartadas "
            "para P1. Es una lectura: no cambia nada."
        )
        c3 = tb.comando("Revalidar(P1)", tb.c_a, lado=RIGHT)
        self.play(*activar(3), GrowArrow(c3[0]), FadeIn(c3[1]), run_time=0.6)
        checks = VGroup(*[VGroup(tilde(s=0.22), T(t_, size=15, color=FG)).arrange(RIGHT, buff=0.12)
                          for t_ in ["oferta activa y no vencida", "copias de sus dueños", "apartadas para P1"]])
        checks.arrange(DOWN, aligned_edge=LEFT, buff=0.1)
        self.play(*tb.mostrar_detalle([]), run_time=0.2)
        checks.move_to(tb.det_panel).align_to(tb.det_panel, LEFT).shift(RIGHT * 0.25 + DOWN * 0.1)
        tb.detalle = checks
        self.play(LaggedStart(*[FadeIn(c) for c in checks], lag_ratio=0.25), run_time=0.8)
        self.play(FadeOut(c3), run_time=0.3)

        # 5. decidir
        self.diapo(
            "Decidir: en una transacción de intercambios, la Oferta se cierra con P1 solo si sigue activa y P1 "
            "está registrada en ella, y P1 pasa a CONFIRMANDO. Es el punto de no retorno: desde acá, P1 "
            "solo puede completarse."
        )
        nr = SurroundingRectangle(VGroup(tb.oferta, tb.op), color=HL, buff=0.08, stroke_width=3)
        nr_t = T("punto de no retorno", size=15, color=HL).next_to(nr, UP, buff=0.05).align_to(nr, RIGHT)
        self.play(*activar(4), tb.estado("CONFIRMANDO", C_CONF), linea_nueva(tb.of_lin[0], "CERRADA · v9", OK),
                  linea_nueva(tb.of_lin[1], "ganó: P1", OK),
                  *tb.mostrar_detalle([
                      "UPDATE oferta SET estado = 'CERRADA', …",
                      "  WHERE estado = 'ACTIVA' AND vence_en > now()",
                      "    AND P1 = ANY (operaciones_en_curso)",
                      "UPDATE operacion SET estado = 'CONFIRMANDO'",
                      "INSERT outbox OfertaCerrada · COMMIT",
                  ]), run_time=0.9)
        self.play(Create(nr), FadeIn(nr_t), run_time=0.5)

        # 6. transferir
        self.diapo(
            "Transferir: colección mueve las copias de ambos participantes en una sola transacción, registra la "
            "transferencia de P1 una vez y elimina las reservas. No hay transferencia a medias."
        )
        c4 = tb.comando("Transferir(P1)", tb.p_col, lado=RIGHT)
        self.play(*activar(5), GrowArrow(c4[0]), FadeIn(c4[1]), FadeOut(nr), FadeOut(nr_t), run_time=0.6)
        destino_a2 = tb.b2.get_center()
        destino_b2 = tb.a2.get_center()
        la, lb = tb.locks.get(id(tb.a2)), tb.locks.get(id(tb.b2))
        self.play(tb.quitar_candado(tb.a2), tb.quitar_candado(tb.b2), run_time=0.3)
        self.play(tb.a2.animate(path_arc=-PI / 2).move_to(destino_a2),
                  tb.b2.animate(path_arc=-PI / 2).move_to(destino_b2),
                  *tb.mostrar_detalle([
                      "BEGIN",
                      "operacion_local P1 → TRANSFERIDA (una vez)",
                      "copia 91c2 → B · copia e2d4 → A",
                      "DELETE reserva WHERE operacion = P1",
                      "INSERT outbox ColeccionActualizada ×2 · COMMIT",
                  ]), run_time=1.3)
        self.play(FadeOut(c4), run_time=0.3)

        # 7. completar
        self.diapo(
            "P1 queda COMPLETADA y se publican los eventos por outbox. La misma transacción registra una tarea "
            "durable que cierra las otras ofertas de A respaldadas por la copia que ya no tiene."
        )
        ev = VGroup(chip("IntercambioCompletado", C_KAF, size=14), chip("OfertaCerrada", C_KAF, size=14),
                    chip("ColeccionActualizada ×2", C_KAF, size=14)).arrange(RIGHT, buff=0.15)
        ajustar(ev, 6.2)
        ev.move_to(np.array([3.75, -0.32, 0]))
        self.play(*activar(6), tb.estado("COMPLETADA", C_CONF), linea_nueva(tb.op_lin[1], "resultado conservado", OK),
                  *tb.mostrar_detalle([
                      "UPDATE operacion SET estado = 'COMPLETADA'",
                      "INSERT outbox IntercambioCompletado",
                      "INSERT invalidacion_pendiente (otras ofertas",
                      "  respaldadas por 91c2)",
                      "-- el relay publica después del COMMIT",
                  ]), run_time=0.9)
        self.play(LaggedStart(*[FadeIn(e, shift=UP * 0.1) for e in ev], lag_ratio=0.15),
                  pasos[6].animate.set_color(OK), run_time=0.8)
        self.pie("IT-19 · docs/arquitectura.md §5 (escenario 3) · ADR-0005 · ADR-0016")


class Fallas(Base):
    seccion = "Coordinación distribuida"
    peso = "20 %"
    bloque = "coordinacion"
    color_seccion = C_INT

    def construct(self):
        self.encabezado(animar=False)
        self.rechazo()
        self.compensacion()
        self.caida_antes()
        self.caida_despues()
        self.comandos_tardios()
        self.vencimiento_vs_aceptacion()
        self.respuesta_perdida()
        self.cue_demo()

    # ------------------------------------------------------------------
    def tablero(self, titulo: str, sub: str, op: str) -> Tablero:
        self.despejar(titulo=True)
        self.titular(titulo, sub)
        tb = Tablero(self, op=op)
        tb.entrar(run_time=0.8)
        return tb

    def leyenda(self, texto: str):
        m = MK(texto, size=19, color=FG)
        ajustar(m, 6.0)
        m.move_to(np.array([3.65, 1.4, 0]))
        return m

    # ------------------------------------------------------------------
    def rechazo(self):
        self.diapo(
            "Primer camino de falla: rechazo. La copia de A ya está apartada por otra operación, P1, de otra "
            "oferta que la comparte (escenario 4) o de la misma oferta (escenario 11). P2 intenta apartarla."
        )
        tb = self.tablero("Rechazo: no se pudo apartar", "Escenarios 4 y 11 · la reserva única decide", "P2")
        self.play(FadeIn(tb.candado(tb.a2, "P1"), scale=1.3), tb.estado("EN_CURSO", C_ENC), run_time=0.6)
        ley = self.leyenda(f"La copia 91c2 ya está apartada por {b('P1')}.\nB acepta con {b('P2')}.")
        self.play(FadeIn(ley), run_time=0.4)
        c = tb.comando("Apartar(P2, ofrecido)", tb.a2)
        self.play(GrowArrow(c[0]), FadeIn(c[1]), *tb.mostrar_detalle([
            "INSERT reserva (copia 91c2, operacion P2)",
            "-- viola la PRIMARY KEY: 91c2 ya es de P1",
            "→ rechazo de negocio: no se reintenta",
        ]), run_time=0.7)
        x = cruz(s=0.35).move_to(c[0].get_end() + UP * 0.25)
        self.play(Create(x), run_time=0.3)

        self.diapo(
            "P2 pasa a LIBERANDO con una escritura condicional y le pide a colección liberar P2. No tiene reservas, "
            "pero colección igual cierra su registro local de P2, para rechazar cualquier comando tardío. "
            "Termina NO_CONCRETADA. La oferta sigue activa y P1 sigue su curso."
        )
        self.play(FadeOut(c), FadeOut(x), tb.estado("LIBERANDO", C_LIB), run_time=0.5)
        c2 = tb.comando("Liberar(P2)", tb.p_col)
        self.play(GrowArrow(c2[0]), FadeIn(c2[1]), *tb.mostrar_detalle([
            "operacion_local P2 → LIBERADA",
            "-- sin reservas: no cambia ninguna copia",
            "UPDATE operacion SET estado = 'NO_CONCRETADA'",
            "retirar P2 de la Oferta · outbox resultado",
        ]), run_time=0.7)
        self.play(FadeOut(c2), tb.estado("NO_CONCRETADA", C_LIB), run_time=0.5)
        fin = self.leyenda(f"P2 {b('no concretada')}, sin reservas propias.\nLa oferta sigue activa; P1 sigue.\n"
                           f"Gana quien obtiene la reserva, {b('no')} quien aceptó primero.")
        self.play(Transform(ley, fin), run_time=0.5)
        self.pie("IT-22 (esc. 11) · IT-23 (esc. 4) · docs/arquitectura.md §6.2")

    # ------------------------------------------------------------------
    def compensacion(self):
        self.diapo(
            "Segundo camino: compensación. P3 aparta la copia de A, pero falla el apartado de la copia de B: por "
            "ejemplo, B ya no la tiene disponible. Lo apartado se libera."
        )
        tb = self.tablero("Compensación: una apartada, la otra no", "Se libera lo apartado · nada se transfiere", "P3")
        self.play(tb.estado("EN_CURSO", C_ENC), run_time=0.4)
        c1 = tb.comando("Apartar(P3, ofrecido)", tb.a2)
        self.play(GrowArrow(c1[0]), FadeIn(c1[1]), run_time=0.6)
        self.play(FadeIn(tb.candado(tb.a2, "P3"), scale=1.3), FadeOut(c1), run_time=0.5)
        self.play(FadeIn(tb.candado(tb.b2, "P9", color=BAD)), run_time=0.3)
        c2 = tb.comando("Apartar(P3, aportado)", tb.b2, lado=LEFT)
        self.play(GrowArrow(c2[0]), FadeIn(c2[1]), *tb.mostrar_detalle([
            "INSERT reserva (copia e2d4, operacion P3)",
            "-- e2d4 ya está apartada por otra operación",
            "→ rechazo: P3 no puede seguir",
        ]), run_time=0.7)
        x = cruz(s=0.35).move_to(c2[0].get_end() + UP * 0.25)
        self.play(Create(x), run_time=0.3)

        self.diapo(
            "Compensar es liberar: P3 pasa a LIBERANDO y colección libera la copia de A en la misma transacción "
            "que cierra su registro local. Termina NO_CONCRETADA; la oferta sigue activa."
        )
        self.play(FadeOut(c2), FadeOut(x), tb.estado("LIBERANDO", C_LIB), run_time=0.5)
        c3 = tb.comando("Liberar(P3)", tb.a2)
        self.play(GrowArrow(c3[0]), FadeIn(c3[1]), *tb.mostrar_detalle([
            "BEGIN",
            "DELETE reserva WHERE operacion = P3   -- 91c2",
            "operacion_local P3 → LIBERADA",
            "COMMIT",
        ]), run_time=0.7)
        self.play(tb.quitar_candado(tb.a2), run_time=0.4)
        self.play(FadeOut(c3), tb.estado("NO_CONCRETADA", C_LIB), run_time=0.5)
        ley = self.leyenda(f"La compensación {b('solo existe antes')} del punto\nde no retorno, y es siempre liberar.\n"
                           f"Colección nunca libera por su cuenta.")
        self.play(FadeIn(ley), run_time=0.4)
        self.pie("RF-16 · docs/arquitectura.md §5 (compensación) · ADR-0005")

    # ------------------------------------------------------------------
    def caer(self, tb: Tablero):
        x = cruz(s=1.0, ancho=7).move_to(tb.p_int)
        rot = chip("réplica de intercambios caída", BAD, size=13, font=SANS)
        rot.next_to(tb.p_int.get_corner(UR), DL, buff=0.1)
        tb.p_int.save_state()
        self.play(Create(x), FadeIn(rot), tb.p_int.animate.set_stroke(color=BAD), run_time=0.6)
        return VGroup(x, rot)

    def recuperador(self, tb: Tablero):
        rec = chip("recuperador · cada 15 s · lease", HL, size=13, font=SANS)
        rec.next_to(tb.p_int.get_corner(UR), DL, buff=0.1)
        return rec

    def caida_antes(self):
        self.diapo(
            "Escenario 5: intercambios se cae justo después de apartar la primera copia. La pregunta de la guía: "
            "qué impide que esa copia quede apartada para siempre."
        )
        tb = self.tablero("Cae el orquestador con una copia apartada", "Escenario 5 · y 6 antes de decidir", "P4")
        self.play(tb.estado("EN_CURSO", C_ENC), run_time=0.4)
        c1 = tb.comando("Apartar(P4, ofrecido)", tb.a2)
        self.play(GrowArrow(c1[0]), FadeIn(c1[1]), run_time=0.5)
        self.play(FadeIn(tb.candado(tb.a2, "P4"), scale=1.3), FadeOut(c1), run_time=0.5)
        caida = self.caer(tb)
        ley = self.leyenda(f"P4 quedó {b('EN_CURSO')} en la base de intercambios,\ncon la copia de A apartada.")
        self.play(FadeIn(ley), *tb.mostrar_detalle([
            "operacion P4: EN_CURSO · plazo_hasta = t0 + 60 s",
            "reserva (91c2, P4)",
            "-- nadie más puede apartar 91c2 mientras tanto",
        ]), run_time=0.5)

        self.diapo(
            "La operación es durable: tiene un plazo de 60 s. El recuperador, un proceso de intercambios con una "
            "sola instancia activa por lease, corre cada 15 s y encuentra P4 EN_CURSO con el plazo vencido."
        )
        reloj = VGroup(M("plazo", size=15, color=MUTED), M("60", size=22, color=C_ENC),
                       M("s", size=15, color=MUTED)).arrange(RIGHT, buff=0.12)
        reloj.move_to(tb.op_lin[1], aligned_edge=LEFT)
        self.play(tb.op_lin[1].animate.set_opacity(0), FadeIn(reloj), run_time=0.3)
        for v in (45, 30, 15):
            nuevo = M(str(v), size=22, color=C_ENC).move_to(reloj[1], aligned_edge=LEFT)
            self.play(Transform(reloj[1], nuevo), run_time=0.4, rate_func=linear)
        vencido = M("vencido", size=17, color=BAD).next_to(reloj[0], RIGHT, buff=0.12)
        self.play(Transform(reloj[1], vencido), FadeOut(reloj[2]), run_time=0.4, rate_func=linear)
        self.play(Restore(tb.p_int), FadeOut(caida), run_time=0.4)
        rec = self.recuperador(tb)
        self.play(FadeIn(rec, shift=DOWN * 0.1), *tb.mostrar_detalle([
            "UPDATE operacion SET estado = 'LIBERANDO'",
            "  WHERE id = P4 AND estado = 'EN_CURSO'",
            "    AND plazo_hasta < now()      -- CAS",
        ]), run_time=0.6)
        self.play(tb.estado("LIBERANDO", C_LIB), run_time=0.4)
        c2 = tb.comando("Liberar(P4)", tb.a2, desde=tb.op)
        self.play(GrowArrow(c2[0]), FadeIn(c2[1]), *tb.mostrar_detalle([
            "DELETE reserva WHERE operacion = P4",
            "operacion_local P4 → LIBERADA",
            "UPDATE operacion SET estado = 'NO_CONCRETADA'",
        ]), run_time=0.6)
        self.play(tb.quitar_candado(tb.a2), FadeOut(c2), tb.estado("NO_CONCRETADA", C_LIB), run_time=0.6)
        fin = self.leyenda(f"Reserva liberada {b('≤ 75 s')} después de iniciada\n(60 s de plazo + un ciclo de 15 s),\n"
                           "con colección y su base disponibles.")
        self.play(Transform(ley, fin), run_time=0.5)
        self.pie("QA-03 · IT-24 (corte en Revalidar) · docs/arquitectura.md §5 (recuperación)")

    # ------------------------------------------------------------------
    def caida_despues(self):
        self.diapo(
            "Escenario 6 después de decidir: las dos copias apartadas, la Oferta ya cerrada y P5 en CONFIRMANDO. "
            "Se cae antes de transferir. Acá no se compensa: se completa."
        )
        tb = self.tablero("Se cae después de decidir", "Escenario 6 · CONFIRMANDO solo puede completarse", "P5")
        self.play(FadeIn(tb.candado(tb.a2, "P5"), scale=1.3), FadeIn(tb.candado(tb.b2, "P5"), scale=1.3),
                  tb.estado("CONFIRMANDO", C_CONF), linea_nueva(tb.of_lin[0], "CERRADA · ganó P5", OK),
                  run_time=0.7)
        caida = self.caer(tb)
        ley = self.leyenda(f"P5 decidió ({b('CONFIRMANDO')}), pero no llegó a\ntransferir.")
        self.play(FadeIn(ley), *tb.mostrar_detalle([
            "operacion P5: CONFIRMANDO",
            "oferta O: CERRADA · operacion_causante = P5",
            "reservas (91c2, P5) y (e2d4, P5)",
            "-- ya no se puede compensar: solo completar",
        ]), run_time=0.5)

        self.diapo(
            "El recuperador encuentra P5 en CONFIRMANDO sin avance y vuelve a pedir la transferencia. Transferir es "
            "idempotente por operación: si ya se había aplicado, colección responde lo mismo sin moverlas otra vez."
        )
        self.play(Restore(tb.p_int), FadeOut(caida), run_time=0.4)
        rec = self.recuperador(tb)
        self.play(FadeIn(rec, shift=DOWN * 0.1), run_time=0.4)
        c = tb.comando("Transferir(P5)", tb.p_col)
        self.play(GrowArrow(c[0]), FadeIn(c[1]), *tb.mostrar_detalle([
            "si operacion_local P5 ya es TRANSFERIDA:",
            "  responder «ya aplicada», sin mover nada",
            "si no: mover 91c2 → B y e2d4 → A,",
            "  borrar reservas, TRANSFERIDA · COMMIT",
        ]), run_time=0.7)
        da, db = tb.b2.get_center(), tb.a2.get_center()
        self.play(tb.quitar_candado(tb.a2), tb.quitar_candado(tb.b2), run_time=0.3)
        self.play(tb.a2.animate(path_arc=-PI / 2).move_to(da), tb.b2.animate(path_arc=-PI / 2).move_to(db),
                  run_time=1.1)
        self.play(FadeOut(c), tb.estado("COMPLETADA", C_CONF), run_time=0.5)
        fin = self.leyenda(f"Resultado {b('binario')}: antes del punto de no\nretorno se libera todo; después, se\n"
                           f"reintenta hasta aplicar. {b('Nunca a medias')}.")
        self.play(Transform(ley, fin), run_time=0.5)
        self.pie("QA-03 · IT-24 (corte en Transferir) · ADR-0005 · ADR-0015")

    # ------------------------------------------------------------------
    def comandos_tardios(self):
        self.diapo(
            "Por qué la recuperación no duplica efectos. Colección guarda, por operación y en la misma transacción "
            "que cada comando, un registro local: ACTIVA, LIBERADA o TRANSFERIDA. Un comando tardío o repetido "
            "se responde con ese registro."
        )
        self.despejar()
        self.titular("¿Por qué no se duplica nada?", "Cada comando es idempotente por operación")
        filas = [
            ["operacion_local", "fase", "Si llega…", "Respuesta"],
            ["P4", col("LIBERADA", WARN), "Apartar(P4) tardío", col("rechazado: la operación ya terminó", BAD)],
            ["P5", col("TRANSFERIDA", OK), "Transferir(P5) repetido", col("«ya aplicada»: no mueve nada", OK)],
            ["P2", col("LIBERADA", WARN), "Liberar(P2) repetido", col("lo mismo, sin cambios", OK)],
        ]
        tb = tabla(filas, [2.7, 2.4, 3.6, 4.6], size=20, pad=0.14, fuentes=["mono", "mono", "mono", None])
        tb.next_to(self._titulo, DOWN, buff=0.55).set_x(0)
        self.play(FadeIn(tb[0]), LaggedStart(*[FadeIn(f, shift=UP * 0.06) for f in tb[1:]], lag_ratio=0.25),
                  run_time=1.4)
        v = viñetas([
            f"Apartar, revalidar, transferir y liberar se identifican por {b('la operación')}: el recuperador puede\nretomar cualquier paso.",
            f"La transferencia es {b('una sola transacción')} en colección, registrada una vez por operación.",
            f"El operador {b('solo inspecciona')}: no libera ni cierra nada (RF-36); eso lo hacen los mecanismos\nautomáticos.",
        ], size=19, buff=0.26)
        v.next_to(tb, DOWN, buff=0.6).set_x(0)
        self.play(LaggedStart(*[FadeIn(x, shift=UP * 0.08) for x in v], lag_ratio=0.2), run_time=1.2)
        self.pie("ADR-0006 · ADR-0015 (comandos tardíos) · tabla operacion_local de coleccion-y-sobres")

    # ------------------------------------------------------------------
    def vencimiento_vs_aceptacion(self):
        self.diapo(
            "Escenario 12: el vencimiento automático, o una cancelación, coincide con la decisión de una "
            "aceptación. Las dos son escrituras condicionales sobre la misma fila de la Oferta: la base "
            "serializa y solo una afecta la fila."
        )
        self.despejar()
        self.titular("Vencimiento contra aceptación", "Escenario 12 · también con cancelación · un único resultado, nunca ambos")
        fila = caja("oferta O · ACTIVA · v7", C_INT, w=3.6, h=0.75, size=19)
        izq = VGroup(T("decisión de P6", size=18, color=C_CONF, weight=BOLD),
                     M("UPDATE oferta SET estado='CERRADA'\n WHERE estado='ACTIVA'\n AND vence_en > now()\n AND P6 = ANY(operaciones_en_curso)",
                       size=14, color=FG)).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
        der = VGroup(T("vencimiento (cada 60 s)", size=18, color=C_LIB, weight=BOLD),
                     M("UPDATE oferta SET estado='CERRADA',\n  motivo='VENCIMIENTO'\n WHERE estado='ACTIVA'\n AND version = 7",
                       size=14, color=FG)).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
        VGroup(izq, fila, der).arrange(RIGHT, buff=0.55).move_to(np.array([0, 0.9, 0]))
        self.play(FadeIn(fila), FadeIn(izq), FadeIn(der), run_time=0.7)
        d1 = Dot(color=C_CONF, radius=0.1).move_to(izq.get_right())
        d2 = Dot(color=C_LIB, radius=0.1).move_to(der.get_left())
        self.play(d1.animate.move_to(fila.get_left() + LEFT * 0.16), d2.animate.move_to(fila.get_right() + RIGHT * 0.16),
                  run_time=0.8)
        r1 = chip("1 fila: gana", OK, size=15, font=SANS).next_to(fila, DOWN, buff=0.2).shift(LEFT * 1.2)
        r2 = chip("0 filas → relee", BAD, size=15, font=SANS).next_to(fila, DOWN, buff=0.2).shift(RIGHT * 1.2)
        self.play(FadeIn(r1), FadeIn(r2), run_time=0.5)

        self.diapo(
            "Las dos salidas posibles. Si gana el vencimiento, la decisión de P6 no afecta filas, relee la oferta "
            "cerrada, pasa a LIBERANDO y libera. Si gana la decisión, el vencimiento no afecta filas y no hace nada. "
            "La cancelación además exige que no haya operaciones en curso."
        )
        a = VGroup(T("Si gana el vencimiento", size=19, color=C_LIB, weight=BOLD),
                   T("P6 lee la oferta cerrada → LIBERANDO\n→ libera sus reservas → NO_CONCRETADA", size=17,
                     color=FG, line_spacing=0.9)).arrange(DOWN, aligned_edge=LEFT, buff=0.15)
        b_ = VGroup(T("Si gana la decisión", size=19, color=C_CONF, weight=BOLD),
                    T("el vencimiento afecta 0 filas: nada que vencer\nP6 → CONFIRMANDO → transferir → COMPLETADA",
                      size=17, color=FG, line_spacing=0.9)).arrange(DOWN, aligned_edge=LEFT, buff=0.15)
        VGroup(a, b_).arrange(RIGHT, buff=1.2, aligned_edge=UP).move_to(np.array([0, -1.6, 0]))
        self.play(FadeIn(a, shift=UP * 0.1), FadeIn(b_, shift=UP * 0.1), run_time=0.7)
        nota = MK(f"Aceptar comprueba la fecha por su cuenta: la demora del proceso de vencimiento {b('no permite')} "
                  "aceptar una oferta vencida.", size=17, color=MUTED)
        ajustar(nota, 13)
        nota.to_edge(DOWN, buff=0.75)
        self.play(FadeIn(nota), run_time=0.4)
        self.pie("RF-18 a RF-20 · IT-25 · IT-16 · docs/arquitectura.md §5 (escenario 12)")

    # ------------------------------------------------------------------
    def respuesta_perdida(self):
        self.diapo(
            "Escenario 7: la operación se completó, pero la respuesta no llegó al cliente. El cliente reintenta con "
            "la misma identidad de operación, o consulta. Nunca se crea otra operación con esa identidad."
        )
        self.despejar()
        self.titular("Respuesta perdida", "Escenario 7 · una consulta revela el resultado real, sin reejecutar")
        cli = caja("cliente de B", FG, w=2.0, h=0.8, size=18, font=SANS, fill=0.04).move_to(np.array([-5.7, 0.6, 0]))
        srv = servicio("intercambios", w=2.6, h=0.8).move_to(np.array([1.4, 0.6, 0]))
        db_ = cilindro(C_INT, w=0.7, h=0.6, label="operación P7").move_to(np.array([4.9, 0.75, 0]))
        a_db = Arrow(srv.get_right(), db_[4].get_left() + DOWN * 0.3, buff=0.12, color=C_INT, stroke_width=2.5,
                     tip_length=0.14)
        self.play(FadeIn(cli), FadeIn(srv), FadeIn(db_), GrowArrow(a_db), run_time=0.6)
        ida = Arrow(cli.get_right() + UP * 0.15, srv.get_left() + UP * 0.15, buff=0.1, color=FG, stroke_width=3,
                    tip_length=0.16)
        ida_t = M("PUT /v1/ofertas/O/operaciones/P7", size=14).next_to(ida, UP, buff=0.08)
        self.play(GrowArrow(ida), FadeIn(ida_t), run_time=0.6)
        ok = chip("P7 COMPLETADA", OK, size=15).next_to(db_, DOWN, buff=0.45)
        self.play(FadeIn(ok), run_time=0.4)
        vuelta = DashedLine(srv.get_left() + DOWN * 0.15, cli.get_right() + DOWN * 0.15, buff=0.1,
                            stroke_color=MUTED, dash_length=0.1)
        corte = cruz(s=0.35).move_to(vuelta.get_center())
        t_out = T("timeout del cliente", size=15, color=BAD).next_to(corte, DOWN, buff=0.1)
        self.play(Create(vuelta), run_time=0.5)
        self.play(Create(corte), FadeIn(t_out), run_time=0.4)

        self.diapo(
            "Dos formas de saber el resultado: repetir el mismo PUT, que devuelve el resultado conservado, o "
            "consultar la operación. Si todavía estuviera en curso, devuelve ese estado."
        )
        op1 = VGroup(M("PUT  …/operaciones/P7   (mismo id)", size=16),
                     MK(f"→ {col('200', OK)} resultado conservado: COMPLETADA, sin nuevos efectos", size=17, color=MUTED))
        op2 = VGroup(M("GET  /v1/operaciones/P7", size=16),
                     MK(f"→ {col('200', OK)} con el estado o el resultado conservado (RF-22)", size=17, color=MUTED))
        op3 = VGroup(M("PUT  …/operaciones/P7   si sigue EN_CURSO o CONFIRMANDO", size=16, color=MUTED),
                     MK(f"→ {col('202', WARN)} con su estado y Location: /v1/operaciones/P7", size=17, color=MUTED))
        for o in (op1, op2, op3):
            o.arrange(DOWN, aligned_edge=LEFT, buff=0.08)
        grupo = VGroup(op1, op2, op3).arrange(DOWN, aligned_edge=LEFT, buff=0.32).move_to(np.array([-0.6, -1.75, 0]))
        self.play(LaggedStart(*[FadeIn(o, shift=UP * 0.08) for o in grupo], lag_ratio=0.25), run_time=1.2)
        self.pie("RF-22 · IT-11 (apertura) e IT-26 (aceptación) · ADR-0006")

    # ------------------------------------------------------------------
    def cue_demo(self):
        filas = [
            ["Paso", "Escenario", "Qué tiene que verse"],
            ["4", "3 · intercambio 1:1", "las dos copias transferidas una sola vez; colección de A y B; el trace"],
            ["5", "11 y 4 · dos aceptaciones", "quién ganó, quién fue rechazado, y que no quedaron reservas"],
            ["6", "5 y 6 · falla inyectada", "corte en Revalidar → se libera; corte en Transferir → se completa una vez"],
            ["7", "7 · respuesta perdida", "GET /v1/operaciones/{id} devuelve el resultado real, sin reejecutar"],
            ["8", "12 · vencimiento o cancelación", "un único resultado: intercambio completo u oferta cerrada"],
        ]
        self.demo("Coordinación: el camino feliz demuestra que se programó; el fallo, que se diseñó.",
                  filas, [1.0, 4.2, 8.0], "staging · AKS · fallas con el interceptor de staging",
                  nota="Las fallas se eligen con la marca del X-Correlation-Id: it-cortar-revalidar., "
                       "it-cortar-transferir. o it-demorar-revalidar. (ADR-0048). Plan B: IT-19 a IT-27 del último pipeline.",
                  notas="Cambiar a la terminal y al navegador. Seguir guion.md, bloque Coordinación.")
