# Guion hablado de la defensa

Lo que dice cada uno, diapositiva por diapositiva, para practicar en voz alta. Dicho a ritmo normal, cada
bloque entra en su tiempo. La preparación, los comandos de la demo y el plan B están en
[`guion.md`](guion.md).

**Cómo leerlo**

- **▸** es un clic: la diapositiva siguiente, o el paso siguiente de la misma. Si trae nombre, es el título
  que aparece en pantalla.
- *Lo que está en cursiva es una indicación: no se dice.*
- Los números de la demo, como *(3)*, son las opciones del menú de `node integration/demo.mjs`.
- El reparto de oradores es una propuesta: si cambia, alcanza con cambiar los nombres de los encabezados.
- La guía pide no leer y empezar por el fallo. Esto es para ensayar hasta decirlo con palabras propias.

**Índice**

1. [Eugenio: apertura, arquitectura y dominio](#1-eugenio-apertura-arquitectura-y-dominio), 8 min
2. [Franco: coordinación](#2-franco-coordinación), 8 min
3. [Francisco: idempotencia y concurrencia](#3-francisco-idempotencia-y-concurrencia), 5 min
4. [Pablo: observabilidad y CI/CD](#4-pablo-observabilidad-y-cicd), 6 min
5. [Francisco: cierre](#5-francisco-cierre), 2 min
6. [Preguntas](#6-preguntas)

---

## 1. Eugenio: apertura, arquitectura y dominio

### Apertura · 1 min

**Portada**

Buenas. Somos el grupo 10: Pablo, Francisco, Franco y yo, Eugenio. No vamos a recorrer el código: vamos a
mostrar el sistema corriendo en AKS, lo vamos a hacer fallar a propósito y vamos a explicar por qué resiste.

**▸ Lo que no puede pasar**

En el álbum, lo que tiene valor es la copia: esta ARG-10, de este coleccionista. Hay tres cosas que no le
pueden pasar. *(señalar)* Que se duplique, que se pierda o que quede apartada para siempre.

**▸** Esa es la propiedad que defendemos en toda la presentación: ninguna copia se pierde, se duplica ni queda
apartada para siempre, aunque falle la red, un servicio o el cliente.

**▸ Tres ideas**

La sostienen tres ideas. Cada dato tiene un único dueño. Las operaciones distribuidas se coordinan con
reserva, confirmación y compensación. Y todo es idempotente: repetir no cambia nada.

**▸ Lo que corre hoy**

Y no es solo diseño: corren seis servicios en tres ambientes de AKS, con login real de Google, 36 pruebas
de integración en cada pipeline y despliegue por GitOps.

### Arquitectura · 4 min

**▸ Seis contextos, seis servicios**

Empiezo por las fronteras. Los seis contextos acotados de la primera entrega son hoy seis servicios, uno a
uno, sin desvíos. El núcleo son colección y sobres, e intercambios. De soporte, retos y promociones, panorama
del coleccionista y supervisión operativa. Y uno genérico: acceso e identidad, el único que habla con Google.

**▸ Cortes descartados**

Probamos otros cortes. El más tentador era unir intercambios con colección: el intercambio sería una
transacción local. Lo descartamos porque mezcla ofertas que viven días con tenencias que cambian en cada
apertura. Y partir colección de sobres convertía abrir un sobre en una saga.

**▸ Contenedores**

Cada servicio tiene su propio PostgreSQL; supervisión no tiene base, porque solo consulta. Primero, las
llamadas gRPC: cuando un servicio necesita el dato vigente, se lo pide al dueño.

**▸** Los hechos que ya pasaron viajan por Kafka: un tópico por servicio productor, publicado desde su outbox.
Panorama y retos consumen; colección consume el primer acceso y las recompensas.

**▸** Adelante está el gateway, Envoy. Valida la sesión con la clave pública de identidad, sin leer su base;
genera la correlación de cada pedido y exige el rol Operador en las rutas de supervisión.

**▸ Un único escritor por dato**

La regla central: cada dato tiene un solo escritor. Copias, reservas y sobres, colección. Ofertas y
operaciones, intercambios. Códigos y retos, retos y promociones. Cuentas y roles, identidad. El porcentaje,
la actividad y los rankings son proyecciones de solo lectura que arma panorama desde eventos, con un atraso
aceptable de 5 segundos, y 60 en el pico.

**▸ Al instante o después**

Ese es el criterio del corte. Lo que tiene que ser correcto al instante vive junto a su invariante, en una
transacción local de su dueño: las cantidades, un sobre, el resultado de un intercambio, el cupo de un
código. Lo que puede demorar queda detrás de eventos: el porcentaje, los retos, los rankings. Al abrir un
sobre, las copias se ven en la misma respuesta; el porcentaje, segundos después.

**▸ Dueño y coordinador**

Por eso quien posee las copias no es quien coordina el intercambio. Colección posee las copias y sus
reservas. Intercambios coordina la oferta y la operación, y le da órdenes a colección por gRPC. Colección
nunca libera una reserva por su cuenta: solo por orden de la operación dueña.

**▸ Kafka caído**

Si se cae Kafka, todo lo fuerte sigue funcionando: el login, abrir sobres, publicar y aceptar ofertas. El
intercambio completo es gRPC. Se atrasa lo eventual: porcentaje, retos, rankings y notificaciones. Y una
cuenta nueva queda esperando su álbum.

**▸** Mientras tanto, los eventos esperan en el outbox de cada productor. Cuando Kafka vuelve, el relay los
publica en orden por clave, y si alguno se repite, el inbox del consumidor lo descarta.

**▸ Demo en vivo**

*ArgoCD abierto en `album-staging`; el script ya arrancado.*

Vamos al sistema. Esto es ArgoCD: los tres ambientes, sincronizados y sanos. En staging están los seis
servicios y, además, el interceptor de fallas y el duplicador de eventos, que existen solo en staging.

*(terminal)* Al arrancar, el script entró con Google con las cuentas A y B: el login es real. El álbum y los
sobres iniciales de cada una los creó colección al recibir el evento de primer acceso.

*(16)* Un pedido sin sesión, o con una sesión inválida: 401, y nada cambió.

### Dominio · 3 min

**▸ Figurita y copia**

El modelo parte de una distinción. Figurita es el tipo del catálogo: la ARG-10. Copia es la unidad que
alguien posee, con su propia identidad. Y la tenencia agrupa las copias de una figurita de un coleccionista.

**▸** Las cantidades no se guardan sueltas: se derivan de las copias y sus reservas, y nunca son negativas.
Poseídas es disponibles más apartadas. Repetidas, poseídas menos una. Ofrecibles, disponibles menos una: la
última copia nunca se ofrece.

**▸** A publica dos ofertas con la misma copia. Publicar valida que la copia exista, sea suya y sea
ofrecible, pero no la aparta: las cantidades no cambian. Una oferta es una intención, no una reserva.

**▸** Recién cuando B acepta la oferta O1 nace la operación P1, y la copia pasa de disponible a apartada,
solo para P1. La oferta O2 sigue activa: si P1 fracasa, la copia vuelve a estar disponible.

**▸ Última copia**

Con una sola copia disponible, ofrecibles da cero: publicarla se rechaza con su motivo, y el reintento
repite el rechazo. Tampoco se puede apartar ni transferir. Y como entre publicar y aceptar pueden pasar días,
al aceptar se vuelve a validar.

**▸ Reglas y agregados**

Cada regla tiene quien la sostiene. Las cantidades y la última copia, la tenencia. Un único resultado por
oferta, la oferta. No reabrir un sobre, el sobre con su solicitud de apertura.

**▸** Pero que una copia nunca se acredite a dos usuarios no lo garantiza ningún agregado solo. Lo sostienen
juntas la saga, la reserva única, la transferencia atómica y la idempotencia. Es lo que cuenta Franco.

**▸ Tamaño de los agregados**

Los agregados son chicos a propósito. La tenencia es coleccionista por figurita: dos figuritas distintas
nunca compiten. La oferta está separada de la operación porque la oferta vive días y cada intento, segundos.
Y los nombres son los mismos en el código, la API, los eventos y esta presentación.

**▸ Demo en vivo**

*(4)* A publica dos ofertas respaldadas por la misma copia. Las cantidades antes y después: no cambiaron.

*(14)* Una oferta inválida: con una copia que no existe, una ajena, la última o una apartada. Se rechaza con
su motivo, no se publica nada, y el reintento da el mismo rechazo.

Con esto queda claro qué hay que proteger. Franco cuenta cómo lo coordinamos.

---

## 2. Franco: coordinación

8 minutos: 5 de explicación y 3 de demo.

### Saga

**▸ Saga orquestada**

Este es el corazón técnico. El intercambio es una saga orquestada por el servicio de intercambios, porque la
decisión necesita un único dueño. La máquina de estados vive en la operación, en la base. La oferta decide
qué operación gana, con una escritura condicional. Los pasos sobre las copias son comandos gRPC idempotentes
a colección. Y un recuperador retoma lo interrumpido.

Descartamos la coreografía, porque la compensación queda repartida y sin responsable. Un motor como
Temporal, porque es otro servidor con su base y el estado partido. Y el intercambio por mensajes, porque
aceptar respondería siempre «en curso».

**▸ Estados de la operación**

*Quien maneja la terminal escribe `6 5` en el menú: tardan unos 35 y 65 segundos, y el resultado se muestra en
la demo.*

Al aceptar, la operación nace EN_CURSO, con tres pasos internos: apartar el lote ofrecido, apartar el lote
aportado y revalidar.

**▸** Si la revalidación da bien, la oferta se cierra con esta operación y pasamos a CONFIRMANDO. Ese es el
punto de no retorno: desde ahí, la transferencia se reintenta hasta aplicarse, y termina COMPLETADA.

**▸** Si algo falla antes de decidir, porque no se pudo apartar, la revalidación falló, la oferta se cerró o
venció el plazo de 60 segundos, pasamos a LIBERANDO, se libera lo apartado y termina NO_CONCRETADA. Compensar
solo existe antes del punto de no retorno.

**▸** En el camino normal avanza el orquestador; si algo quedó trabado, el recuperador, que corre cada 15
segundos. CONFIRMANDO y LIBERANDO son decisiones ya tomadas: solo avanzan.

**▸ Intercambio exitoso**

El escenario 3, paso a paso. A publicó la oferta O: da una ARG-10 y pide una BRA-7. B la acepta con la
operación P1. Arriba, intercambios; abajo, colección con las dos colecciones.

**▸** Apartar el lote ofrecido: colección guarda una reserva única para esa copia, a nombre de P1.

**▸** Apartar el lote que aporta B, igual.

**▸** Revalidar: la oferta sigue activa, y las copias siguen siendo de sus dueños y apartadas para P1. Es una
lectura; no cambia nada.

**▸** Decidir: en una transacción, la oferta se cierra con P1 solo si sigue activa, y P1 pasa a CONFIRMANDO.
Punto de no retorno.

**▸** Transferir: colección mueve las copias de los dos en una sola transacción y borra las reservas. No hay
transferencia a medias.

**▸** P1 queda COMPLETADA y los eventos salen por outbox. En la misma transacción queda una tarea que cierra
las otras ofertas de A que usaban la copia que ya no tiene.

### Fallas

**▸ Reserva rechazada**

Ahora, los fallos. El primero es el rechazo: la copia de A ya está apartada por otra operación, P1, de la
misma oferta o de otra que comparte la copia. P2 intenta apartarla y colección se lo rechaza.

**▸** P2 pasa a LIBERANDO. No tiene nada apartado, pero colección igual registra que P2 terminó, para
rechazar cualquier comando que llegue tarde. P2 termina NO_CONCRETADA; la oferta sigue activa y P1 sigue.

**▸ Compensación**

El segundo es la compensación: P3 aparta la copia de A, pero falla el apartado de la de B, por ejemplo
porque B ya no la tiene disponible.

**▸** Compensar es liberar: P3 pasa a LIBERANDO y colección libera la copia de A en la misma transacción que
registra el cierre. Termina NO_CONCRETADA, y la oferta sigue activa.

**▸ Caída antes de decidir**

Escenario 5: intercambios se cae justo después de apartar la primera copia. La pregunta es qué impide que esa
copia quede apartada para siempre.

**▸** La operación es durable: está en la base, con un plazo de 60 segundos. El recuperador, con una sola
instancia activa, la encuentra EN_CURSO y vencida, la pasa a LIBERANDO y libera. En el peor caso, la copia
vuelve a estar disponible en 75 segundos.

**▸ Caída después de decidir**

Escenario 6, después de decidir: las dos copias apartadas, la oferta cerrada y P5 en CONFIRMANDO. Se cae
antes de transferir. Acá no se compensa: se completa.

**▸** El recuperador encuentra P5 en CONFIRMANDO y vuelve a pedir la transferencia. Antes de decidir se
libera todo; después, se reintenta hasta aplicarse. Nunca queda a medias.

**▸ Comandos idempotentes**

Reintentar no duplica nada porque colección guarda, por operación y en la misma transacción que cada comando,
un registro: activa, liberada o transferida. Un apartado tardío de una operación ya liberada se rechaza; una
transferencia repetida responde «ya aplicada» sin mover nada. Y el operador solo inspecciona: no libera ni
cierra nada.

**▸ Vencimiento contra aceptación**

Escenario 12: la oferta vence, o la cancelan, justo cuando una aceptación está decidiendo. Las dos son
escrituras condicionales sobre la misma fila de la oferta: la base las serializa y solo una la modifica.

**▸** Si gana el vencimiento, la decisión no modifica nada, relee la oferta cerrada y libera. Si gana la
decisión, el vencimiento no encuentra nada que vencer y el intercambio se completa. Siempre hay un solo
resultado.

**▸ Respuesta perdida**

Escenario 7: la operación se completó, pero la respuesta no llegó al cliente.

**▸** El cliente tiene dos formas de saber qué pasó: repetir el pedido con la misma identidad de operación,
que devuelve el resultado guardado sin repetir nada, o consultar la operación. Nunca se crea otra operación
con esa identidad.

**▸ Demo en vivo**

*Si no se lanzó `6 5` en «Estados de la operación», lanzarlo primero y hacer el resto mientras tanto.*

*(3)* Un intercambio exitoso: cada copia cambia de dueño una sola vez y conserva su identidad. A y B ven el
mismo resultado.

*(11)* Dos aceptaciones a la vez de la misma oferta: gana una sola. La otra termina sin dejar reservas, y el
operador no ve ninguna.

*(resultado de 6 y 5)* Las dos operaciones que cortó el interceptor de staging. La cortada al transferir la
completó el recuperador, una sola vez. La cortada antes de decidir no se confirmó y se liberó al vencer el
plazo. *(terminal de fallas)* Acá se ven el corte y la retoma.

*(7)* B acepta sin leer la respuesta, y la consulta revela que quedó COMPLETADA. Reintentar devuelve lo mismo
sin transferir de nuevo.

*(12)* Cancelación contra aceptación: un único resultado, sin reservas.

Francisco sigue con idempotencia y concurrencia.

---

## 3. Francisco: idempotencia y concurrencia

5 minutos: 3 y medio de explicación y 1 y medio de demo.

**▸ Misma clave, mismo resultado**

Empiezo por la API. El cliente genera la identidad de cada intento y la pone en la ruta, como esta solicitud
de apertura A1 del sobre S. Si el mismo pedido llega tres veces, a réplicas distintas, las copias se
acreditan una sola vez y las tres respuestas traen el mismo contenido. Ninguna clave vive en memoria:
cualquier réplica reconoce el reintento.

**▸ Clave de idempotencia**

No hay un almacén de claves aparte: la clave es el propio recurso, la solicitud de apertura, la publicación,
la operación o el canje, y se guarda en la misma transacción que el efecto. Está ligada a la cuenta: la misma
clave con otros datos da 422. Si sigue en curso, devuelve ese estado. Los rechazos se guardan siete días; los
éxitos, toda la edición. Descartamos una clave en el gateway, porque el registro y el efecto no
compartirían transacción.

**▸ Evento duplicado**

En los consumidores, inbox transaccional. Retos consume el sobre abierto de B: guarda el id del evento en el
inbox y la contribución al reto en la misma transacción, y recién después del commit confirma el offset.

**▸** Si Kafka entrega otra vez el mismo evento, choca contra el inbox y no cambia nada.

**▸** Y si el mismo hecho llega con otro id, que es lo que fuerza el duplicador de staging, lo frena la clave
de negocio: una contribución por acción. El progreso sigue en uno. El inbox dura 14 días, más que los 7 que
Kafka guarda el tópico.

**▸ Eventos fuera de orden**

La clave de partición ordena dentro de su tópico, y nada más. Por eso cada consumidor se protege solo.
Panorama descarta una foto del álbum más vieja que la que ya tiene: la versión 7 llega después de la 8 y se
descarta. Retos cuenta contribuciones distintas, así que el orden no le importa.

**▸ Outbox**

Para publicar, outbox transaccional: el cambio y el evento se guardan en la misma transacción, así que no
pueden quedar desalineados. El relay publica después del commit y marca cuando Kafka confirma. Si se cae
entre publicar y marcar, vuelve a publicar, y el inbox descarta el duplicado.

**▸ Concurrencia**

Tres carreras, tres mecanismos de la base, ninguno en memoria. Dos aceptaciones de la misma oferta: la
reserva tiene la copia como clave primaria, así que una aparta y la otra choca. Dos ofertas con la misma
copia: la misma restricción, y la oferta perdedora sigue activa. El último uso de un código: un UPDATE
condicional; si no modifica ninguna fila, se rechaza sin consumir cupo.

**▸ Fuerte frente a eventual**

Dato por dato. Al abrir un sobre, la colección es correcta en la misma respuesta; el porcentaje llega
después, por eventos. El porcentaje puede atrasarse porque no decide nada. Las cantidades no: deciden qué se
puede ofrecer y qué se puede apartar.

**▸ Demo en vivo**

*(1, 2 y 13)* La demo que pide la guía: tres aperturas en paralelo del mismo sobre, con la misma clave. Una
responde 201 y las otras dos 200, con el mismo contenido; las copias se acreditaron una vez. Un sobre ajeno da
404, y uno ya abierto, 409.

*(10)* La colección, al instante; el porcentaje, después: el script muestra cuánto tardó.

*(8 y 9)* La misma aceptación reenviada no repite nada, y el evento duplicado, también desordenado, no suma
dos veces al reto. *(terminal de eventos)* Acá se ve el duplicado que inyectó staging.

*(15)* El último uso de un código, con dos canjes a la vez: uno se acepta y el otro recibe «sin cupo». Solo el
ganador recibe el sobre.

Pablo muestra cómo se ve todo esto por dentro.

---

## 4. Pablo: observabilidad y CI/CD

### Observabilidad · 3 min

**▸ Propagación del contexto**

Usamos OpenTelemetry y Jaeger. El gateway toma la correlación del cliente, o la genera, y abre el primer
span. Los servicios la pasan por gRPC, y por Kafka dentro de cada evento, junto con el contexto del trace.
Así, un mismo trace cruza llamadas y eventos.

**▸ Trace de un intercambio**

Un intercambio exitoso en Jaeger. La aceptación corre la saga dentro del pedido: apartar los dos lotes,
revalidar, decidir y transferir, y responde 201. Los eventos salen después, desde el relay, y siguen en el
mismo trace hasta panorama y retos.

**▸ Trace de una compensación**

Pero lo que más importa es el fallo. El interceptor de staging corta la revalidación: intercambios reintenta
tres veces, se rinde y responde 202, con la operación en curso. No se decidió nada.

**▸** A los 60 segundos vence el plazo, y el recuperador retoma la operación en otro trace, enlazado al de la
aceptación y con la misma correlación. Una sola búsqueda muestra el fallo y su compensación juntos, con el
motivo: plazo vencido.

**▸ Invariante de oro**

Y lo verificamos. Al final de la suite, después de fallas, retomas, reintentos y duplicados, corre el
verificador del invariante de oro. Comprueba que no haya cantidades negativas, que cada copia esté en una sola
cuenta, que no quede nada apartado de más y que cada copia de un sobre abierto siga existiendo. Si algo falla,
el pipeline se detiene.

**▸ Vista del operador**

Para operar, supervisión: no tiene base propia, consulta en el momento a intercambios y a colección, y
distingue una transición en curso de una inconsistencia real. Solo inspecciona: no libera ni cierra nada.

**▸ Demo en vivo**

*(Jaeger)* Busco por la correlación que imprimió el script. La apertura, con su evento hasta retos. El
intercambio exitoso. Y el cortado: el fallo y, enlazada, la retoma del recuperador con la compensación.

*(o)* La vista del operador: ofertas activas, reservas con su operación e inconsistencias clasificadas. Un
coleccionista no puede entrar, y el operador no puede jugar.

*(i)* Y el invariante sobre A y B después de toda la demo: ninguna cantidad negativa ni copia repetida.

### CI/CD · 3 min

**▸ Pipeline y GitOps**

Cinco etapas, y cada una es un gate. Verificar; servicios, que compila, prueba y publica la imagen; dev;
staging, con la suite de integración y el invariante; y prod. La imagen se construye una sola vez: promover es
escribir su digest en Git, y ArgoCD lo aplica. El pipeline no tiene credenciales del cluster.

**▸ Gates**

Los gates cortan de verdad. Si un servicio rompe un test, no se publica imagen y los tres ambientes quedan
como estaban.

**▸** Si falla la suite en staging, el pipeline no ofrece la aprobación a prod, y prod sigue con la versión
anterior sin que nadie haga nada.

**▸ Una imagen, tres ambientes**

Los tres ambientes corren la misma imagen, con el mismo digest. Cambia solo lo que es del ambiente: puertos,
secretos, sus bases y su Kafka. El interceptor y el duplicador existen solo en staging, y un validador los
rechaza en dev y en prod.

**▸ Prod y rollback**

Prod lee una rama propia, que solo escribe la promoción, con la aprobación de otra persona del equipo. Recibe
exactamente lo que verificó staging: un merge a main no llega a prod por sí solo.

**▸** Volver atrás también es Git: el job revertir-prod, con la misma aprobación, publica la versión anterior
y ArgoCD la aplica. Y si alguien cambia el cluster a mano, ArgoCD lo vuelve a lo que dice Git.

**▸ Demo en vivo**

*GitLab y ArgoCD. Si alguna evidencia no está, mostrar `docs/evidencias/` y decirlo.*

El último pipeline, verde hasta prod, con la suite de staging y el invariante. Uno en el que un gate cortó y
prod no cambió. Prod leyendo su rama, con su historial: el rollback y la vuelta adelante. Y una deriva que
ArgoCD revirtió.

Cierra Francisco.

---

## 5. Francisco: cierre

2 minutos.

**▸ Decisiones**

Las decisiones que más pesan, con lo que descartamos. Un servicio por contexto, sin unir intercambios y
colección. gRPC donde la respuesta decide el paso siguiente, y eventos para lo demás. Kafka, por el reparto
entre grupos y el orden por clave. Saga orquestada, no coreografía ni Temporal. La clave de idempotencia es
el recurso. Outbox y relay, sin piezas nuevas como Debezium. Y PostgreSQL por servicio: la base arbitra las
carreras.

**▸ Límites**

También los límites. Escala con réplicas todo lo que no guarda estado en memoria, que es casi todo. No
escala, a propósito, lo que corre con lease, como el relay y el recuperador, ni la base de colección, que
crece en vertical: partirla rompería la transferencia atómica. Y hoy no alcanza: medio CPU por servicio, sin
alta disponibilidad ni autoscaling, y los sub-cupos para un código viral están diseñados pero no
implementados.

**▸ Qué cambió al implementar**

El diseño cambió al implementarlo, y cada cambio quedó en un ADR. El más importante: la operación sumó
CONFIRMANDO y LIBERANDO, para que quien la retoma sepa hacia dónde va. Las reservas dejaron de ser eventos.
El álbum se crea por evento. Los rankings quedaron solo en PostgreSQL. Prod tiene su propia rama. Y pasamos
de logs de texto a traces y al verificador del invariante.

**▸ Conclusión**

Volvemos a las tres ideas: un único dueño por dato; reserva, confirmación y compensación; y todo
idempotente. Las vieron en la demo, y la suite de staging las comprueba en cada corrida. Por eso una copia
nunca se pierde, no se duplica y no queda apartada para siempre.

**▸ Gracias**

Gracias. Pasamos a las preguntas.

---

## 6. Preguntas

Cada respuesta dura menos de un minuto. Contesta quien construyó esa parte, pero cualquiera tiene que poder
hacerlo. *Respaldo N* es la diapositiva de respaldo: `make respaldo N=<n>`.

Ante una pregunta sin respuesta: decir qué se sabe, qué se supondría y cómo se verificaría. Inventar es peor
que dudar.

### ¿Qué garantiza que una copia nunca se acredite a dos usuarios?

*Respaldo 1 · Franco*

Ningún agregado solo: cuatro cosas juntas. La reserva es única por copia, así que dos operaciones no pueden
apartar la misma. La oferta elige un solo ganador y el perdedor no aparta nada. La transferencia es una sola
transacción de colección, idempotente por operación. Y la saga tiene un punto de no retorno: antes se libera
todo, después se completa una vez. El invariante de oro lo comprueba en cada corrida.

### ¿Qué pasa si el sistema cae entre apartar la primera y la segunda copia?

*Respaldo 2 · Franco*

La operación quedó EN_CURSO, guardada en la base de intercambios con un plazo de 60 segundos. El recuperador
la encuentra vencida, la pasa a LIBERANDO y libera lo apartado. Termina NO_CONCRETADA por plazo vencido: la
reserva se libera en 75 segundos como máximo. Si ya había decidido, en CONFIRMANDO, no se compensa: se
reintenta la transferencia.

### ¿Por qué publicar una oferta no aparta la copia y qué se rompería si la apartara?

*Respaldo 3 · Eugenio*

Porque una oferta vive días y una reserva, segundos. Apartar al publicar congelaría la copia toda la vigencia
de la oferta, y no podría respaldar otras ofertas. Así, una copia ofrecible puede estar en varias ofertas a la
vez. El costo es revalidar al aceptar y cerrar las demás ofertas cuando la copia se va.

### Dos aceptaciones a la vez: ¿quién gana y qué pasa con el perdedor?

*Respaldo 4 · Franco*

Gana la que obtiene la reserva: la copia es la clave primaria de las reservas, y la base deja pasar una sola.
La perdedora pasa a LIBERANDO, cierra su registro y termina NO_CONCRETADA, sin dejar reservas. La oferta
sigue activa para la ganadora. Si eran dos ofertas distintas con la misma copia, la perdedora tampoco se
cierra.

### El mismo evento llega dos veces: ¿qué pasa y dónde se evita?

*Respaldo 5 · Francisco*

En el consumidor. Guarda el id del evento en su inbox, en la misma transacción que el efecto: la segunda vez
choca y no hace nada. Si el mismo hecho llega con otro id, lo frena la clave de negocio, como una
contribución por acción. El offset se confirma después del commit, y el inbox dura 14 días, más que los 7 de
retención del tópico.

### ¿Qué pasa si un evento llega antes que el que lo precede?

*Respaldo 6 · Francisco*

La clave de partición ordena solo dentro de su tópico, así que cada consumidor se protege. Panorama descarta
una foto del álbum más vieja que la que ya tiene. Retos cuenta contribuciones distintas: no depende del
orden. Y las cantidades nunca viajan en eventos: quien necesita el valor vigente se lo pide al dueño por gRPC.

### ¿Cómo sabe el usuario el resultado real si se le cortó la conexión?

*Respaldo 7 · Franco*

Repite el mismo pedido, con la misma identidad, y recibe el resultado guardado, sin nuevos efectos. O
consulta la operación con esa identidad. Si todavía está en curso, el pedido devuelve 202 con su estado;
nunca empieza otro intento.

### ¿Cómo se evita que el cambio de estado y la publicación del evento diverjan?

*Respaldo 8 · Francisco*

Con outbox transaccional: el evento se guarda en la misma transacción que el cambio, así que están los dos o
ninguno. El relay publica después del commit y marca cuando Kafka confirma. Si publica y no llega a marcar,
vuelve a publicar, y el inbox del consumidor descarta el duplicado.

### ¿Por qué el porcentaje puede estar desactualizado y la colección no?

*Respaldo 9 · Eugenio*

La colección se lee del dueño en el momento, porque decide qué se puede ofrecer y apartar. El porcentaje es
una proyección que arma panorama desde eventos y no decide nada. Por eso puede atrasarse: el objetivo es menos
de 5 segundos normalmente y menos de 60 en el pico.

### ¿Qué cambió respecto de la primera entrega y por qué?

*Respaldo 10 · Eugenio*

La operación sumó CONFIRMANDO y LIBERANDO, para que el recuperador sepa si liberar o completar. Las reservas
dejaron de publicarse como eventos: alcanza con la respuesta del comando. El álbum se crea por evento. Los
rankings quedaron solo en PostgreSQL. Prod pasó a una rama propia. Y sumamos traces y el verificador del
invariante. Cada cambio tiene su ADR.

### Ante un código promocional viral, ¿qué escalaría primero y qué lo impediría?

*Respaldo 11 · Francisco*

Retos escala en réplicas, pero todos los canjes del código escriben la misma fila. La escritura es corta y
condicional, y los rechazados no escriben, así que aguanta bastante. Si una fila no alcanzara, la salida son
sub-cupos: repartir el cupo en varias filas. Está diseñado, no implementado.

### ¿Cómo se sabe que lo que está en prod es lo que se probó en staging?

*Respaldo 12 · Pablo*

Promover copia el digest de la imagen: nunca se reconstruye. La rama prod recibe exactamente lo que staging
verificó durante la suite. Y verificar-prod compara los digests que están corriendo con los de Git y corre las
pruebas de humo de prod.

### ¿Qué haría un operador ante una reserva trabada y qué no puede hacer?

*Respaldo 13 · Pablo*

Inspecciona: en su vista ve las reservas con su operación y las inconsistencias clasificadas, y puede seguir
la operación en Jaeger por su correlación, incluida la retoma del recuperador. No puede liberar, transferir ni
cerrar nada: eso lo resuelven el plazo y el recuperador.

### ¿Qué decisión de diseño cambiarían si empezaran de nuevo?

*Sin diapositiva · el equipo elige una antes de la defensa*

Tres candidatas del historial, con lo que diríamos de cada una:

- **Guardar la correlación en la operación desde el principio.** El recuperador retomaba con una correlación
  nueva porque la operación no la guardaba, y justo la compensación, que es lo más importante de ver, quedaba
  en un trace suelto. Lo corregimos al final (ADR-0060); lo haríamos desde el diseño.
- **No elegir Valkey antes de medir.** En el diseño lo elegimos para los rankings y el resumen. Al
  implementarlo vimos que PostgreSQL con un índice alcanzaba, y que Valkey era un pod más por ambiente en un
  nodo al límite. No lo construimos (ADR-0059).
- **Separar prod desde la primera promoción.** Prod leía main, y los manifiestos comunes llegaban a prod con
  cada merge, sin pasar por staging. El 30 de noviembre un merge dejó prod unos 45 minutos con la
  sincronización fallida. Ahora prod lee una rama que solo escribe la promoción aprobada (ADR-0063).
