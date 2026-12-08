import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from manim import *  # noqa: E402,F403

from estilo import *  # noqa: E402,F403

# Respaldo para preguntas: una diapositiva por tema, con el título del tema y no la pregunta.
# La pregunta va en las notas; el mapa pregunta → diapositiva está en guion.md.
TEMAS = [
    ("Una copia, un dueño",
     "¿Qué garantiza que una copia nunca se acredite a dos usuarios?", [
         f"{b('Reserva única por copia')} y saga con {b('punto de no retorno')}.",
         f"{b('Transferencia en una sola transacción')} de colección, idempotente por operación.",
         "La Oferta elige un solo ganador; el perdedor no aparta nada.",
         f"Lo comprueba el {b('invariante de oro')} en cada corrida.",
     ]),
    ("Caída entre dos reservas",
     "¿Qué pasa si el sistema cae entre apartar la primera y la segunda copia?", [
         f"La operación quedó {mono('EN_CURSO')}, durable en la base de intercambios, con plazo de 60 s.",
         f"El {b('recuperador')} la pasa a {mono('LIBERANDO')} con un CAS y libera lo apartado.",
         f"Termina {mono('NO_CONCRETADA')} por {mono('PLAZO_VENCIDO')}: la reserva se libera en ≤ 75 s.",
         f"Si ya había decidido ({mono('CONFIRMANDO')}), no se compensa: se reintenta transferir.",
     ]),
    ("Publicar no aparta",
     "¿Por qué publicar una oferta no aparta la copia y qué se rompería si la apartara?", [
         f"Una oferta vive {b('días')}; una reserva, {b('segundos')}.",
         "Apartar al publicar congelaría la copia toda la vigencia de la oferta.",
         "Una copia ofrecible puede respaldar varias ofertas a la vez.",
         f"El costo: {b('revalidar al aceptar')} y cerrar las otras ofertas cuando la copia se va.",
     ]),
    ("Dos aceptaciones a la vez",
     "Dos aceptaciones a la vez: ¿quién gana y qué pasa con el perdedor?", [
         f"Gana quien obtiene la {b('reserva')}: {mono('copia_id')} es la clave primaria de las reservas.",
         f"El perdedor pasa a {mono('LIBERANDO')}, cierra su registro local y termina {mono('NO_CONCRETADA')}.",
         "No deja reservas; la oferta sigue activa para el ganador.",
         "Si eran dos ofertas sobre la misma copia, la perdedora no se cierra.",
     ]),
    ("Eventos duplicados",
     "El mismo evento llega dos veces: ¿qué pasa y dónde se evita?", [
         f"En el consumidor: {b('inbox')} con el id del evento, en la misma transacción que el efecto.",
         f"El mismo hecho con otro id lo frena la {b('clave de negocio')}: una contribución por acción.",
         "El offset se confirma después del commit.",
         "El inbox dura 14 días, más que los 7 de retención del tópico.",
     ]),
    ("Eventos fuera de orden",
     "¿Qué pasa si un evento llega antes que el que lo precede?", [
         "La clave de partición ordena solo dentro de su tópico.",
         f"Panorama {b('descarta')} fotos del álbum más viejas que la proyectada.",
         "Retos cuenta contribuciones distintas: no depende del orden.",
         f"Las cantidades {b('nunca')} viajan en eventos: el valor vigente se pide por gRPC.",
     ]),
    ("Conexión cortada",
     "¿Cómo sabe el usuario el resultado real si se le cortó la conexión?", [
         f"Repite el mismo PUT: recibe el {b('resultado conservado')}, sin nuevos efectos.",
         f"O consulta {mono('GET /v1/operaciones/{id}')} con la misma identidad.",
         f"Si sigue en curso, el PUT responde {mono('202')} con el estado; nunca inicia otro intento.",
     ]),
    ("Cambio de estado y evento",
     "¿Cómo se evita que el cambio de estado y la publicación del evento diverjan?", [
         f"{b('Outbox transaccional')}: el evento se inserta en la misma transacción que el cambio.",
         "El relay publica después del commit y marca cuando Kafka confirma.",
         "Si publica y no llega a marcar, republica: el inbox descarta el duplicado.",
     ]),
    ("Colección y porcentaje",
     "¿Por qué el porcentaje puede estar desactualizado y la colección no?", [
         f"La colección se lee del {b('dueño')}, en el momento: decide ofrecibilidad y reservas.",
         f"El porcentaje es una {b('proyección')} por eventos: no decide nada.",
         "Atraso objetivo: ≤ 5 s normal, ≤ 60 s en el pico.",
     ]),
    ("Cambios desde el primer diseño",
     "¿Qué cambió respecto de la primera entrega y por qué?", [
         f"Estados {mono('CONFIRMANDO')} y {mono('LIBERANDO')}: quien recupera sabe hacia dónde va.",
         f"{mono('CopiaApartada')} y {mono('CopiaLiberada')} dejaron de ser eventos.",
         "Incorporación por evento; rankings solo en PostgreSQL.",
         "Prod en su propia rama; traces e invariante de oro.",
     ]),
    ("Código promocional viral",
     "Ante un código promocional viral, ¿qué escalaría primero y qué lo impediría?", [
         f"Retos escala en réplicas, pero todos los canjes escriben {b('la misma fila')}.",
         f"El {mono('UPDATE … WHERE usos_restantes > 0')} es corto; los rechazados no escriben.",
         f"Si una fila no alcanza: {b('sub-cupos')}, diseñados y sin implementar.",
     ]),
    ("De staging a prod",
     "¿Cómo se sabe que lo que está en prod es lo que se probó en staging?", [
         f"Promover {b('copia el digest')}; nunca se reconstruye.",
         f"La rama {mono('prod')} recibe el {b('árbol que staging verificó')}.",
         "verificar-prod compara los digests en ejecución con los de Git y corre los smoke.",
     ]),
    ("Reserva trabada",
     "¿Qué haría un operador ante una reserva trabada y qué no puede hacer?", [
         f"Inspecciona reservas e inconsistencias en la {b('vista del operador')}.",
         "Sigue la operación en Jaeger por su correlación, incluida la retoma enlazada.",
         f"{b('No puede')} liberar, transferir ni cerrar nada: lo resuelven el plazo y el recuperador.",
     ]),
]


class Respaldo(Base):
    seccion = "Respaldo"
    color_seccion = MUTED

    def construct(self):
        self.encabezado(animar=False)
        for i, (tema, pregunta, items) in enumerate(TEMAS):
            self.diapo(f"Pregunta: {pregunta}")
            if i:
                self.despejar()
            self.titular(tema)
            v = viñetas(items, size=22, buff=0.4, ancho=13.0)
            v.next_to(self._titulo, DOWN, buff=0.8).to_edge(LEFT, buff=0.9)
            self.play(LaggedStart(*[FadeIn(x, shift=UP * 0.06) for x in v], lag_ratio=0.12), run_time=0.7)
