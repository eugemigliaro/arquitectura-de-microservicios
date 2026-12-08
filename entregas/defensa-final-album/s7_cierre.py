import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from manim import *  # noqa: E402,F403

from estilo import *  # noqa: E402,F403


class Cierre(Base):
    seccion = "Decisiones"
    color_seccion = HL

    def construct(self):
        self.encabezado(animar=False)
        self.decisiones()
        self.limites()
        self.cambios()
        self.conclusion()

    # ------------------------------------------------------------------
    def decisiones(self):
        self.diapo(
            "Las decisiones que más pesan, cada una con lo que descartamos y por qué. No es un ADR por ADR: es lo "
            "que defenderíamos si nos preguntan por qué no hicimos otra cosa."
        )
        self.titular("Decisiones")
        filas = [
            ["Tema", "Elegimos", "Descartamos", "Por qué"],
            ["Fronteras", "un servicio por contexto;\nsupervisión sin base", "unir intercambios y colección;\npartir colección y sobres", "un único dueño por dato; cada\nservicio con su ciclo de vida"],
            ["Comunicación", "híbrido: gRPC donde la\nrespuesta decide, eventos", "intercambio por el broker;\ntodo síncrono", "apartar decide el paso siguiente;\ntodo síncrono es dual write"],
            ["Broker", "Kafka, un tópico por\nproductor, clave = entidad", "RabbitMQ, NATS JetStream,\nValkey Streams", "fan-out por grupo, orden por\nclave y replay"],
            ["Coordinación", "saga orquestada con\npunto de no retorno", "coreografía; Temporal", "un dueño de la decisión;\nsin estado partido"],
            ["Idempotencia", "la clave es el recurso,\nen la misma transacción", "Idempotency-Key en el\ngateway con Valkey", "registro y efecto no\npueden separarse"],
            ["Publicación", "outbox y relay con lease", "CDC con Debezium; publicar\ny reconciliar; SKIP LOCKED", "sin piezas nuevas; conserva\nel orden por clave"],
            ["Datos", "PostgreSQL por servicio;\nrestricciones y CAS", "MongoDB; base compartida;\nSELECT FOR UPDATE", "ACID en varias tablas;\nla base arbitra las carreras"],
            ["Trazas", "OpenTelemetry y Jaeger\nen el cluster", "logs y un script;\nbackend gestionado", "cascada con el fallo y su\ncompensación, sin datos afuera"],
        ]
        tb = tabla(filas, [2.1, 3.7, 3.7, 3.9], size=16.5, pad=0.07,
                   colores=[HL, FG, MUTED, FG])
        tb.next_to(self._titulo, DOWN, buff=0.3).set_x(0)
        ajustar(tb, 13.4, 5.6)
        tb.next_to(self._titulo, DOWN, buff=0.3).set_x(0)
        self.play(FadeIn(tb[0]), LaggedStart(*[FadeIn(f, shift=UP * 0.05) for f in tb[1:]], lag_ratio=0.1),
                  run_time=1.8)

    # ------------------------------------------------------------------
    def limites(self):
        self.diapo(
            "Qué no escala y qué haríamos. Las réplicas son intercambiables porque nada de negocio vive en memoria. "
            "Lo que no escala por réplicas es deliberado: los procesos con lease y la base de colección, que "
            "sostiene la transferencia atómica. Y decimos qué no alcanza hoy."
        )
        self.despejar()
        self.titular("Límites")
        cols = [
            ("Escala con réplicas", OK, [
                "Sin estado de negocio en\nmemoria: réplicas iguales.",
                "Lecturas en panorama,\nseparadas de la escritura.",
                "Kafka: 12 particiones,\nhasta 12 consumidores.",
            ]),
            ("No escala con réplicas", WARN, [
                "Relay, recuperador y\nvencimiento: uno por lease.",
                "PostgreSQL de colección:\ncrece en vertical.",
                "Partirla rompería la\ntransferencia atómica.",
            ]),
            ("No alcanza hoy", BAD, [
                "0,5 CPU por servicio; el pico\npide ~5 réplicas de colección.",
                "Sin alta disponibilidad\nni autoscaling.",
                "Código viral: sub-cupos\nsin implementar.",
            ]),
        ]
        paneles = VGroup()
        for titulo, color, items in cols:
            p = panel(4.3, 4.2, color=color, fill=0.03)
            t = T(titulo, size=20, color=color, weight=BOLD)
            v = VGroup(*[T(x, size=19, color=FG, line_spacing=0.9) for x in items]).arrange(DOWN, aligned_edge=LEFT, buff=0.36)
            ajustar(v, 3.9)
            g = VGroup(t, v).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
            g.move_to(p).align_to(p, UP).shift(DOWN * 0.25)
            g.align_to(p, LEFT).shift(RIGHT * 0.22)
            paneles.add(VGroup(p, g))
        paneles.arrange(RIGHT, buff=0.22).next_to(self._titulo, DOWN, buff=0.4).set_x(0)
        for pn in paneles:
            self.play(FadeIn(pn[0]), FadeIn(pn[1][0]),
                      LaggedStart(*[FadeIn(x, shift=UP * 0.05) for x in pn[1][1]], lag_ratio=0.15), run_time=0.9)
        deuda = MK(f"{col('Deuda conocida', WARN)}: purga de outbox e inbox {b('sin implementar')} · "
                   "límite de tasa global, no por cuenta · traces en memoria", size=18, color=MUTED)
        ajustar(deuda, 13)
        deuda.to_edge(DOWN, buff=0.72)
        self.play(FadeIn(deuda), run_time=0.4)

    # ------------------------------------------------------------------
    def cambios(self):
        self.diapo(
            "Qué cambió desde la Entrega 1 y por qué: el diseño se corrigió al implementarlo, y cada cambio quedó "
            "registrado con su ADR. Lo más importante: los dos estados intermedios de la operación."
        )
        self.despejar()
        self.titular("Qué cambió al implementar")
        filas = [
            ["", "Antes", "Ahora"],
            ["Operación", "en curso, completada,\nno concretada", "+ CONFIRMANDO y LIBERANDO:\ndecisiones que solo avanzan"],
            ["Reservas", "CopiaApartada y CopiaLiberada\ncomo eventos", "la respuesta síncrona del\ncomando; no se publican"],
            ["Comandos tardíos", "—", "registro local por operación:\nACTIVA, LIBERADA, TRANSFERIDA"],
            ["Incorporación", "Acceso coordinaba la creación\ndel álbum y los sobres", "colección reacciona a un evento\ny la crea una vez por cuenta"],
            ["Rankings", "Valkey con sorted sets\ny cache del resumen", "solo PostgreSQL,\ncon un índice"],
            ["Prod", "la rama main", "rama prod escrita solo por la\npromoción aprobada"],
            ["Evidencia", "logs de texto", "traces OpenTelemetry y verificador\ndel invariante de oro"],
        ]
        tb = tabla(filas, [3.0, 4.6, 5.2], size=17, pad=0.08, colores=[HL, MUTED, FG])
        tb.next_to(self._titulo, DOWN, buff=0.32).set_x(0)
        ajustar(tb, 13.4, 5.5)
        tb.next_to(self._titulo, DOWN, buff=0.32).set_x(0)
        self.play(FadeIn(tb[0]), run_time=0.3)
        for f in tb[1:]:
            self.play(FadeIn(f, shift=RIGHT * 0.08), run_time=0.3)

    # ------------------------------------------------------------------
    def conclusion(self):
        self.diapo(
            "Cierre: las tres ideas del principio, ahora con su evidencia. Cada una se vio en una demo y está "
            "verificada por la suite de staging. Y pasamos a preguntas."
        )
        self.despejar()
        self.titular("Conclusión")
        ideas = [
            ("1", "Un único dueño\npor dato", "seis bases,\nninguna compartida", C_COL),
            ("2", "Reserva →\nconfirmación →\ncompensación", "saga con punto de no retorno\ny recuperador", C_INT),
            ("3", "Todo es\nidempotente", "API, comandos\ny consumidores", C_RET),
        ]
        cols = VGroup()
        for num, cab, cpo, color in ideas:
            n = T(num, size=50, color=color, weight=BOLD)
            h = T(cab, size=27, weight="SEMIBOLD", line_spacing=0.9)
            c = T(cpo, size=20, color=MUTED, line_spacing=0.9)
            cols.add(VGroup(n, h, c).arrange(DOWN, aligned_edge=LEFT, buff=0.22))
        # la misma escala en las tres columnas, para que los tamaños de letra coincidan
        escala = min(1.0, *[3.7 / g.width for g in cols])
        for g in cols:
            g.scale(escala)
        cols.arrange(RIGHT, buff=0.8, aligned_edge=UP).next_to(self._titulo, DOWN, buff=0.6).set_x(0)
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.15) for c in cols], lag_ratio=0.25), run_time=1.3)
        oro = MK(f"Una copia {b('nunca se pierde, no se duplica y no queda apartada para siempre')}:\n"
                 f"lo comprueba el invariante de oro en cada corrida.", size=22, color=FG)
        oro.next_to(cols, DOWN, buff=0.6).set_x(0)
        marco = SurroundingRectangle(oro, color=HL, buff=0.2, corner_radius=0.1, stroke_width=2)
        self.play(FadeIn(oro), Create(marco), run_time=0.8)
        self.diapo("Pasamos a preguntas. Después de esta diapositiva está el respaldo, una por tema (mapa en guion.md).")
        self._enc = None  # la última diapositiva va sin encabezado
        self.despejar(titulo=False)
        q = TB("Gracias", size=64, color=FG)
        sub = T(INTEGRANTES, size=20, color=MUTED).next_to(q, DOWN, buff=0.4)
        VGroup(q, sub).move_to(ORIGIN + DOWN * 0.1)
        self.play(FadeIn(q, scale=0.9), FadeIn(sub), run_time=0.8)
