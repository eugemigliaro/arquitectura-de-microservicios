import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from manim import *  # noqa: E402,F403

from estilo import *  # noqa: E402,F403


class Idempotencia(Base):
    seccion = "Idempotencia y consistencia"
    peso = "20 %"
    bloque = "idempotencia"
    color_seccion = C_RET

    def construct(self):
        self.encabezado(animar=False)
        self.api()
        self.api_tabla()
        self.consumidores()
        self.orden()
        self.outbox()
        self.concurrencia()
        self.fuerte_eventual()
        self.cue_demo()

    # ------------------------------------------------------------------
    def api(self):
        self.diapo(
            "Idempotencia en la API: el cliente genera la identidad del intento y la pone en la ruta. Demo de la "
            "guía: tres aperturas en paralelo del mismo sobre con la misma clave. Llegan a réplicas distintas; "
            "las copias se acreditan una sola vez y las tres respuestas traen el mismo contenido."
        )
        self.titular("La misma clave, el mismo resultado", "Escenarios 1 y 2 · tres aperturas en paralelo con la misma clave")
        ruta = chip("PUT /v1/sobres/S/solicitudes-de-apertura/A1", C_COL, size=17)
        ruta.next_to(self._titulo, DOWN, buff=0.35).align_to(self._titulo, LEFT)
        cli = caja("cliente", FG, w=1.6, h=0.8, size=18, font=SANS, fill=0.04).move_to(np.array([-5.7, -0.4, 0]))
        r1 = servicio("coleccion-y-sobres", w=2.9, h=0.62, size=15, sub=None).move_to(np.array([-1.6, 0.55, 0]))
        r2 = servicio("coleccion-y-sobres", w=2.9, h=0.62, size=15).move_to(np.array([-1.6, -1.35, 0]))
        t1 = T("réplica 1", size=13, color=MUTED).next_to(r1, UP, buff=0.05)
        t2 = T("réplica 2", size=13, color=MUTED).next_to(r2, DOWN, buff=0.05)
        base = cilindro(C_COL, w=0.9, h=0.8, label="PostgreSQL de colección").move_to(np.array([2.0, -0.25, 0]))
        filas_db = panel(3.6, 2.3, color=GRID, titulo="después de las tres", size=13).move_to(np.array([5.05, -0.4, 0]))
        self.play(FadeIn(ruta), FadeIn(cli), FadeIn(r1), FadeIn(r2), FadeIn(t1), FadeIn(t2), FadeIn(base),
                  run_time=0.8)
        tramos = [(cli.get_right() + UP * 0.2, r1.get_left() + UP * 0.13),
                  (cli.get_right(), r1.get_left() + DOWN * 0.13),
                  (cli.get_right() + DOWN * 0.2, r2.get_left())]
        flechas = VGroup(*[Arrow(a_, b_, buff=0.1, color=FG, stroke_width=2.5, tip_length=0.15) for a_, b_ in tramos])
        etiquetas = VGroup(
            M("A1", size=14, color=HL).next_to(flechas[0].point_from_proportion(0.55), UP, buff=0.12),
            M("A1", size=14, color=HL).next_to(flechas[1].point_from_proportion(0.62), DOWN, buff=0.08),
            M("A1", size=14, color=HL).next_to(flechas[2].point_from_proportion(0.5), DOWN, buff=0.12),
        )
        self.play(LaggedStart(*[GrowArrow(f) for f in flechas], lag_ratio=0.08), FadeIn(etiquetas), run_time=0.7)
        a_db = VGroup(Arrow(r1.get_right(), base.get_left() + UP * 0.2, buff=0.08, color=C_COL, stroke_width=2.5,
                            tip_length=0.14),
                      Arrow(r2.get_right(), base.get_left() + DOWN * 0.2, buff=0.08, color=C_COL, stroke_width=2.5,
                            tip_length=0.14))
        self.play(Create(a_db), run_time=0.5)
        lineas = VGroup(
            M("solicitud A1 · COMPLETADA", size=15, color=OK),
            M("sobre S · ABIERTO", size=15, color=FG),
            M("+5 copias, una sola vez", size=15, color=C_COL),
            M("outbox: SobreAbierto ×1", size=15, color=C_KAF),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.14)
        lineas.move_to(filas_db).shift(DOWN * 0.15)
        self.play(FadeIn(filas_db), LaggedStart(*[FadeIn(x) for x in lineas], lag_ratio=0.2), run_time=1.0)
        resp = VGroup(*[chip(t_, OK, size=14, font=SANS) for t_ in ["201 contenido", "200 mismo contenido", "200 mismo contenido"]])
        resp.arrange(DOWN, buff=0.1, aligned_edge=LEFT).next_to(cli, DOWN, buff=0.3).align_to(cli, LEFT)
        self.play(LaggedStart(*[FadeIn(r_, shift=LEFT * 0.1) for r_ in resp], lag_ratio=0.15), run_time=0.7)
        nota = MK(f"Gana una transacción; las otras encuentran la solicitud {b('A1')} y devuelven su resultado.\n"
                  f"{b('Ninguna clave vive en memoria')}: cualquier réplica reconoce el reintento.", size=18, color=MUTED)
        ajustar(nota, 13)
        nota.to_edge(DOWN, buff=0.75)
        self.play(FadeIn(nota), run_time=0.4)
        self.pie("IT-09 (tres en paralelo) · IT-08 · ADR-0006")

    # ------------------------------------------------------------------
    def api_tabla(self):
        self.diapo(
            "Dónde se guarda la clave, con qué alcance y por cuánto tiempo. No hay un almacén de claves aparte: la "
            "clave es el propio recurso, guardado en la misma transacción que el efecto."
        )
        self.despejar()
        self.titular("La clave: dónde, con qué alcance y cuánto tiempo", "API pública · ADR-0006")
        filas = [
            ["", "Decisión"],
            ["Clave", "identidad del intento: un UUID que genera el cliente, en la ruta del recurso"],
            ["Dónde vive", f"es el propio recurso: {b('Solicitud de apertura, Publicación, Operación, Canje')}\nen la misma transacción que el efecto"],
            ["Alcance", "ligada a la cuenta del solicitante; la misma clave con otros parámetros → 422"],
            ["Si sigue en curso", "devuelve ese estado (202); nunca inicia otro intento"],
            ["Retención", "rechazos de apertura y publicación: 7 días · el resto: toda la edición"],
            ["Al expirar", "un rechazo viejo deja de reconocerse; un éxito nunca expira:\nel sobre ya está abierto y la operación, terminada"],
            ["Consulta", "GET con la misma identidad: el resultado real, sin repetir efectos (RF-22)"],
        ]
        tb = tabla(filas, [3.0, 10.0], size=19, pad=0.13, colores=[C_RET, FG])
        tb.next_to(self._titulo, DOWN, buff=0.4).set_x(0)
        self.play(LaggedStart(*[FadeIn(f, shift=UP * 0.05) for f in tb], lag_ratio=0.1), run_time=1.6)
        alt = MK(f"Descartado: {b('Idempotency-Key en el gateway con Valkey')} — el registro y el efecto no comparten "
                 "transacción, y no resuelve la consulta posterior.", size=17, color=MUTED)
        ajustar(alt, 13)
        alt.to_edge(DOWN, buff=0.75)
        self.play(FadeIn(alt), run_time=0.4)
        self.pie("ADR-0006 · docs/arquitectura.md §6 (Idempotencia) · §7 (retención)")

    # ------------------------------------------------------------------
    def consumidores(self):
        self.diapo(
            "En los consumidores: inbox transaccional. Insertar el id del evento con restricción única va en la "
            "misma transacción que el efecto; el offset se confirma después del commit. Un duplicado choca contra "
            "el inbox y no hace nada."
        )
        self.despejar()
        self.titular("El mismo evento dos veces", "Escenario 8 · inbox en la misma transacción que el efecto")
        kaf = caja("Kafka", C_KAF, w=1.6, h=0.8, size=20, font=SANS).move_to(np.array([-5.8, 1.0, 0]))
        cons = servicio("retos-y-promociones", w=3.4, h=0.8, size=17).move_to(np.array([-1.7, 1.0, 0]))
        reto = panel(3.7, 1.5, color=C_RET, titulo="reto «abrir 3 sobres» de B", color_titulo=C_RET, size=14)
        reto.move_to(np.array([4.7, 1.0, 0]))
        prog = VGroup(T("progreso", size=18, color=MUTED), numero(0, size=36, color=FG),
                      T("/ 3", size=22, color=MUTED)).arrange(RIGHT, buff=0.15).move_to(reto).shift(DOWN * 0.15)
        self.play(FadeIn(kaf), FadeIn(cons), FadeIn(reto), FadeIn(prog), run_time=0.6)
        tx = panel(6.6, 1.9, color=GRID, titulo="transacción del consumidor", size=13).move_to(np.array([-1.0, -1.15, 0]))
        self.play(FadeIn(tx), run_time=0.3)

        def entrega(ev_id: str, accion: str, inbox_ok: bool, contrib_ok: bool, nota: str):
            ev = chip(f"SobreAbierto · id {ev_id} · sobre {accion}", C_KAF, size=13)
            ev.move_to(kaf)
            self.play(ev.animate.move_to(cons.get_top() + UP * 0.35), run_time=0.6)
            l1 = M(f"INSERT inbox ({ev_id})", size=15, color=OK if inbox_ok else BAD)
            l2 = M(f"INSERT contribucion (reto, B, sobre {accion})", size=15,
                   color=(OK if contrib_ok else BAD) if inbox_ok else DIM)
            l3 = M("COMMIT → confirmar offset", size=15, color=FG)
            g = VGroup(l1, l2, l3).arrange(DOWN, aligned_edge=LEFT, buff=0.1).move_to(tx).shift(DOWN * 0.12)
            marcas = VGroup(
                (tilde(s=0.2) if inbox_ok else cruz(s=0.2)).next_to(l1, RIGHT, buff=0.15),
            )
            if inbox_ok:
                marcas.add((tilde(s=0.2) if contrib_ok else cruz(s=0.2)).next_to(l2, RIGHT, buff=0.15))
            n = T(nota, size=15, color=MUTED).next_to(tx, RIGHT, buff=0.25)
            ajustar(n, 3.6)
            self.play(FadeIn(g), run_time=0.4)
            self.play(LaggedStart(*[Create(m) for m in marcas], lag_ratio=0.3), FadeIn(n), run_time=0.6)
            return VGroup(ev, g, marcas, n)

        e1 = entrega("e-42", "S1", True, True, "primera vez: suma")
        self.play(ChangeDecimalToValue(prog[1], 1), run_time=0.5)
        self.diapo("Kafka vuelve a entregar el mismo evento: el inbox lo rechaza y la transacción no cambia nada.")
        self.play(FadeOut(e1), run_time=0.3)
        e2 = entrega("e-42", "S1", False, False, "mismo id: el inbox\nlo descarta")
        self.play(Indicate(prog[1], color=OK), run_time=0.5)
        self.diapo(
            "Y si el mismo hecho llega con otro id de evento, como fuerza el duplicador de staging (IT-30), la "
            "clave de negocio lo frena: una contribución por acción. El progreso sigue en 1."
        )
        self.play(FadeOut(e2), run_time=0.3)
        e3 = entrega("e-77", "S1", True, False, "otro id, mismo hecho:\nla contribución por\nacción ya existe")
        self.play(Indicate(prog[1], color=OK), run_time=0.5)
        nota = MK(f"El inbox se guarda {b('14 días')}, más que los {b('7 días')} de retención del tópico: "
                  "ninguna clave se purga mientras el mensaje pueda volver.", size=17, color=MUTED)
        ajustar(nota, 13)
        nota.to_edge(DOWN, buff=0.7)
        self.play(FadeIn(nota), run_time=0.4)
        self.pie("IT-30 · ADR-0006 (inbox y clave de negocio) · ADR-0057 (duplicador de staging)")

    # ------------------------------------------------------------------
    def orden(self):
        self.diapo(
            "Fuera de orden. La clave de partición, el coleccionista o la oferta, garantiza el orden de registro "
            "dentro de su tópico, y nada más: ni entre tópicos ni entre productores. Por eso cada consumidor se "
            "protege solo."
        )
        self.despejar()
        self.titular("Eventos fuera de orden", "Escenario 9 · la clave de partición ordena poco; el consumidor se protege")
        part = RoundedRectangle(width=8.2, height=0.9, corner_radius=0.12, stroke_color=C_KAF, stroke_width=2,
                                fill_color=C_KAF, fill_opacity=0.05).move_to(np.array([-1.9, 1.3, 0]))
        pt = T("partición de B en coleccion-y-sobres.eventos", size=14, color=C_KAF).next_to(part, UP, buff=0.06)
        pt.align_to(part, LEFT)
        evs = VGroup(*[chip(f"ColeccionActualizada · álbum v{v}", C_COL, size=13) for v in (6, 8)])
        evs.arrange(RIGHT, buff=0.3).move_to(part)
        proy = panel(3.9, 1.5, color=C_PAN, titulo="panorama: foto proyectada", color_titulo=C_PAN, size=14)
        proy.move_to(np.array([4.75, 1.1, 0]))
        vtxt = VGroup(T("álbum v", size=22, color=FG), numero(5, size=34, color=FG)).arrange(RIGHT, buff=0.08)
        vtxt.move_to(proy).shift(DOWN * 0.15)
        self.play(FadeIn(part), FadeIn(pt), FadeIn(evs), FadeIn(proy), FadeIn(vtxt), run_time=0.7)
        for e, v in zip(evs, (6, 8)):
            self.play(e.animate.move_to(proy.get_left() + LEFT * 0.3).scale(0.7).set_opacity(0), run_time=0.6)
            self.play(ChangeDecimalToValue(vtxt[1], v), run_time=0.3)
        tarde = chip("ColeccionActualizada · álbum v7 · llega tarde", BAD, size=13).move_to(part)
        self.play(FadeIn(tarde), run_time=0.3)
        self.play(tarde.animate.scale(0.9).next_to(proy, DOWN, buff=0.2).align_to(proy, RIGHT), run_time=0.6)
        desc = T("7 < 8: se descarta", size=16, color=BAD).next_to(tarde, DOWN, buff=0.1).align_to(tarde, RIGHT)
        self.play(FadeIn(desc), Indicate(vtxt, color=OK), run_time=0.6)
        reglas = viñetas([
            f"{b('panorama')}: descarta una foto del álbum más vieja que la proyectada; un {mono('OfertaCerrada')} es terminal.",
            f"{b('retos')}: el progreso cuenta contribuciones distintas por acción: no depende del orden.",
            f"{b('colección')}: acredita una vez por otorgamiento y crea el álbum una vez por cuenta.",
            f"{b('Las cantidades nunca viajan en eventos')}: quien necesita el valor vigente lo pide por gRPC.",
        ], size=18, buff=0.2)
        reglas.to_edge(DOWN, buff=0.7).to_edge(LEFT, buff=0.6)
        self.play(LaggedStart(*[FadeIn(r_) for r_ in reglas], lag_ratio=0.15), run_time=1.0)
        self.pie("ADR-0004 (un tópico por contexto, clave = entidad cuyo orden importa) · IT-30 · QA-05")

    # ------------------------------------------------------------------
    def outbox(self):
        self.diapo(
            "Qué pasa si se publica el evento y falla la base, o al revés. Con outbox transaccional no puede pasar: "
            "el cambio y el evento se confirman juntos. El relay publica después del commit y marca cuando Kafka "
            "confirma."
        )
        self.despejar()
        self.titular("Outbox: el estado y el evento, en la misma transacción", "Publicación confiable · ADR-0007")
        tx = panel(4.9, 2.4, color=C_COL, titulo="una transacción de colección", color_titulo=C_COL, size=14)
        tx.move_to(np.array([-4.45, 0.6, 0]))
        sql = VGroup(M("BEGIN", size=16, color=MUTED), M("acreditar copias, abrir el sobre", size=16),
                     M("INSERT outbox (SobreAbierto, …)", size=16, color=C_KAF), M("COMMIT", size=16, color=OK))
        sql.arrange(DOWN, aligned_edge=LEFT, buff=0.12).move_to(tx).shift(DOWN * 0.15)
        self.play(FadeIn(tx), LaggedStart(*[FadeIn(x) for x in sql], lag_ratio=0.25), run_time=1.0)
        relay = caja("relay · una instancia por lease", C_COL, w=3.0, h=0.7, size=15, font=SANS)
        relay.move_to(np.array([0.95, 0.6, 0]))
        kaf = caja("Kafka", C_KAF, w=1.7, h=0.8, size=20, font=SANS).move_to(np.array([5.4, 0.6, 0]))
        f1 = Arrow(tx.get_right(), relay.get_left(), buff=0.1, color=MUTED, stroke_width=2.5, tip_length=0.15)
        f2 = Arrow(relay.get_right(), kaf.get_left(), buff=0.1, color=C_KAF, stroke_width=2.5, tip_length=0.15)
        l1 = T("lee pendientes", size=13, color=MUTED).next_to(f1, UP, buff=0.06)
        l2 = T("publica · acks=all", size=13, color=C_KAF).next_to(f2, UP, buff=0.06)
        self.play(FadeIn(relay), GrowArrow(f1), FadeIn(l1), run_time=0.6)
        self.play(GrowArrow(f2), FadeIn(kaf), FadeIn(l2), run_time=0.6)
        marca = T("Kafka confirma → marcar publicado", size=14, color=OK).next_to(relay, DOWN, buff=0.15)
        self.play(FadeIn(marca), run_time=0.4)
        casos = [
            ["Falla…", "Qué pasa"],
            ["la base, antes del COMMIT", "no hay cambio ni evento: nada que reparar"],
            ["Kafka, después del COMMIT", "el evento espera en el outbox hasta que vuelva"],
            ["el relay, entre publicar y marcar", "se vuelve a publicar: lo descarta el inbox (at-least-once)"],
            ["el relay entero", "vence el lease y otra réplica lo toma"],
        ]
        tbl = tabla(casos, [4.6, 7.6], size=18, pad=0.11, colores=[FG, MUTED])
        tbl.to_edge(DOWN, buff=0.7)
        self.play(LaggedStart(*[FadeIn(f) for f in tbl], lag_ratio=0.12), run_time=1.0)
        self.pie("ADR-0007 · descartados: publicar tras el commit y reconciliar, CDC con Debezium")

    # ------------------------------------------------------------------
    def concurrencia(self):
        self.diapo(
            "Concurrencia: tres carreras, tres mecanismos de la base. Ninguno depende de la memoria de una "
            "instancia: dos réplicas compiten igual. Restricción única, escritura condicional y, para el código, "
            "un UPDATE condicional con savepoint."
        )
        self.despejar()
        self.titular("Concurrencia: decide la base, no la memoria", "Escenarios 11, 4 y 15")
        datos = [
            ("Dos aceptaciones, misma oferta", "esc. 11", C_INT,
             "INSERT reserva (copia, op)\n-- copia_id PRIMARY KEY", "una aparta; la otra\nviola la clave → LIBERANDO"),
            ("Dos ofertas, misma copia", "esc. 4", C_INT,
             "INSERT reserva (copia, op)\n-- la misma restricción", "la oferta perdedora sigue\nactiva; no se cierra"),
            ("Último uso de un código", "esc. 15", C_RET,
             "UPDATE codigo_promocional\n SET usos_restantes = … − 1\n WHERE usos_restantes > 0",
             "1 fila: canje aceptado\n0 filas: ROLLBACK TO SAVEPOINT\n→ rechazado sin consumir cupo"),
        ]
        cols = VGroup()
        for titulo, esc, color, sql, res in datos:
            p = panel(4.25, 4.6, color=color, fill=0.03)
            t = T(titulo, size=18, weight=BOLD, color=FG)
            e = T(esc, size=15, color=color)
            s_ = M(sql, size=14, color=FG)
            ajustar(s_, 3.9)
            # carrera
            pista = VGroup()
            d1 = Dot(radius=0.11, color=OK)
            d2 = Dot(radius=0.11, color=BAD)
            meta = Rectangle(width=0.12, height=0.7, stroke_width=0, fill_color=color, fill_opacity=0.9)
            linea1 = Line(LEFT * 1.6, RIGHT * 1.3, stroke_color=DIM).shift(UP * 0.18)
            linea2 = Line(LEFT * 1.6, RIGHT * 1.3, stroke_color=DIM).shift(DOWN * 0.18)
            meta.move_to(RIGHT * 1.45)
            d1.move_to(linea1.get_start())
            d2.move_to(linea2.get_start())
            pista.add(linea1, linea2, meta, d1, d2)
            r_ = T(res, size=15, color=MUTED, line_spacing=0.85)
            ajustar(r_, 3.9)
            # misma altura para cada parte en las tres tarjetas, aunque el SQL ocupe más líneas
            cab = VGroup(t, e).arrange(DOWN, buff=0.08, aligned_edge=LEFT)
            cab.align_to(p, UP).align_to(p, LEFT).shift(DOWN * 0.3 + RIGHT * 0.25)
            s_.next_to(cab, DOWN, buff=0.3).align_to(cab, LEFT)
            pista.move_to(p.get_top() + DOWN * 2.55).set_x(p.get_x())
            r_.next_to(pista, DOWN, buff=0.35).align_to(cab, LEFT)
            g = VGroup(cab, s_, pista, r_)
            cols.add(VGroup(p, g))
        cols.arrange(RIGHT, buff=0.25).next_to(self._titulo, DOWN, buff=0.4).set_x(0)
        self.play(LaggedStart(*[FadeIn(c_[0]) for c_ in cols], lag_ratio=0.1),
                  LaggedStart(*[FadeIn(c_[1][0]) for c_ in cols], lag_ratio=0.1), run_time=0.8)
        self.play(LaggedStart(*[FadeIn(c_[1][1]) for c_ in cols], lag_ratio=0.1), run_time=0.6)
        self.play(*[FadeIn(c_[1][2]) for c_ in cols], run_time=0.4)
        anims = []
        for c_ in cols:
            pista = c_[1][2]
            d1, d2, meta = pista[3], pista[4], pista[2]
            anims.append(d1.animate.move_to(np.array([meta.get_left()[0] - 0.12, d1.get_y(), 0])))
            anims.append(d2.animate.move_to(np.array([meta.get_left()[0] - 0.45, d2.get_y(), 0])))
        self.play(*anims, run_time=1.0, rate_func=rush_into)
        xs = [cruz(s=0.22).next_to(c_[1][2][4], RIGHT, buff=0.05) for c_ in cols]
        self.play(*[Create(x) for x in xs], run_time=0.4)
        self.play(LaggedStart(*[FadeIn(c_[1][3]) for c_ in cols], lag_ratio=0.1), run_time=0.7)
        self.pie("ADR-0008 (restricciones y escrituras condicionales; descartado SELECT FOR UPDATE) · IT-22 · IT-23 · IT-33")

    # ------------------------------------------------------------------
    def fuerte_eventual(self):
        self.diapo(
            "Fuerte frente a eventual, dato por dato. Escenario 10: tras abrir un sobre, la colección es correcta "
            "en la misma respuesta; el porcentaje y los retos llegan después, por eventos. El porcentaje puede ser "
            "eventual porque no decide nada: las cantidades sí, deciden ofrecibilidad y reservas."
        )
        self.despejar()
        self.titular("Fuerte frente a eventual", "Escenario 10 · qué se ve al instante y qué converge después")
        t0 = chip("t = 0 · abre un sobre", FG, size=16, font=SANS).move_to(np.array([-4.8, 1.55, 0]))
        colc = panel(4.3, 1.5, color=OK, titulo="GET /v1/coleccion · fuerte", color_titulo=OK, size=14)
        colc.move_to(np.array([-4.3, 0.0, 0]))
        pan = panel(4.3, 1.5, color=WARN, titulo="GET /v1/resumen · porcentaje eventual", color_titulo=WARN, size=14)
        pan.move_to(np.array([1.0, 0.0, 0]))
        cv = VGroup(T("poseídas", size=18, color=MUTED), numero(12, size=32, color=FG)).arrange(RIGHT, buff=0.2)
        cv.move_to(colc).shift(DOWN * 0.15)
        pv = VGroup(numero(9, size=32, color=FG), T("% del álbum", size=18, color=MUTED)).arrange(RIGHT, buff=0.12)
        pv.move_to(pan).shift(DOWN * 0.15)
        reloj = VGroup(T("atraso", size=16, color=MUTED), numero(0, size=28, color=WARN, decimales=1),
                       T("s", size=16, color=MUTED)).arrange(RIGHT, buff=0.1).next_to(pan, RIGHT, buff=0.4)
        self.play(FadeIn(t0), FadeIn(colc), FadeIn(pan), FadeIn(cv), FadeIn(pv), FadeIn(reloj), run_time=0.6)
        self.play(ChangeDecimalToValue(cv[1], 17), Flash(colc, color=OK), run_time=0.6)
        self.play(ChangeDecimalToValue(reloj[1], 1.8), run_time=1.0, rate_func=linear)
        self.play(ChangeDecimalToValue(pv[0], 11), Flash(pan, color=WARN), run_time=0.6)
        filas = [
            ["Dato", "Consistencia", "Mecanismo"],
            ["cantidades, reservas, sobre abierto", col("fuerte", OK), "transacción local del dueño; CAS por versión"],
            ["resultado de oferta e intercambio", col("fuerte", OK), "escritura condicional en la Oferta; saga con no retorno"],
            ["cupo de un código", col("fuerte", OK), "UPDATE condicional en la transacción del canje"],
            ["porcentaje, retos, rankings, actividad", col("eventual ≤ 5 s", WARN), "eventos con inbox; descarte por versión"],
        ]
        tb = tabla(filas, [4.8, 2.4, 6.0], size=18, pad=0.1, colores=[FG, None, MUTED])
        tb.to_edge(DOWN, buff=0.7)
        self.play(LaggedStart(*[FadeIn(f) for f in tb], lag_ratio=0.1), run_time=1.0)
        self.pie("IT-06 · QA-11 (≤ 5 s normal, ≤ 60 s pico) · docs/arquitectura.md §6.1")

    # ------------------------------------------------------------------
    def cue_demo(self):
        filas = [
            ["Paso", "Escenario", "Qué tiene que verse"],
            ["2", "1, 2 y 13 · abrir sobre", "tres aperturas en paralelo con la misma clave: mismo contenido, copias una vez;\nabrir uno ajeno o ya abierto se rechaza sin acreditar"],
            ["5", "11 y 4 · concurrencia", "dos aceptaciones simultáneas: un ganador, un rechazo, sin reservas"],
            ["9", "10, 8 y 9 · eventual", "colección inmediata, porcentaje después; retos con eventos duplicados y desordenados"],
            ["10", "15 · código promocional", "doble canje del último uso: uno aceptado, otro CODIGO_SIN_CUPO"],
        ]
        self.demo("Idempotencia y concurrencia: repetir no cambia nada.", filas, [1.0, 3.8, 8.6],
                  "staging · AKS · cuentas a y b precargadas",
                  nota="Los eventos duplicados los fuerza el duplicador de staging con la marca it-duplicar. (ADR-0057). "
                       "Plan B: IT-08 a IT-11, IT-13, IT-14, IT-22, IT-23, IT-30 e IT-33 del último pipeline.",
                  notas="Cambiar a la terminal. Seguir guion.md, bloque Idempotencia.")
