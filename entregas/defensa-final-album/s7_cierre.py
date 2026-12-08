import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from manim import *  # noqa: E402,F403

from estilo import *  # noqa: E402,F403


class Cierre(Base):
    seccion = "Decisiones y cierre"
    peso = "10 %"
    bloque = "cierre"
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
        self.titular("Decisiones y alternativas descartadas", "Cada una con su ADR en docs/adr/")
        filas = [
            ["Tema", "Elegimos", "Descartamos", "Por qué"],
            ["Fronteras · 0001", "un servicio por contexto;\nsupervisión sin base", "unir intercambios y colección;\npartir colección y sobres", "un único dueño por dato; cada\nservicio con su ciclo de vida"],
            ["Comunicación · 0002", "híbrido: gRPC donde la\nrespuesta decide, eventos", "intercambio por el broker;\ntodo síncrono", "apartar decide el paso siguiente;\ntodo síncrono es dual write"],
            ["Broker · 0004", "Kafka, un tópico por\nproductor, clave = entidad", "RabbitMQ, NATS JetStream,\nValkey Streams", "fan-out por grupo, orden por\nclave y replay"],
            ["Coordinación · 0005", "saga orquestada con\npunto de no retorno", "coreografía; Temporal", "un dueño de la decisión;\nsin estado partido"],
            ["Idempotencia · 0006", "la clave es el recurso,\nen la misma transacción", "Idempotency-Key en el\ngateway con Valkey", "registro y efecto no\npueden separarse"],
            ["Publicación · 0007", "outbox y relay con lease", "CDC con Debezium; publicar\ny reconciliar; SKIP LOCKED", "sin piezas nuevas; conserva\nel orden por clave"],
            ["Datos · 0008", "PostgreSQL por servicio;\nrestricciones y CAS", "MongoDB; base compartida;\nSELECT FOR UPDATE", "ACID en varias tablas;\nla base arbitra las carreras"],
            ["Trazas · 0060", "OpenTelemetry y Jaeger\nen el cluster", "logs y un script;\nbackend gestionado", "cascada con el fallo y su\ncompensación, sin datos afuera"],
        ]
        tb = tabla(filas, [2.9, 3.5, 3.5, 3.6], size=15.5, pad=0.07,
                   colores=[HL, FG, MUTED, FG])
        tb.next_to(self._titulo, DOWN, buff=0.3).set_x(0)
        ajustar(tb, 13.4, 5.6)
        tb.next_to(self._titulo, DOWN, buff=0.3).set_x(0)
        self.play(FadeIn(tb[0]), LaggedStart(*[FadeIn(f, shift=UP * 0.05) for f in tb[1:]], lag_ratio=0.1),
                  run_time=1.8)
        self.pie("ADR-0001, 0002, 0004, 0005, 0006, 0007, 0008 y 0060 · el resto en docs/arquitectura.md §10")

    # ------------------------------------------------------------------
    def limites(self):
        self.diapo(
            "Qué no escala y qué haríamos. Las réplicas son intercambiables porque nada de negocio vive en memoria. "
            "Lo que no escala por réplicas es deliberado: los procesos con lease y la base de colección, que "
            "sostiene la transferencia atómica. Y decimos qué no alcanza hoy."
        )
        self.despejar()
        self.titular("Límites: qué escala, qué no y qué falta", "docs/arquitectura.md §7 y §11.3, sin maquillaje")
        cols = [
            ("Escala con réplicas", OK, [
                "Ningún servicio guarda estado de negocio\nen memoria: réplicas intercambiables.",
                "Las lecturas viven en panorama,\nseparadas de la escritura.",
                "Kafka: 12 particiones por tópico,\nhasta 12 réplicas por consumidor.",
            ]),
            ("No escala con réplicas", WARN, [
                "Relay, recuperador y vencimiento:\nuna instancia activa por lease.",
                "PostgreSQL crece en vertical y con\nréplicas de lectura: es el límite de colección.",
                "Partir la base de colección rompería\nla transferencia atómica: nuevo ADR antes.",
            ]),
            ("No alcanza hoy", BAD, [
                "Una instancia de 0,5 CPU por servicio;\nel pico estimado pide ~5 réplicas de\ncolección y PostgreSQL en host propio.",
                "Sin HA ni autoscaling: fuera de alcance\nen la consigna.",
                "Código viral: sub-cupos documentados,\nno implementados.",
            ]),
        ]
        paneles = VGroup()
        for titulo, color, items in cols:
            p = panel(4.3, 4.2, color=color, fill=0.03)
            t = T(titulo, size=20, color=color, weight=BOLD)
            v = VGroup(*[T(x, size=15, color=FG, line_spacing=0.9) for x in items]).arrange(DOWN, aligned_edge=LEFT, buff=0.32)
            ajustar(v, 3.9)
            g = VGroup(t, v).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
            g.move_to(p).align_to(p, UP).shift(DOWN * 0.25)
            g.align_to(p, LEFT).shift(RIGHT * 0.22)
            paneles.add(VGroup(p, g))
        paneles.arrange(RIGHT, buff=0.22).next_to(self._titulo, DOWN, buff=0.4).set_x(0)
        for pn in paneles:
            self.play(FadeIn(pn[0]), FadeIn(pn[1][0]),
                      LaggedStart(*[FadeIn(x, shift=UP * 0.05) for x in pn[1][1]], lag_ratio=0.15), run_time=0.9)
        deuda = MK(f"{col('Deuda conocida', WARN)}: la purga diaria de outbox e inbox está diseñada (§7) pero "
                   f"{b('no implementada')};\nel gateway tiene un límite de tasa global provisional, no por cuenta; "
                   "Jaeger guarda los traces en memoria.", size=17, color=MUTED)
        ajustar(deuda, 13)
        deuda.to_edge(DOWN, buff=0.72)
        self.play(FadeIn(deuda), run_time=0.4)
        self.pie("docs/arquitectura.md §7 (escalabilidad) · §11.3 (riesgos) · ADR-0052 · ADR-0059")

    # ------------------------------------------------------------------
    def cambios(self):
        self.diapo(
            "Qué cambió desde la Entrega 1 y por qué: el diseño se corrigió al implementarlo, y cada cambio quedó "
            "registrado con su ADR. Lo más importante: los dos estados intermedios de la operación."
        )
        self.despejar()
        self.titular("Qué cambió desde la Entrega 1", "Lo que aprendimos al implementarlo, con su ADR")
        filas = [
            ["", "Antes", "Ahora", "ADR"],
            ["Operación", "en curso, completada,\nno concretada", "+ CONFIRMANDO y LIBERANDO:\ndecisiones que solo avanzan", "0005"],
            ["Reservas", "CopiaApartada y CopiaLiberada\ncomo eventos", "la respuesta síncrona del\ncomando; no se publican", "0002"],
            ["Comandos tardíos", "—", "registro local por operación:\nACTIVA, LIBERADA, TRANSFERIDA", "0015"],
            ["Incorporación", "Acceso coordinaba la creación\ndel álbum y los sobres", "colección reacciona a un evento\ny la crea una vez por cuenta", "0018"],
            ["Rankings", "Valkey con sorted sets\ny cache del resumen", "solo PostgreSQL, con un índice\nen el orden de S13", "0059"],
            ["Prod", "la rama main", "rama prod escrita solo por la\npromoción aprobada", "0063"],
            ["Evidencia", "logs de texto", "traces OpenTelemetry y verificador\ndel invariante de oro", "0060 · 0061"],
        ]
        tb = tabla(filas, [2.6, 3.9, 4.6, 1.6], size=16.5, pad=0.08, colores=[HL, MUTED, FG, C_INT])
        tb.next_to(self._titulo, DOWN, buff=0.32).set_x(0)
        ajustar(tb, 13.4, 5.5)
        tb.next_to(self._titulo, DOWN, buff=0.32).set_x(0)
        self.play(FadeIn(tb[0]), run_time=0.3)
        for f in tb[1:]:
            self.play(FadeIn(f, shift=RIGHT * 0.08), run_time=0.3)
        self.pie("docs/arquitectura.md §11.1 · README de cada entrega")

    # ------------------------------------------------------------------
    def conclusion(self):
        self.diapo(
            "Cierre: las tres ideas del principio, ahora con su evidencia. Cada una se vio en una demo y está "
            "verificada por la suite de staging. Y pasamos a preguntas."
        )
        self.despejar()
        self.titular("Lo que sostiene el diseño", "Las tres ideas del principio, con su evidencia")
        ideas = [
            ("1", "Un único dueño por dato", "seis bases, ninguna compartida\nuna credencial por base · §3.3", C_COL),
            ("2", "Reserva → confirmación\n→ compensación", "saga con punto de no retorno\nIT-19 a IT-27 · traces", C_INT),
            ("3", "Todo es idempotente", "API, comandos y consumidores\nIT-08 a IT-11 · IT-30", C_RET),
        ]
        cols = VGroup()
        for num, cab, cpo, color in ideas:
            n = T(num, size=50, color=color, weight=BOLD)
            h = T(cab, size=25, weight="SEMIBOLD", line_spacing=0.9)
            c = T(cpo, size=17, color=MUTED, line_spacing=0.9)
            g = VGroup(n, h, c).arrange(DOWN, aligned_edge=LEFT, buff=0.22)
            ajustar(g, 3.6)
            cols.add(g)
        cols.arrange(RIGHT, buff=0.8, aligned_edge=UP).next_to(self._titulo, DOWN, buff=0.6).set_x(0)
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.15) for c in cols], lag_ratio=0.25), run_time=1.3)
        oro = MK(f"Una copia {b('nunca se pierde, no se duplica y no queda apartada para siempre')}:\n"
                 f"lo comprueba el invariante de oro en cada corrida.", size=22, color=FG)
        oro.next_to(cols, DOWN, buff=0.6).set_x(0)
        marco = SurroundingRectangle(oro, color=HL, buff=0.2, corner_radius=0.1, stroke_width=2)
        self.play(FadeIn(oro), Create(marco), run_time=0.8)
        self.diapo("Preguntas. El apéndice de respaldo tiene una diapositiva por pregunta probable.")
        self.play(*[FadeOut(m) for m in [cols, oro, marco]], run_time=0.5)
        q = TB("¿Preguntas?", size=64, color=FG)
        sub = T(INTEGRANTES, size=20, color=MUTED).next_to(q, DOWN, buff=0.4)
        repo = M("docs/ · docs/adr/ · docs/evidencias/ · integration/", size=18, color=DIM).next_to(sub, DOWN, buff=0.3)
        VGroup(q, sub, repo).move_to(ORIGIN + DOWN * 0.2)
        self.play(FadeIn(q, scale=0.9), FadeIn(sub), FadeIn(repo), run_time=0.8)
