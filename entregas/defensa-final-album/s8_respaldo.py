import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from manim import *  # noqa: E402,F403

from estilo import *  # noqa: E402,F403

# Las 14 preguntas probables de la guía de la defensa [E07, p. 10]. Cada respuesta
# sale de docs/ del TP; se dice en menos de un minuto.
PREGUNTAS = [
    ("¿Qué garantiza que una copia nunca se acredite a dos usuarios?", [
        f"Ningún agregado solo: {b('reserva única por copia')}, saga con {b('punto de no retorno')},\n"
        f"{b('transferencia en una sola transacción')} de colección e {b('idempotencia por operación')}.",
        f"La Oferta elige un solo ganador con una escritura condicional; el perdedor no aparta nada.",
        f"Lo comprueba el {b('invariante de oro')} en cada corrida: cada copiaId en una sola cuenta.",
    ], "Dominio · Saga · ADR-0005, 0008, 0015, 0061"),
    ("¿Qué pasa si el sistema cae entre apartar la primera y la segunda copia?", [
        f"La operación quedó {mono('EN_CURSO')}, durable en la base de intercambios, con plazo de 60 s.",
        f"El {b('recuperador')} (cada 15 s, una instancia por lease) la pasa a {mono('LIBERANDO')} con un CAS y libera.",
        f"Termina {mono('NO_CONCRETADA')} con motivo {mono('PLAZO_VENCIDO')}: la reserva se libera en ≤ 75 s.",
        "Si ya había decidido (CONFIRMANDO), no se compensa: se reintenta transferir hasta aplicar.",
    ], "Fallas · escenarios 5 y 6 · IT-24 · QA-03"),
    ("¿Por qué publicar una oferta no aparta la copia y qué se rompería si la apartara?", [
        f"Una oferta vive {b('días')}; una reserva, {b('segundos')}: apartar al publicar congelaría la copia toda la vigencia.",
        "Se perdería RF-12: una copia ofrecible puede respaldar varias ofertas a la vez.",
        f"El costo es {b('revalidar al aceptar')} (RF-15) y cerrar las otras ofertas cuando la copia se va\n"
        "(tarea durable de invalidación, ADR-0016).",
    ], "Dominio · RF-12, RF-15 · ADR-0016"),
    ("Dos aceptaciones a la vez: ¿quién gana y qué pasa con el perdedor?", [
        f"Gana quien obtiene la {b('reserva')}: {mono('copia_id')} es PRIMARY KEY de la tabla de reservas.",
        f"El perdedor recibe el rechazo, pasa a {mono('LIBERANDO')}, cierra su registro local y termina {mono('NO_CONCRETADA')}.",
        "No deja reservas; la oferta sigue activa para el ganador. Si eran dos ofertas, la perdedora no se cierra.",
    ], "Fallas · escenarios 11 y 4 · IT-22 e IT-23"),
    ("El mismo evento llega dos veces: ¿qué pasa y dónde se evita?", [
        f"En el consumidor: {b('inbox')} con el id del evento, en la misma transacción que el efecto.",
        f"Si llega el mismo hecho con otro id, lo frena la {b('clave de negocio')} (una contribución por acción).",
        "El offset se confirma después del commit. El inbox dura 14 días, más que los 7 del tópico.",
    ], "Idempotencia · escenario 8 · IT-30 · ADR-0006, 0057"),
    ("¿Qué pasa si un evento llega antes que el que lo precede?", [
        "La clave de partición ordena solo dentro de su tópico: el consumidor no confía en el orden global.",
        f"Panorama {b('descarta')} fotos del álbum con versión menor a la proyectada; {mono('OfertaCerrada')} es terminal.",
        "Retos cuenta contribuciones distintas: el resultado no depende del orden.",
        f"Las cantidades {b('nunca')} viajan en eventos: el valor vigente se pide por gRPC.",
    ], "Idempotencia · escenario 9 · ADR-0004"),
    ("¿Cómo sabe el usuario el resultado real si se le cortó la conexión?", [
        f"Repite el mismo PUT con la misma identidad: devuelve el {b('resultado conservado')}, sin nuevos efectos.",
        f"O consulta {mono('GET /v1/operaciones/{id}')} o {mono('GET /v1/solicitudes-de-apertura/{id}')} (RF-22).",
        f"Si sigue en curso, el PUT responde {mono('202')} con el estado y {mono('Location')}; nunca inicia otro intento.",
    ], "Fallas · escenario 7 · IT-11 e IT-26 · ADR-0006"),
    ("¿Cómo se evita que el cambio de estado y la publicación del evento diverjan?", [
        f"{b('Outbox transaccional')}: el evento se inserta en la misma transacción que el cambio.",
        "El relay (una instancia por lease) publica después del commit y marca cuando Kafka confirma.",
        "Si publica y no llega a marcar, republica: at-least-once, y el inbox descarta el duplicado.",
    ], "Idempotencia · ADR-0007"),
    ("¿Por qué el porcentaje puede estar desactualizado y la colección no?", [
        f"La colección se lee del {b('dueño')}, en el momento: decide ofrecibilidad y reservas.",
        f"El porcentaje es una {b('proyección')} de panorama por eventos: no decide nada.",
        "Atraso objetivo: ≤ 5 s en condiciones normales y ≤ 60 s en el pico (QA-11).",
    ], "Idempotencia · escenario 10 · IT-06 · §6.1"),
    ("¿Qué cambió respecto de la primera entrega y por qué?", [
        f"Estados {mono('CONFIRMANDO')} y {mono('LIBERANDO')}: quien recupera necesita saber hacia dónde va.",
        f"{mono('CopiaApartada')} y {mono('CopiaLiberada')} dejaron de ser eventos: la respuesta del comando decide.",
        "Incorporación por evento; rankings solo en PostgreSQL; prod en su rama; traces e invariante.",
    ], "Cierre · docs/arquitectura.md §11.1"),
    ("Ante un código promocional viral, ¿qué escalaría primero y qué lo impediría?", [
        f"Retos escala en réplicas (sin estado en memoria), pero todos los canjes escriben {b('la misma fila')}.",
        f"El {mono('UPDATE … WHERE usos_restantes > 0')} es corto y sin lectura previa; los rechazados no escriben.",
        f"Si una fila no alcanza: {b('sub-cupos')}, documentado y no implementado. La base escala en vertical.",
    ], "Idempotencia · escenario 15 · IT-33 · §7"),
    ("¿Cómo se sabe que lo que está en prod es lo que se probó en staging?", [
        f"Promover {b('copia el digest')}; nunca se reconstruye. {mono('versiones.json')} registra commit y corrida.",
        f"La rama {mono('prod')} recibe el {b('árbol que staging verificó')} durante la suite (ADR-0063).",
        "verificar-prod compara los digests en ejecución con los de Git (IT-39) y corre los smoke.",
    ], "CI/CD · docs/cicd.md §§4 y 5"),
    ("¿Qué haría un operador ante una reserva trabada y qué no puede hacer?", [
        f"Inspecciona: {mono('/v1/supervision/reservas')} e {mono('/inconsistencias')}, con su clasificación.",
        "Sigue la operación en Jaeger por su correlación, incluida la retoma enlazada.",
        f"{b('No puede')} liberar, transferir ni cerrar nada (RF-36): lo resuelven el plazo y el recuperador.",
    ], "Observabilidad · RF-33 a RF-36 · ADR-0017, 0062"),
    ("¿Qué decisión de diseño cambiarían si empezaran de nuevo?", [
        f"{col('Respuesta del equipo: elegir una y defenderla.', HL)} Candidatas del propio historial:",
        "guardar correlación y traceparent en la Operación desde el principio (se agregó con ADR-0060);",
        "no adoptar Valkey para rankings antes de medir (se revirtió con ADR-0059);",
        "separar prod en su propia rama desde la primera promoción (ADR-0063).",
    ], "Cierre · ADR-0059, 0060, 0063"),
]


def partir(q: str, largo: int = 46) -> str:
    """Parte una pregunta larga en dos líneas, cerca de la mitad."""
    if len(q) <= largo:
        return q
    medio = len(q) // 2
    cortes = [i for i, ch in enumerate(q) if ch == " "]
    i = min(cortes, key=lambda c: abs(c - medio))
    return q[:i] + "\n" + q[i + 1:]


class Respaldo(Base):
    seccion = "Respaldo"
    peso = "preguntas"
    bloque = ""
    color_seccion = MUTED

    def construct(self):
        self.encabezado(animar=False)
        self.diapo("Apéndice de respaldo. Saltar a la pregunta que haga el jurado.")
        self.titular("Respaldo: preguntas probables", "Una diapositiva por pregunta · menos de un minuto cada una")
        indice = VGroup(*[T(f"{i:>2}  {q}", size=19, color=FG if i % 2 else MUTED)
                          for i, (q, _, _) in enumerate(PREGUNTAS, 1)]).arrange(DOWN, aligned_edge=LEFT, buff=0.09)
        ajustar(indice, 13, 5.6)
        indice.next_to(self._titulo, DOWN, buff=0.35).set_x(0)
        self.play(FadeIn(indice), run_time=0.6)
        for i, (q, items, ref) in enumerate(PREGUNTAS, 1):
            self.diapo(f"Pregunta {i}. {q}")
            self.despejar()
            self.titular(partir(q), f"Pregunta {i} de {len(PREGUNTAS)}", size=32)
            v = viñetas(items, size=21, buff=0.32, ancho=12.6)
            v.next_to(self._titulo, DOWN, buff=0.7).to_edge(LEFT, buff=0.9)
            self.play(LaggedStart(*[FadeIn(x, shift=UP * 0.06) for x in v], lag_ratio=0.12), run_time=0.7)
            self.pie(f"Ver: {ref}")
