import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from manim import *  # noqa: E402,F403

from estilo import *  # noqa: E402,F403

C_JAE = "#60D0E4"  # Jaeger


class Cascada:
    """Una cascada de spans al estilo de Jaeger: nombre a la izquierda, barra en el tiempo a la derecha."""

    def __init__(self, x_nombres: float = -6.6, x0: float = -1.2, x1: float = 6.6, y0: float = 1.75,
                 alto: float = 0.34, size: float = 14):
        self.xn, self.x0, self.x1, self.y, self.alto, self.size = x_nombres, x0, x1, y0, alto, size
        self.filas: list[VGroup] = []

    def fila(self, servicio_: str, nombre: str, desde: float, hasta: float, nivel: int = 0, color=None,
             error: bool = False, tipo: str | None = None) -> VGroup:
        color = color or SERVICIOS.get(servicio_, C_GW)
        corto = {"coleccion-y-sobres": "colección", "panorama-del-coleccionista": "panorama",
                 "retos-y-promociones": "retos"}.get(servicio_, servicio_)
        y = self.y - len(self.filas) * self.alto
        n = VGroup(
            Rectangle(width=0.1, height=self.alto * 0.62, stroke_width=0, fill_color=color, fill_opacity=1),
            T(corto, size=self.size - 1, color=MUTED),
            M(nombre, size=self.size, color=BAD if error else FG),
        ).arrange(RIGHT, buff=0.12)
        if tipo:
            n.add(T(tipo, size=self.size - 3, color=C_KAF).next_to(n, RIGHT, buff=0.1))
        ajustar(n, self.x0 - self.xn - 0.25 - nivel * 0.22)
        n.move_to(np.array([self.xn + nivel * 0.22, y, 0]), aligned_edge=LEFT)
        ancho = max((hasta - desde) * (self.x1 - self.x0), 0.05)
        barra = Rectangle(width=ancho, height=self.alto * 0.55, stroke_width=0,
                          fill_color=BAD if error else color, fill_opacity=0.9)
        barra.move_to(np.array([self.x0 + desde * (self.x1 - self.x0), y, 0]), aligned_edge=LEFT)
        f = VGroup(n, barra)
        self.filas.append(f)
        return f

    def guias(self) -> VGroup:
        alto_total = len(self.filas) * self.alto
        g = VGroup()
        for i in range(5):
            x = self.x0 + i / 4 * (self.x1 - self.x0)
            g.add(Line(np.array([x, self.y + 0.3, 0]), np.array([x, self.y - alto_total + 0.1, 0]),
                       stroke_color=GRID, stroke_width=1))
        return g


class Observabilidad(Base):
    seccion = "Observabilidad"
    peso = "15 %"
    bloque = "observabilidad"
    color_seccion = C_JAE

    def construct(self):
        self.encabezado(animar=False)
        self.propagacion()
        self.trace_exitoso()
        self.trace_compensado()
        self.invariante()
        self.operador()
        self.cue_demo()

    # ------------------------------------------------------------------
    def propagacion(self):
        self.diapo(
            "Cómo viaja la correlación. El gateway toma el X-Correlation-Id del cliente, o lo genera, y abre el span raíz. Los servicios lo "
            "propagan por gRPC como metadata, y por Kafka dentro del CloudEvent, junto con el traceparent. Así un "
            "trace cruza llamadas síncronas y eventos."
        )
        self.titular("Un mismo hilo por HTTP, gRPC y Kafka", "OpenTelemetry en los seis servicios y en el gateway · Jaeger en el cluster")
        nodos = [
            ("cliente", FG, -6.15, 1.4),
            ("Envoy\ngateway", C_GW, -4.05, 1.6),
            ("intercambios", C_INT, -1.75, 2.0),
            ("coleccion-y-sobres", C_COL, 1.1, 2.6),
            ("Kafka", C_KAF, 3.65, 1.3),
            ("panorama\nretos", C_PAN, 5.75, 2.1),
        ]
        cajas = {}
        for nom, c, x, w in nodos:
            cj = caja(nom, c, w=w, h=0.9, size=16, font=SANS if nom in ("cliente", "Kafka") else MONO)
            cj.move_to(np.array([x, 1.25, 0]))
            cajas[nom] = cj
        self.play(LaggedStart(*[FadeIn(c) for c in cajas.values()], lag_ratio=0.08), run_time=0.8)
        tramos = [
            ("cliente", "Envoy\ngateway", "HTTPS", "genera X-Correlation-Id\nabre el span raíz"),
            ("Envoy\ngateway", "intercambios", "HTTP", "traceparent\nX-Correlation-Id"),
            ("intercambios", "coleccion-y-sobres", "gRPC", "metadata\ncorrelation-id · traceparent"),
            ("coleccion-y-sobres", "Kafka", "relay", "CloudEvent\ncorrelationid · traceparent"),
            ("Kafka", "panorama\nretos", "", "span CONSUMER\nhijo del PRODUCER"),
        ]
        flechas = VGroup()
        textos = VGroup()
        for a_, b_, prot, lleva in tramos:
            f = Arrow(cajas[a_].get_right(), cajas[b_].get_left(), buff=0.06, color=MUTED, stroke_width=2.5,
                      tip_length=0.14, max_tip_length_to_length_ratio=0.35)
            flechas.add(f)
            if prot:
                p = T(prot, size=12, color=MUTED).next_to(f, UP, buff=0.05)
                textos.add(p)
        self.play(LaggedStart(*[GrowArrow(f) for f in flechas], lag_ratio=0.15), FadeIn(textos), run_time=1.0)
        hilo = Line(np.array([-6.15, 0.45, 0]), np.array([5.75, 0.45, 0]), stroke_color=HL, stroke_width=4)
        hilo_t = M("app.correlation_id = it-demo.7c1e…", size=16, color=HL).next_to(hilo, DOWN, buff=0.12)
        self.play(Create(hilo), run_time=1.2)
        self.play(FadeIn(hilo_t), run_time=0.4)
        senales = viñetas([
            f"{b('Traces')}: cascada de spans HTTP, gRPC, PostgreSQL y Kafka; 100 % de muestreo, en memoria (3000 traces).",
            f"{b('Logs JSON')}: cada línea con {mono('service')}, {mono('traceId')}, {mono('spanId')} y {mono('correlationId')}.",
            f"{b('Eventos')}: el relay publica en un span {mono('PRODUCER')} y cada consumidor procesa en uno {mono('CONSUMER')}.",
            f"Cada span lleva su ambiente en {mono('deployment.environment.name')}: un Jaeger para los tres.",
        ], size=18, buff=0.2)
        senales.next_to(hilo_t, DOWN, buff=0.55).set_x(0)
        self.play(LaggedStart(*[FadeIn(s_, shift=UP * 0.06) for s_ in senales], lag_ratio=0.15), run_time=1.0)
        self.pie("ADR-0060 · descartados: solo logs con un script que una los kubectl logs, backend gestionado")

    # ------------------------------------------------------------------
    def trace_exitoso(self):
        self.diapo(
            "El trace de un intercambio exitoso, como lo muestra Jaeger. La aceptación corre la saga dentro de la "
            "solicitud: apartar los dos lotes, revalidar, decidir y transferir. Los eventos se publican después de "
            "la respuesta, desde el relay, y siguen en el mismo trace."
        )
        self.despejar()
        self.titular("Trace de un intercambio exitoso", "Escenario 3 · un solo trace, de la API a los consumidores")
        cz = Cascada(y0=1.85, x0=-0.75)
        filas = [
            cz.fila("envoy", "PUT /v1/ofertas/{id}/operaciones/{id}", 0.0, 0.46, color=C_GW),
            cz.fila("intercambios", "PUT /v1/ofertas/:ofertaId/operaciones/…", 0.01, 0.45, nivel=1),
            cz.fila("intercambios", "pg · aceptar (INSERT operacion)", 0.02, 0.06, nivel=2),
            cz.fila("coleccion-y-sobres", "ColeccionYSobres/ApartarLote", 0.07, 0.15, nivel=2),
            cz.fila("coleccion-y-sobres", "ColeccionYSobres/ApartarLote", 0.16, 0.24, nivel=2),
            cz.fila("coleccion-y-sobres", "ColeccionYSobres/Revalidar", 0.25, 0.3, nivel=2),
            cz.fila("intercambios", "pg · decidir (UPDATE oferta)", 0.31, 0.34, nivel=2),
            cz.fila("coleccion-y-sobres", "ColeccionYSobres/Transferir", 0.35, 0.44, nivel=2),
            cz.fila("coleccion-y-sobres", "send coleccion-y-sobres.eventos", 0.55, 0.6, nivel=3, tipo="PRODUCER"),
            cz.fila("panorama-del-coleccionista", "process coleccion-y-sobres.eventos", 0.63, 0.76, nivel=4, tipo="CONSUMER"),
            cz.fila("intercambios", "send intercambios.eventos", 0.57, 0.62, nivel=2, tipo="PRODUCER"),
            cz.fila("retos-y-promociones", "process intercambios.eventos", 0.66, 0.8, nivel=3, tipo="CONSUMER"),
        ]
        guias = cz.guias()
        eje = VGroup(*[T(t_, size=12, color=DIM).move_to(np.array([cz.x0 + i / 4 * (cz.x1 - cz.x0), cz.y + 0.42, 0]))
                       for i, t_ in enumerate(["0 ms", "60 ms", "120 ms", "180 ms", "240 ms"])])
        self.play(FadeIn(guias), FadeIn(eje), run_time=0.4)
        for f in filas:
            self.play(FadeIn(f[0]), GrowFromEdge(f[1], LEFT), run_time=0.22)
        resp = DashedLine(np.array([cz.x0 + 0.46 * (cz.x1 - cz.x0), cz.y + 0.25, 0]),
                          np.array([cz.x0 + 0.46 * (cz.x1 - cz.x0), filas[-1][1].get_y() - 0.2, 0]),
                          stroke_color=OK, dash_length=0.07)
        resp_t = T("201 al cliente", size=13, color=OK).next_to(resp, DOWN, buff=0.05)
        self.play(Create(resp), FadeIn(resp_t), run_time=0.5)
        attrs = VGroup(
            M("app.correlation_id = it-demo.7c1e…", size=14, color=HL),
            M("app.resultado = completada", size=14, color=OK),
            M("app.operacion_id · app.cuenta_id", size=14, color=MUTED),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.08)
        attrs_p = panel(attrs.width + 0.5, attrs.height + 0.45, color=GRID, titulo="atributos del span de entrada", size=12)
        attrs.move_to(attrs_p).shift(DOWN * 0.1)
        g = VGroup(attrs_p, attrs).to_edge(DOWN, buff=0.68).to_edge(LEFT, buff=0.6)
        self.play(FadeIn(g), run_time=0.5)
        self.pie("ADR-0060 · tiempos ilustrativos · el trace real se ve en Jaeger durante la demo")

    # ------------------------------------------------------------------
    def trace_compensado(self):
        self.diapo(
            "El fallo, que es lo que más se valora. El interceptor de staging corta Revalidar: intercambios "
            "reintenta tres veces, se rinde y responde 202 con la operación EN_CURSO. Nada se decidió."
        )
        self.despejar()
        self.titular("Trace de un intercambio fallido y compensado", "Escenario 5 · corte en Revalidar con it-cortar-revalidar.")
        cz = Cascada(y0=1.85, x0=-0.6)
        t1 = T("trace 1 · la aceptación", size=15, color=MUTED, weight=BOLD).move_to(np.array([-6.6, 2.15, 0]), aligned_edge=LEFT)
        filas = [
            cz.fila("envoy", "PUT …/operaciones/{id}", 0.0, 0.5, color=C_GW),
            cz.fila("intercambios", "PUT /v1/ofertas/:ofertaId/…", 0.01, 0.49, nivel=1),
            cz.fila("coleccion-y-sobres", "ApartarLote ×2", 0.03, 0.18, nivel=2),
            cz.fila("coleccion-y-sobres", "Revalidar · UNAVAILABLE", 0.2, 0.26, nivel=2, error=True),
            cz.fila("coleccion-y-sobres", "Revalidar · reintento 1", 0.28, 0.33, nivel=2, error=True),
            cz.fila("coleccion-y-sobres", "Revalidar · reintento 2", 0.36, 0.41, nivel=2, error=True),
            cz.fila("coleccion-y-sobres", "Revalidar · reintento 3", 0.43, 0.48, nivel=2, error=True),
        ]
        self.play(FadeIn(t1), run_time=0.3)
        for f in filas:
            self.play(FadeIn(f[0]), GrowFromEdge(f[1], LEFT), run_time=0.22)
        r202 = chip("202 · P EN_CURSO", WARN, size=13).next_to(filas[1][1], RIGHT, buff=0.15)
        self.play(FadeIn(r202), run_time=0.3)

        self.diapo(
            "Vence el plazo de 60 s y el recuperador retoma la operación en un trace propio, sin solicitud de origen. "
            "Ese trace lleva un span link al de la aceptación y la misma correlación, así una búsqueda por "
            "app.correlation_id muestra el fallo y su compensación juntos. Registra el evento compensación con su "
            "motivo, libera con origen recuperador y termina con app.resultado compensada."
        )
        cz2 = Cascada(y0=filas[-1][1].get_y() - 0.75, x0=-0.6)
        t2 = T("trace 2 · la retoma, ≥ 60 s después", size=15, color=MUTED, weight=BOLD)
        t2.move_to(np.array([-6.6, cz2.y + 0.32, 0]), aligned_edge=LEFT)
        filas2 = [
            cz2.fila("intercambios", "retomar operación", 0.0, 0.3, color=HL),
            cz2.fila("intercambios", "pg · EN_CURSO → LIBERANDO (CAS)", 0.02, 0.07, nivel=1),
            cz2.fila("coleccion-y-sobres", "Liberar · origen: recuperador", 0.09, 0.2, nivel=1),
            cz2.fila("intercambios", "send intercambios.eventos", 0.24, 0.29, nivel=1, tipo="PRODUCER"),
        ]
        self.play(FadeIn(t2), run_time=0.3)
        for f in filas2:
            self.play(FadeIn(f[0]), GrowFromEdge(f[1], LEFT), run_time=0.25)
        # span link
        x_l = cz.x0 - 0.12
        enlace = flecha(np.array([x_l, filas2[0][1].get_y(), 0]), np.array([x_l, filas[0][1].get_y(), 0]),
                        color=HL, punteada=True, grosor=2.5, punta=0.14, buff=0.0)
        enl_t = T("span link", size=13, color=HL).move_to(np.array([x_l + 0.12, (filas[-1][1].get_y() + cz2.y) / 2, 0]),
                                                           aligned_edge=LEFT)
        ev = VGroup(Dot(radius=0.07, color=BAD),
                    M("evento «compensación» · motivo PLAZO_VENCIDO", size=13, color=BAD)).arrange(RIGHT, buff=0.1)
        ev.next_to(filas2[0][1], RIGHT, buff=0.2)
        self.play(Create(enlace), FadeIn(enl_t), run_time=0.7)
        self.play(FadeIn(ev), run_time=0.4)
        attrs = VGroup(
            M("app.correlation_id = it-cortar-revalidar.4b2…   (la misma)", size=14, color=HL),
            M("app.resultado = compensada", size=14, color=WARN),
            M("operación P: NO_CONCRETADA · motivo PLAZO_VENCIDO", size=14, color=MUTED),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.08)
        attrs.to_corner(DR, buff=0.65)
        ajustar(attrs, 7.4)
        attrs.to_corner(DR, buff=0.65)
        self.play(FadeIn(attrs), run_time=0.5)
        self.pie("IT-24 · ADR-0060 (retoma con span link) · ADR-0048 (interceptor de fallas de staging)")

    # ------------------------------------------------------------------
    def invariante(self):
        self.diapo(
            "Recomendación explícita de la guía: un verificador del invariante de oro. Corre como quinta fase de la "
            "suite, cuando ya no corre nada más, después de fallas inyectadas, retomas, reintentos y eventos "
            "duplicados. Si encuentra una violación, el pipeline falla con la lista."
        )
        self.despejar()
        self.titular("El invariante de oro, verificado", "Ninguna copia se duplica, se pierde ni queda apartada para siempre")
        fases = VGroup(*[chip(t_, c, size=14, font=SANS) for t_, c in [
            ("1 · casos", C_INT), ("2 · fallas inyectadas", BAD), ("3 · panorama", C_PAN), ("4 · sola", MUTED),
            ("5 · invariante de oro", HL)]]).arrange(RIGHT, buff=0.18)
        fases.next_to(self._titulo, DOWN, buff=0.45).set_x(0)
        flechas = VGroup(*[Arrow(fases[i].get_right(), fases[i + 1].get_left(), buff=0.03, color=DIM,
                                 stroke_width=2, tip_length=0.1, max_tip_length_to_length_ratio=0.5)
                           for i in range(len(fases) - 1)])
        self.play(LaggedStart(*[FadeIn(f) for f in fases], lag_ratio=0.12), FadeIn(flechas), run_time=0.9)
        checks = [
            ("Cantidades", "ninguna negativa; poseídas = disponibles + apartadas;\ncoinciden con las copias listadas"),
            ("Una cuenta por copia", "cada copiaId aparece una sola vez entre las cuentas de la suite"),
            ("Nada apartado", "solo siguen apartadas las copias que la preparación dejó así a propósito"),
            ("Conservación", "cada copia revelada por un sobre sigue en alguna cuenta, con su figurita;\nlas demás coinciden con recompensas acreditadas"),
            ("Acreditaciones", "cada otorgamiento de sobres o copias quedó acreditado"),
        ]
        filas = VGroup()
        y = fases.get_bottom()[1] - 0.6
        for t_, d in checks:
            ok_ = tilde(s=0.26)
            n = T(t_, size=18, color=FG, weight=BOLD)
            dd = T(d, size=16, color=MUTED, line_spacing=0.85)
            ajustar(dd, 8.9)
            ok_.move_to(np.array([-5.9, y - 0.12, 0]))
            n.move_to(np.array([-5.55, y, 0]), aligned_edge=UL)
            dd.move_to(np.array([-2.4, y - 0.02, 0]), aligned_edge=UL)
            filas.add(VGroup(ok_, n, dd))
            y -= max(n.height, dd.height) + 0.32
        for f in filas:
            self.play(Create(f[0]), FadeIn(f[1]), FadeIn(f[2]), run_time=0.35)
        nota = MK(f"Reintenta 60 s, porque una acreditación o una compensación puede seguir en curso. "
                  f"Un tercero lo repite sin credenciales: {mono('node integration/local.mjs')}", size=17, color=MUTED)
        ajustar(nota, 13)
        nota.to_edge(DOWN, buff=0.75)
        self.play(FadeIn(nota), run_time=0.4)
        self.pie("ADR-0061 · casos/invariante.test.ts · RF-39")

    # ------------------------------------------------------------------
    def operador(self):
        self.diapo(
            "La vista del Operador: supervision-operativa no tiene base propia; consulta a intercambios y a "
            "colección en el momento y reobserva versiones para distinguir una transición en curso de una "
            "inconsistencia. Solo inspecciona: no libera ni cierra nada."
        )
        self.despejar()
        self.titular("La vista del Operador", "supervision-operativa · rol Operador · solo lectura")
        sup = servicio("supervision-operativa", w=3.4, h=0.8, size=17).move_to(np.array([-3.6, 0.9, 0]))
        i_ = servicio("intercambios", w=2.6, h=0.7, size=16).move_to(np.array([-5.4, -0.75, 0]))
        c_ = servicio("coleccion-y-sobres", w=2.9, h=0.7, size=16).move_to(np.array([-1.8, -0.75, 0]))
        fa = flecha_bordes(sup, i_, color=C_SUP, grosor=2.5)
        fb = flecha_bordes(sup, c_, color=C_SUP, grosor=2.5)
        lg = T("gRPC · consultas con versiones", size=13, color=MUTED).next_to(VGroup(i_, c_), DOWN, buff=0.15)
        self.play(FadeIn(sup), FadeIn(i_), FadeIn(c_), GrowArrow(fa), GrowArrow(fb), FadeIn(lg), run_time=0.8)
        eps = VGroup(
            M("GET /v1/supervision/ofertas-activas", size=16),
            M("GET /v1/supervision/reservas", size=16),
            M("GET /v1/supervision/inconsistencias", size=16),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.16)
        eps.move_to(np.array([3.4, 1.15, 0]))
        self.play(LaggedStart(*[FadeIn(e) for e in eps], lag_ratio=0.15), run_time=0.6)
        clas = VGroup(
            chip("TRANSICION_EN_CURSO", OK, size=14),
            chip("OPERACION_DETENIDA", WARN, size=14),
            chip("INCONSISTENCIA", BAD, size=14),
            chip("OBSERVACION_NO_CONCLUYENTE", MUTED, size=14),
        ).arrange_in_grid(rows=2, cols=2, buff=(0.2, 0.15), col_alignments="ll")
        clas_t = T("Clasificaciones", size=15, color=MUTED, weight=BOLD)
        g = VGroup(clas_t, clas).arrange(DOWN, aligned_edge=LEFT, buff=0.15).move_to(np.array([3.4, -0.55, 0]))
        self.play(FadeIn(g), run_time=0.6)
        v = viñetas([
            f"Encuentra, por ejemplo, la {b('reserva huérfana')} que siembra la preparación de staging (IT-36).",
            f"Una operación detenida no se arregla a mano: la resuelven {b('el recuperador y el plazo')} (RF-36).",
        ], size=18, buff=0.2)
        v.to_edge(DOWN, buff=0.75).set_x(0)
        self.play(LaggedStart(*[FadeIn(x) for x in v], lag_ratio=0.2), run_time=0.7)
        self.pie("RF-33 a RF-36 · ADR-0017 · ADR-0062 · IT-35 e IT-36")

    # ------------------------------------------------------------------
    def cue_demo(self):
        filas = [
            ["Paso", "Qué se muestra", "Dónde"],
            ["2", "trace de una apertura: gateway, colección, outbox, retos, panorama", "Jaeger · buscar por app.correlation_id"],
            ["4", "trace del intercambio exitoso", "Jaeger · misma búsqueda"],
            ["6", "trace del intercambio cortado y su retoma enlazada", "Jaeger · span link + evento compensación"],
            ["11", "vista del Operador: ofertas, reservas e inconsistencias", "GET /v1/supervision/… con la cuenta operador"],
            ["12", "invariante de oro en verde en el último pipeline, o corrido en vivo", "GitLab · fase invariante-staging"],
        ]
        self.demo("Observabilidad: seguir una operación de punta a punta, también cuando falla.",
                  filas, [1.0, 7.0, 5.2], "kubectl -n observabilidad port-forward svc/jaeger 16686:16686",
                  nota="Jaeger guarda en memoria hasta 3000 traces: correr la demo después de la suite, no antes. "
                       "Exportar los traces mostrados a docs/evidencias/ como respaldo.",
                  notas="Abrir Jaeger en localhost:16686. Seguir guion.md, bloque Observabilidad.")
