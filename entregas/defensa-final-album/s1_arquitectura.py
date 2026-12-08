import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from manim import *  # noqa: E402,F403

from estilo import *  # noqa: E402,F403


def servicio_con_base(nombre: str, w: float = 3.5, h: float = 0.82, base: bool = True,
                      size: float = 15.5) -> VGroup:
    color = SERVICIOS[nombre]
    r = RoundedRectangle(width=w, height=h, corner_radius=0.12, stroke_color=color, stroke_width=2.5,
                         fill_color=color, fill_opacity=0.12)
    t = M(nombre, size=size)
    ajustar(t, w - 0.9 if base else w - 0.4)  # con cilindro, deja aire entre el nombre y el cilindro
    g = VGroup(r)
    if base:
        cil = cilindro(color, w=0.36, h=0.3)
        cil.move_to(r.get_right() + LEFT * 0.36 + UP * 0.02)
        t.move_to(r).align_to(r, LEFT).shift(RIGHT * 0.2)
        g.add(t, cil)
    else:
        sin = T("sin base propia", size=12, color=MUTED)
        t.move_to(r).align_to(r, LEFT).shift(RIGHT * 0.2)
        sin.next_to(r, DOWN, buff=0.06).align_to(r, LEFT)
        g.add(t, sin)
    return g


class Arquitectura(Base):
    seccion = "Arquitectura"
    color_seccion = C_COL

    def construct(self):
        self.encabezado(animar=False)
        self.contextos()
        self.contenedores()
        self.propiedad()
        self.por_que_el_corte()
        self.posee_y_coordina()
        self.sin_kafka()
        self.cue_demo()

    # ------------------------------------------------------------------
    def cue_demo(self):
        self.demo(
            ["login con Google", "seis servicios en AKS", "sin sesión: 401"],
            notas="Demo, bloque Arquitectura (guion.md). Condición previa: ArgoCD con album-dev, album-staging y "
                  "album-prod Synced/Healthy y seis servicios reales. Paso 1 (escenario 16): login real con Google; "
                  "el álbum y los sobres iniciales se crean solos (RF-A01, RF-A02), por la incorporación por "
                  "evento de ADR-0018. Paso 1: abrir un sobre sin token o con uno vencido da 401 y no cambia nada.",
        )

    # ------------------------------------------------------------------
    def contextos(self):
        self.diapo(
            "Los seis contextos acotados de la primera entrega se convierten, uno a uno, en seis servicios. "
            "No hay desvíos. Nombrar el tipo: dos núcleos (colección e intercambios), "
            "tres de soporte y uno genérico (identidad, detrás de una ACL frente a Google)."
        )
        self.titular("Seis contextos, seis servicios")
        ctx = [
            ("Colección y Sobres", "núcleo", "coleccion-y-sobres"),
            ("Intercambios", "núcleo", "intercambios"),
            ("Retos y Promociones", "soporte", "retos-y-promociones"),
            ("Panorama del Coleccionista", "soporte", "panorama-del-coleccionista"),
            ("Supervisión Operativa", "soporte", "supervision-operativa"),
            ("Acceso e Identidad", "genérico", "acceso-e-identidad"),
        ]
        izq = VGroup()
        der = VGroup()
        for nombre, tipo, srv in ctx:
            color = SERVICIOS[srv]
            c = caja(nombre, color, w=4.3, h=0.62, size=20, font=SANS, fill=0.06)
            tp = T(tipo, size=15, color=color)
            tp.next_to(c, LEFT, buff=0.2)
            izq.add(VGroup(c, tp))
            der.add(servicio(srv, w=4.0, h=0.62, size=19))
        izq.arrange(DOWN, buff=0.18).move_to(np.array([-2.9, -0.35, 0]))
        for i, d in enumerate(der):
            d.move_to(np.array([3.6, izq[i].get_y(), 0]))
        enc_i = T("Contexto acotado", size=17, color=MUTED).next_to(izq, UP, buff=0.25)
        enc_d = T("Servicio desplegable", size=17, color=MUTED).next_to(der, UP, buff=0.25)
        self.play(FadeIn(enc_i), LaggedStart(*[FadeIn(x, shift=RIGHT * 0.1) for x in izq], lag_ratio=0.1),
                  run_time=1.3)
        flechas = VGroup(*[flecha(izq[i][0].get_right(), der[i].get_left(), color=DIM, buff=0.12)
                           for i in range(len(ctx))])
        self.play(FadeIn(enc_d), LaggedStart(*[AnimationGroup(GrowArrow(f), FadeIn(d, shift=LEFT * 0.2))
                                               for f, d in zip(flechas, der)], lag_ratio=0.1), run_time=1.5)

        self.diapo(
            "Alternativas descartadas del ADR-0001, por si preguntan por qué seis. "
            "La que más importa: unir intercambios con colección haría el intercambio una transacción local, "
            "pero elimina el proceso distribuido y mezcla ciclos de vida."
        )
        self.despejar()
        self.titular("Cortes descartados")
        alts = viñetas([
            f"{b('Unir intercambios y colección')}: mezcla ofertas que viven días\ncon tenencias que cambian en cada apertura.",
            f"{b('Partir colección y sobres')}: abrir un sobre pasaría a ser una saga.",
            f"{b('Un único servicio de soporte')}: junta el cupo de un código\ncon rankings de lectura masiva.",
            f"{b('Panorama y supervisión juntos')}: actores con autorización\ny expectativas opuestas.",
        ], size=26, punto=BAD, buff=0.45, ancho=12.4)
        alts.next_to(self._titulo, DOWN, buff=0.8).to_edge(LEFT, buff=1.0)
        self.play(LaggedStart(*[FadeIn(a, shift=UP * 0.08) for a in alts], lag_ratio=0.2), run_time=1.4)

    # ------------------------------------------------------------------
    def contenedores(self):
        self.diapo(
            "Diagrama de contenedores, C4 nivel 2. Cada servicio con su PostgreSQL propio; "
            "supervisión no tiene base. Primero las llamadas síncronas gRPC: todas las que necesitan "
            "el dato vigente van al dueño."
        )
        self.despejar()
        self.titular("Contenedores")
        pos = {
            "supervision-operativa": np.array([-5.0, 0.95, 0]),
            "panorama-del-coleccionista": np.array([0.0, 0.95, 0]),
            "acceso-e-identidad": np.array([5.0, 0.95, 0]),
            "intercambios": np.array([-5.0, -0.75, 0]),
            "coleccion-y-sobres": np.array([0.0, -0.75, 0]),
            "retos-y-promociones": np.array([5.0, -0.75, 0]),
        }
        cajas = {}
        for n, p in pos.items():
            # la columna del medio, más ancha: ahí van los nombres más largos
            g = servicio_con_base(n, w=3.4 if p[0] == 0 else 2.9, base=(n != "supervision-operativa"))
            g.move_to(p)
            cajas[n] = g
        self.play(LaggedStart(*[FadeIn(g, scale=0.9) for g in cajas.values()], lag_ratio=0.1), run_time=1.2)

        def grpc(a, b_, etiqueta=None, lado=UP, color=MUTED):
            f = flecha_bordes(cajas[a], cajas[b_], color=color, buff=0.06, grosor=2.5)
            g = VGroup(f)
            if etiqueta:
                t = T(etiqueta, size=12, color=MUTED, line_spacing=0.8)
                hueco = abs(cajas[b_][0].get_left()[0] - cajas[a][0].get_right()[0])
                hueco = min(hueco, abs(cajas[a][0].get_left()[0] - cajas[b_][0].get_right()[0]))
                ajustar(t, hueco - 0.3)  # entra en el hueco entre las cajas con aire a los costados
                t.next_to(f, lado, buff=0.08)
                g.add(t)
            return g

        sync = VGroup(
            grpc("intercambios", "coleccion-y-sobres", "apartar · revalidar\ntransferir · liberar", DOWN, C_INT),
            grpc("retos-y-promociones", "coleccion-y-sobres", "álbumes para\nactivar retos", DOWN, C_RET),
            grpc("panorama-del-coleccionista", "coleccion-y-sobres", None, color=C_PAN),
            grpc("panorama-del-coleccionista", "intercambios", None, color=C_PAN),
            grpc("panorama-del-coleccionista", "retos-y-promociones", None, color=C_PAN),
            grpc("supervision-operativa", "intercambios", None, color=C_SUP),
            grpc("supervision-operativa", "coleccion-y-sobres", None, color=C_SUP),
        )
        ley = VGroup(Line(ORIGIN, RIGHT * 0.6, stroke_color=FG, stroke_width=2.5),
                     T("gRPC: dato vigente", size=15, color=MUTED)).arrange(RIGHT, buff=0.15)
        ley.to_corner(DOWN + RIGHT, buff=0.35).shift(UP * 0.35)
        self.play(LaggedStart(*[Create(s) for s in sync], lag_ratio=0.12), FadeIn(ley), run_time=1.8)

        self.diapo(
            "Los hechos consumados viajan por Kafka: un tópico por contexto productor, publicado por el relay "
            "del outbox. Panorama y retos consumen; colección consume el primer acceso y los otorgamientos."
        )
        banda = RoundedRectangle(width=13.5, height=0.95, corner_radius=0.16, stroke_color=C_KAF,
                                 stroke_width=2, fill_color=C_KAF, fill_opacity=0.07)
        banda.move_to(np.array([0, -2.55, 0]))
        kaf = T("Kafka", size=18, color=C_KAF, weight=BOLD).move_to(banda.get_left() + RIGHT * 0.65)
        topicos = VGroup(*[chip(f"{n}.eventos", SERVICIOS[n], size=13)
                           for n in ["acceso-e-identidad", "intercambios", "coleccion-y-sobres", "retos-y-promociones"]])
        topicos.arrange(RIGHT, buff=0.18).move_to(banda).shift(RIGHT * 0.55)
        ajustar(topicos, 11.2)
        asyn = VGroup()
        for n in ["intercambios", "coleccion-y-sobres", "retos-y-promociones"]:
            c = cajas[n]
            asyn.add(flecha(c.get_bottom(), np.array([c.get_x(), banda.get_top()[1], 0]), color=C_KAF,
                            punteada=True, buff=0.04, grosor=2.2))
        # acceso está encima de retos: su flecha baja por la derecha y termina dentro de la banda
        acc = cajas["acceso-e-identidad"]
        codo = np.array([acc.get_right()[0] + 0.17, acc.get_right()[1], 0])
        tramo = DashedLine(acc[0].get_right(), codo, dash_length=0.11, stroke_color=C_KAF, stroke_width=2.2)
        bajada = flecha(codo, np.array([codo[0], banda.get_top()[1], 0]), color=C_KAF, punteada=True,
                        buff=0.04, grosor=2.2)
        asyn.add(VGroup(tramo, bajada))
        self.play(FadeOut(ley), Create(banda), FadeIn(kaf), LaggedStart(*[FadeIn(t) for t in topicos], lag_ratio=0.1),
                  run_time=1.0)
        self.play(LaggedStart(*[Create(a) for a in asyn], lag_ratio=0.15), run_time=1.2)

        self.diapo(
            "Arriba, el punto de entrada: el gateway Envoy valida la sesión con la clave pública de identidad, "
            "sin leer su base, genera la correlación y exige el rol Operador en las rutas de supervisión. "
            "Identidad es el único que habla con Google."
        )
        gw = caja("gateway (Envoy)", C_GW, w=5.2, h=0.62, size=19, fill=0.08)
        gw.move_to(np.array([-1.3, 2.25, 0]))
        gw_sub = T("sesión · correlación · rol Operador", size=13, color=MUTED)
        gw_sub.next_to(gw, DOWN, buff=0.05)
        cli = caja("cliente", FG, w=1.5, h=0.62, size=17, font=SANS, fill=0.03)
        cli.next_to(gw, LEFT, buff=0.7)
        goo = caja("Google OIDC", "#4285F4", w=2.0, h=0.62, size=17, font=SANS, fill=0.08)
        goo.move_to(np.array([4.9, 2.25, 0]))
        f1 = flecha_bordes(cli, gw, color=FG, grosor=2.5)
        rest = T("REST", size=13, color=MUTED).next_to(f1, DOWN, buff=0.04)
        f3 = flecha_bordes(acc, goo, color="#4285F4", grosor=2.5)
        self.play(FadeIn(cli), FadeIn(gw), FadeIn(gw_sub), GrowArrow(f1), FadeIn(rest),
                  FadeIn(goo), GrowArrow(f3), run_time=1.2)

    # ------------------------------------------------------------------
    def propiedad(self):
        self.diapo(
            "Un único escritor por dato. Lo que otro servicio necesita vigente, se lo pide al dueño por gRPC; "
            "lo que admite demora, lo recibe por eventos y lo proyecta. Las proyecciones de solo lectura las "
            "materializa panorama, con atraso aceptable de 5 s normal y 60 s en el pico (QA-11)."
        )
        self.despejar(titulo=False)
        self.titular("Un único escritor por dato")
        filas = [
            ["Dato", "Escritor", "Los demás", "Consistencia"],
            ["Copias, reservas y cantidades", "coleccion-y-sobres", "gRPC al dueño", col("fuerte", OK)],
            ["Sobres y aperturas", "coleccion-y-sobres", "API del dueño", col("fuerte", OK)],
            ["Ofertas y operaciones", "intercambios", "gRPC y eventos", col("fuerte", OK)],
            ["Retos, códigos, cupos y canjes", "retos-y-promociones", "gRPC y eventos", col("fuerte", OK)],
            ["Cuentas, roles y primer acceso", "acceso-e-identidad", "token firmado", col("fuerte", OK)],
            ["Porcentaje, actividad, rankings", "panorama-del-coleccionista", "eventos", col("eventual ≤ 5 s", WARN)],
            ["Diagnóstico del operador", "supervision-operativa", "consulta a los dueños", col("lee lo vigente", MUTED)],
        ]
        tb = tabla(filas, [4.1, 4.05, 2.95, 2.0], size=19, pad=0.15, fuentes=[None, "mono", None, None],
                   colores=[FG, None, MUTED, None])
        for i, fila in enumerate(tb[1:], start=1):
            srv = filas[i][1]
            fila[1].set_color(SERVICIOS[srv])
        tb.next_to(self._titulo, DOWN, buff=0.45).set_x(0)
        self.play(FadeIn(tb[0]), run_time=0.3)
        self.play(LaggedStart(*[FadeIn(f, shift=UP * 0.06) for f in tb[1:]], lag_ratio=0.12), run_time=1.6)

    # ------------------------------------------------------------------
    def por_que_el_corte(self):
        self.diapo(
            "La respuesta fuerte a por qué se cortó así sale de la sección 4 de la consigna: lo que tiene que ser "
            "correcto al instante vive junto a su invariante, en una transacción local del dueño; lo que puede "
            "demorar queda detrás de eventos."
        )
        self.despejar()
        self.titular("Al instante o después")
        izq_t = T("Correcto al instante", size=26, color=OK, weight=BOLD)
        der_t = T("Puede demorar", size=26, color=WARN, weight=BOLD)
        izq_t.move_to(np.array([-3.6, 1.6, 0]))
        der_t.move_to(np.array([3.6, 1.6, 0]))
        sep = DashedLine(np.array([0, 2.2, 0]), np.array([0, -2.9, 0]), stroke_color=DIM)
        self.play(FadeIn(izq_t), FadeIn(der_t), Create(sep), run_time=0.7)
        fuertes = ["cantidades de la colección", "contenido y estado de un sobre", "resultado de publicar una oferta",
                   "resultado de un intercambio", "cupo de un código promocional"]
        eventuales = ["porcentaje del álbum", "progreso de retos", "rankings", "notificaciones y actividad"]
        items_f = VGroup(*[chip(x, OK, size=18, font=SANS, fill=0.1) for x in fuertes])
        items_e = VGroup(*[chip(x, WARN, size=18, font=SANS, fill=0.1) for x in eventuales])
        mezcla = VGroup(*items_f, *items_e)
        mezcla.arrange_in_grid(rows=3, buff=(0.25, 0.25)).move_to(np.array([0, -0.6, 0]))
        ajustar(mezcla, 12.5)
        self.play(FadeIn(mezcla, shift=UP * 0.1), run_time=0.6)
        destino_f = items_f.copy().arrange(DOWN, buff=0.18).move_to(np.array([-3.6, -0.6, 0]))
        destino_e = items_e.copy().arrange(DOWN, buff=0.18).move_to(np.array([3.6, -0.6, 0]))
        destino_e.align_to(destino_f, UP)
        self.play(*[it.animate.move_to(d) for it, d in zip(items_f, destino_f)],
                  *[it.animate.move_to(d) for it, d in zip(items_e, destino_e)], run_time=1.4)
        ej = MK(f"Abrir un sobre: las copias {b('al instante')}, el porcentaje {b('después')}.", size=21, color=MUTED)
        ej.to_edge(DOWN, buff=0.6)
        self.play(FadeIn(ej), run_time=0.5)

    # ------------------------------------------------------------------
    def posee_y_coordina(self):
        self.diapo(
            "Pregunta de la guía: quién posee las cantidades y quién coordina el intercambio, y por qué no son el "
            "mismo. Colección posee las copias; intercambios coordina. Colección nunca libera una reserva "
            "por su cuenta: solo por orden de la operación dueña."
        )
        self.despejar()
        self.titular("Dueño y coordinador")
        col_c = servicio_con_base("coleccion-y-sobres", w=4.4, h=0.95, size=19)
        int_c = servicio_con_base("intercambios", w=4.4, h=0.95, size=19)
        int_c.move_to(np.array([-3.6, 1.0, 0]))
        col_c.move_to(np.array([3.6, 1.0, 0]))
        d_int = T("coordina la Oferta y la Operación", size=19, color=MUTED).next_to(int_c, DOWN, buff=0.2)
        d_col = T("posee las copias y sus reservas", size=19, color=MUTED).next_to(col_c, DOWN, buff=0.2)
        f = flecha_bordes(int_c, col_c, color=C_INT, grosor=3)
        ft = T("comandos gRPC", size=17, color=C_INT).next_to(f, UP, buff=0.1)
        self.play(FadeIn(int_c), FadeIn(col_c), run_time=0.6)
        self.play(GrowArrow(f), FadeIn(ft), FadeIn(d_int), FadeIn(d_col), run_time=0.8)
        porque = viñetas([
            f"{b('Ciclos de vida distintos')}: una oferta vive días; una tenencia cambia en cada apertura.",
            f"{b('Contención separada')}: una oferta disputada no frena la apertura de sobres.",
            f"{b('Autoridad clara')}: colección decide la última copia; intercambios, quién gana.",
            f"Colección {b('nunca libera por su cuenta')}: solo por orden de la operación.",
        ], size=21, buff=0.26)
        porque.next_to(VGroup(d_int, d_col), DOWN, buff=0.55).set_x(0)
        self.play(LaggedStart(*[FadeIn(p, shift=UP * 0.08) for p in porque], lag_ratio=0.2), run_time=1.4)

    # ------------------------------------------------------------------
    def sin_kafka(self):
        self.diapo(
            "Qué sigue funcionando sin el broker. Todo lo que es fuerte no depende de Kafka: el intercambio "
            "coordina por gRPC. Los eventos esperan en el outbox de cada productor y se publican en orden por "
            "clave cuando vuelve."
        )
        self.despejar()
        self.titular("Kafka caído")
        kaf = caja("Kafka", C_KAF, w=2.4, h=0.9, size=26, font=SANS, fill=0.12)
        kaf.move_to(np.array([0, 1.95, 0]))
        self.play(FadeIn(kaf), run_time=0.4)
        x = chip("caído", BAD, size=18, font=SANS, fill=0.2).next_to(kaf, RIGHT, buff=0.25)
        kaf.save_state()
        self.play(FadeIn(x, shift=LEFT * 0.1), kaf.animate.fade(0.65), run_time=0.6)
        sigue = viñetas([
            "login y sesiones ya emitidas",
            "abrir sobres (cuentas ya incorporadas)",
            "publicar y aceptar ofertas",
            "el intercambio completo: es gRPC",
        ], size=20, punto=OK, buff=0.22)
        atrasa = viñetas([
            "porcentaje, retos y rankings",
            "notificaciones y actividad",
            "cuenta nueva: queda en PREPARANDO",
        ], size=20, punto=WARN, buff=0.22)
        ts = T("Sigue funcionando", size=21, color=OK, weight=BOLD)
        ta = T("Se atrasa", size=21, color=WARN, weight=BOLD)
        g1 = VGroup(ts, sigue).arrange(DOWN, buff=0.25, aligned_edge=LEFT).move_to(np.array([-3.9, 0, 0]))
        g2 = VGroup(ta, atrasa).arrange(DOWN, buff=0.25, aligned_edge=LEFT).move_to(np.array([3.9, 0, 0]))
        for g_ in (g1, g2):
            g_.align_to(np.array([0, -0.4, 0]), UP)
        self.play(FadeIn(g1, shift=RIGHT * 0.1), FadeIn(g2, shift=LEFT * 0.1), run_time=0.8)
        # Outbox creciendo
        ob = panel(2.6, 1.0, color=C_COL, titulo="outbox pendiente", color_titulo=C_COL, size=14)
        ob.move_to(np.array([0, 0.45, 0]))
        n = numero(12, size=34, color=FG).move_to(ob.get_center() + DOWN * 0.12)
        relay = flecha(ob.get_top(), kaf.get_bottom(), color=C_KAF, punteada=True, buff=0.08)
        rl = T("relay: espera", size=14, color=C_KAF).next_to(relay, RIGHT, buff=0.1)
        self.play(FadeIn(ob), FadeIn(n), Create(relay), FadeIn(rl), run_time=0.5)
        self.play(ChangeDecimalToValue(n, 340), run_time=1.4, rate_func=linear)
        self.diapo("Cuando Kafka vuelve, el relay publica lo pendiente en orden por clave; los consumidores "
                   "descartan repetidos con su inbox.")
        rl2 = T("relay: publica", size=14, color=OK).move_to(rl, aligned_edge=LEFT)
        self.play(FadeOut(x), Restore(kaf), Transform(rl, rl2), run_time=0.5)
        self.play(ChangeDecimalToValue(n, 0), run_time=1.0)
        fin = MK(f"Publica {b('en orden por clave')}; el inbox descarta repetidos.", size=21, color=MUTED)
        fin.to_edge(DOWN, buff=0.6)
        self.play(FadeIn(fin), run_time=0.4)
