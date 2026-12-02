# Glosario

Definiciones breves y enlaces al apunte donde se desarrolla cada término. Toda definición específica de la materia debe incluir una cita trazable.

| Término | Definición |
|---|---|
| Acoplamiento | Grado de dependencia entre servicios; es bajo cuando un cambio local no fuerza cambios coordinados en sus consumidores. [T02, p. 20] Ver [Diseño de servicios](temas/diseno-de-servicios.md). |
| ADR (Architecture Decision Record) | Registro de una decisión de arquitectura significativa, es decir, costosa de cambiar o que afecta a más de un servicio. Incluye contexto, al menos dos alternativas reales, decisión y consecuencias. [E05] Ver [Segunda entrega](temas/segunda-entrega-album-arquitectura.md). |
| Análisis de dominio | Trabajo de descubrir y acordar el vocabulario, las fronteras, el modelo interno, las invariantes y los hechos relevantes del negocio antes del diseño técnico. En la primera entrega del Álbum excluye implementación y arquitectura. [E02] Ver [Primera entrega DDD](temas/primera-entrega-album-ddd.md). |
| Aggregate | Conjunto de entidades y value objects tratado como unidad y frontera de consistencia transaccional. [T03, p. 37] Ver [DDD táctico](temas/ddd-tactico-y-eventstorming.md). |
| Aggregate Root | Entidad raíz mediante la cual el exterior accede al aggregate. [T03, p. 37] |
| Anticorruption Layer (ACL) | Adaptador que traduce entre modelos y evita que el lenguaje de otro contexto contamine el propio. [T03, p. 26] En una migración traduce el modelo del monolito al del servicio nuevo y se borra cuando el monolito desaparece. [T15, p. 29] Ver [DDD estratégico](temas/ddd-estrategico.md). |
| Atributo de calidad | Requisito de calidad expresado como escenario medible, con estímulo, entorno, respuesta y medida, en lugar de un adjetivo como "escalable". [E05] |
| Backoff exponencial con jitter | Espera entre reintentos que crece exponencialmente (backoff) y se elige al azar dentro de ese tope (jitter) para desincronizar clientes; el ejemplo usa *full jitter*: `random.uniform(0, min(cap, base * 2 ** attempt))`. [T21, p. 11] Ver [Resiliencia y escalabilidad](temas/resiliencia-y-escalabilidad.md). |
| Backpressure | Mecanismo por el que un consumidor lento frena al productor: colas acotadas que rechazan o bloquean, flow control de HTTP/2 o gRPC, o el ritmo de `poll` en Kafka. Una cola sin límite solo traslada el problema a la memoria. [T21, p. 22] Dentro de una instancia se logra con worker pools, semáforos y prefetch acotado. [T18, p. 13] |
| Big-bang rewrite | Reescritura completa con un único día de corte; persigue un target móvil, tiende a crecer sin límite, no entrega valor hasta el corte y pierde el conocimiento escondido en el código viejo. [T15, p. 22] Ver [Del monolito a microservicios](temas/del-monolito-a-microservicios.md). |
| Bind mount | Montaje que presenta el mismo archivo o directorio del host dentro del mount namespace de un contenedor; el host conserva la gestión del path y de sus permisos. [T08, p. 35] [T08, p. 38] Ver [Docker CLI, redes y volúmenes](temas/docker-cli-redes-y-volumenes.md). |
| Blue/Green deployment | Estrategia que prepara un ambiente paralelo al operativo y usa un distribuidor de tráfico para decidir cuál recibe las requests. [T13, p. 41] Ver [DevOps y CI/CD](temas/devops-y-ci-cd.md). |
| Bounded Context (BC) | Límite explícito dentro del cual un modelo de dominio y su lenguaje son válidos y consistentes. [T03, p. 21] |
| Branch by Abstraction | Patrón de migración para funcionalidad usada desde adentro del monolito: se interpone una abstracción, se agrega una segunda implementación que llama al servicio nuevo, se cambia con un toggle y se borra la vieja. [T15, p. 25] |
| Bridge de Docker | Switch L2 en software que conecta interfaces `veth` de varios network namespaces; el engine agrega IPAM, rutas y reglas de NAT. [T08, p. 20] [T08, p. 21] |
| Broker de mensajes | Intermediario de la comunicación asíncrona que media en el tiempo entre emisor y receptor; la cátedra presenta RabbitMQ, Kafka y NATS. [T14, p. 6] [T14, p. 7] Ver [Comunicación asincrónica y Kafka](temas/comunicacion-asincrona-y-kafka.md). |
| Build context | Conjunto de archivos que el cliente envía al engine antes de ejecutar un Dockerfile; el build aislado solo puede acceder a ese conjunto. [T06, p. 23] Ver [Imágenes](temas/imagenes-de-contenedores.md). |
| Bulkhead | Límite de concurrencia y espera que rechaza rápidamente el exceso de trabajo para proteger la capacidad y memoria del servicio. [T09, p. 26] Ver [Comunicación síncrona](temas/comunicacion-sincrona.md). |
| Business capability | Capacidad que un contexto ofrece al negocio o a otros contextos; expresa comportamiento, no solo acceso CRUD a datos. [T02, p. 25] |
| C4 (modelo) | Vistas de arquitectura por niveles. La segunda entrega pide el nivel 1, de contexto (sistema, actores y sistemas externos), y el nivel 2, de contenedores (servicios, almacenes, broker y demás piezas desplegables). [E05] |
| Canary deployment | Despliegue que envía la nueva versión primero a un grupo de usuarios y la amplía progresivamente; limita el impacto de una falla y facilita el rollback. [T13, p. 42] En una migración, el servicio nuevo recibe el 1 %, el 10 %, el 50 %… y vuelve al 0 % si empeoran las métricas. [T15, p. 28] No es lo mismo que un release con flag: el canary reparte tráfico hacia un binario y pregunta si el deploy es saludable; la flag habilita una capacidad a una audiencia. [T22, p. 16] |
| Capability de Linux | Privilegio de kernel independiente que reemplaza el modelo de root como conjunto indivisible de permisos. [T04, p. 33] Ver [Contenedores](temas/contenedores-linux.md). |
| Carga closed-loop | Generación de carga en la que cada cliente espera la respuesta antes de enviar el pedido siguiente; la espera fija la tasa de llegada y la cantidad de clientes regula la sobrecarga. [G10] Ver [Comunicación síncrona](temas/comunicacion-sincrona.md). |
| CDC (Change Data Capture) | Técnica que lee el write-ahead log de la base y publica los cambios al broker, por ejemplo con Debezium; es una de las formas de vaciar un outbox. [T14, p. 49] En una migración engancha servicios nuevos sin modificar el monolito y sincroniza datos mientras conviven. [T15, p. 27] [T15, p. 39] Ver [Del monolito a microservicios](temas/del-monolito-a-microservicios.md). |
| cgroup | Mecanismo del kernel que contabiliza y limita recursos como CPU, memoria, PIDs e I/O para grupos de procesos. [T04, p. 16] [T04, p. 18] |
| Change coupling | Acoplamiento revelado por el historial de versiones: archivos que cambian juntos en muchos commits aunque no se importen entre sí. [T15, p. 16] |
| Chaos engineering | Provocar fallas controladas para descubrir debilidades antes que los usuarios: estado estable, hipótesis, inyección con *blast radius* acotado, observación y corrección. [T21, p. 50] |
| Child pipeline | Pipeline de GitLab generado y disparado por otro; en el monorepo del laboratorio incluye solo los servicios afectados por el cambio y propaga su resultado al padre con `strategy: depend`. [G05-MONOREPO] Ver [DevOps y CI/CD](temas/devops-y-ci-cd.md). |
| Circuit breaker | Componente que, tras un umbral de fallas, deja de llamar a una dependencia (abierto, responde 503 local), después deja pasar una prueba (semiabierto) y vuelve a cerrar si responde bien. Su apertura es un síntoma a alertar, no el problema. [T21, p. 15] [T21, p. 16] Ver [Resiliencia y escalabilidad](temas/resiliencia-y-escalabilidad.md). |
| Claim check | Patrón en el que el evento lleva un puntero (`uri`, `blobId`) al payload pesado guardado en un store, en lugar del payload mismo. [T14, p. 18] |
| CloudEvents | Especificación de la CNCF para describir eventos con atributos comunes como `id`, `source`, `type`, `specversion` y `data`, agnóstica de transporte y lenguaje; es convención de cátedra en los labs event-driven. [T14, p. 11] |
| Cohesión | Grado en que las responsabilidades de un servicio se relacionan con un propósito bien definido. [T02, p. 22] |
| Command | Intención expresada en imperativo que entra a un aggregate o contexto y puede rechazarse. [T03, p. 38] |
| Conformist | Relación en la que un contexto downstream adopta sin traducción el modelo del upstream. [T03, p. 25] |
| Consumer group | Grupo de consumidores que se reparte el trabajo: cada elemento se entrega a un solo miembro. En un stream de Valkey se espera un ACK por mensaje; en Kafka cada partición se asigna a un solo consumer del grupo, el paralelismo máximo es la cantidad de particiones y grupos distintos reciben todos los mensajes (fan-out). [T12, p. 32] [T14, p. 40] [T14, p. 42] Ver [Estado distribuido](temas/estado-distribuido.md). |
| Consumer lag | Diferencia entre el final del log y el offset de un consumer; la métrica operativa principal de un sistema asíncrono. [T14, p. 43] |
| Contenedor | Proceso del host con vistas aisladas, recursos limitados y filesystem propio; usa el kernel del host. [T04, p. 12] [T04, p. 13] |
| Context Mapping | Técnica para representar límites, dependencias, influencia y traducciones entre bounded contexts. [T03, p. 24] |
| Continuous Delivery | Práctica que agrega a CI tests de integración, performance y UAT, dejando cada artefacto listo para desplegarse sin incluir el despliegue. [T13, p. 17] |
| Continuous Deployment | Práctica que despliega automáticamente a producción todo release que pasa las pruebas; es una decisión de negocio. [T13, p. 18] |
| Continuous Integration (CI) | Ejecución automática de build y tests con cada commit y PR, con ramas de feature de vida corta. [T13, p. 16] Ver [DevOps y CI/CD](temas/devops-y-ci-cd.md). |
| Contract testing | Verificación automatizada de las expectativas entre consumidores y proveedor sin exigir un entorno integrado completo. [T02, p. 33] [T10, p. 10] Ver [Testing](temas/testing.md). |
| Copia apartada | Copia reservada temporalmente para un intento de intercambio; una oferta activa por sí sola no la aparta. [E01, p. 1] [E01, p. 2] La consigna general la define como reservada "para una oferta o un intercambio en curso" y la aparta al publicar; el conflicto está en [Dudas y conflictos](dudas-y-conflictos.md). [E03, p. 1] [E03, p. 4] |
| Copia ofrecible | Copia disponible y repetida que puede respaldar ofertas sin que eso cree reservas adicionales. [E01, p. 1] [E01, p. 2] Ver [Entrega Álbum](temas/entrega-album-2026.md). |
| Core Domain | Subdominio que contiene una diferencia competitiva y merece máxima atención de diseño. [T03, p. 20] |
| Coreografía | Coordinación sin orquestador central en la que cada servicio reacciona a eventos o invoca a otros según su rol; el flujo queda implícito. [T11, p. 37] Ver [Sistemas distribuidos](temas/sistemas-distribuidos.md). |
| correlationId / causationId | Extensiones del evento que identifican, respectivamente, el flujo de negocio completo y el evento o request que causó el actual, para reconstruir la cadena asíncrona. [T14, p. 54] El `correlationid` identifica una operación de negocio, vive días y sobrevive reintentos; el `traceId` identifica una ejecución técnica y viaja en `traceparent`. [T23, p. 34] Ver [Observabilidad](temas/observabilidad.md). |
| CQRS | Separación entre el modelo que escribe y el que se consulta. En su versión light, read models alimentados por los eventos del writer, sin Event Sourcing completo. [T14, p. 19] |
| Database View | Vista de solo lectura que expone lo que un consumidor necesita, para que el dueño pueda cambiar sus tablas internas mientras la mantenga; puente temporal al partir una base. [T15, p. 35] |
| Database Wrapping Service | Servicio puesto delante de tablas existentes para que todos accedan por su API; da dueño e interfaz a un schema heredado. [T15, p. 35] |
| Decorating Collaborator | Proxy que deja pasar la llamada al monolito y, con la respuesta, dispara comportamiento en un servicio nuevo sin modificar el monolito. [T15, p. 27] |
| Denial of wallet | Efecto de un ataque de volumen sobre un sistema con autoscaling: escala el costo junto con el ataque. Por eso el autoscaling no es una defensa y conviene capar `maxReplicas`. [T21, p. 19] [T21, p. 21] |
| DevOps | Prácticas, herramientas y filosofía de trabajo que automatizan los procesos entre el desarrollo y la puesta en producción; DevSecOps suma la seguridad como prioridad. [T13, p. 3] |
| Digest de imagen | Hash SHA256 derivado del manifiesto que permite referenciar de forma inmutable el contenido desplegado. [T06, p. 36] |
| Disponibilidad compuesta | Las dependencias en serie multiplican su disponibilidad (cinco al 99,9 % dan ≈ 99,5 %) y las réplicas independientes en paralelo la mejoran (dos al 99,9 % dan 99,9999 %). [T21, p. 8] |
| Dead-letter queue (DLQ) | Destino aparte para los mensajes que fallaron N veces, de modo que no bloqueen al resto. [T14, p. 52] |
| Deadline | Límite temporal que el cliente propaga con una llamada; evita que una operación lenta bloquee indefinidamente y extienda el fallo por la cadena. [T09, p. 12] Con timeouts locales que no bajan, la cadena sigue trabajando después de que el cliente se fue; con el deadline propagado (2 → 1,5 → 1 → 0,5 s) se cancela. [T21, p. 10] |
| DNAT | Traducción de la dirección o puerto de destino que Docker usa al publicar un puerto del host hacia un contenedor. [T08, p. 22] |
| Domain | Área de conocimiento, lenguaje y reglas del problema de negocio; no equivale al código. [T03, p. 19] |
| Domain Event | Hecho de negocio ya ocurrido, nombrado en pasado y propagable hacia otros interesados. [T03, p. 38] |
| Docker Compose | Herramienta que describe en YAML una aplicación multicontenedor con servicios, redes, volúmenes, configuración y dependencias para orquestación local. [T07, p. 3] [T07, p. 4] Ver [Docker Compose](temas/docker-compose.md). |
| Docker daemon | Servicio `dockerd` que expone la API consumida por la CLI y gestiona imágenes, redes y volúmenes antes de delegar la ejecución en `containerd` y `runc`. [T08, p. 4] |
| Drift | Divergencia entre el estado declarado y el observado. Puede ser peligrosa (un `kubectl edit` en producción), esperada (un sidecar inyectado por la plataforma, defaults del API server) o producida por otro controlador (el HPA cambiando réplicas). [T20, p. 12] [T20, p. 13] Ver [GitOps](temas/gitops-y-entrega-continua.md). |
| Dual write | Escribir en la base y publicar al broker sin una transacción compartida; una caída entre ambos pasos deja un estado inconsistente. [T14, p. 46] |
| Efecto idempotente | Resultado en el que la infraestructura puede entregar un mensaje varias veces pero el consumidor reconoce su identidad y aplica el cambio de negocio una sola vez. [T12, p. 26] |
| Entity | Objeto definido por una identidad que persiste aunque cambien sus atributos. [T03, p. 35] |
| Error budget | Falla permitida por un SLO: 100 % − SLO; con 99,9 % en 30 días, unos 43 minutos por mes. Si se agota, se frenan las funcionalidades nuevas y se prioriza la confiabilidad. [T21, p. 7] |
| Event-carried state transfer | Forma de evento que transporta el estado completo para que el consumidor no vuelva a consultar; a cambio duplica datos entre servicios. [T14, p. 17] |
| Event-Driven Architecture (EDA) | Estilo en el que los servicios emiten eventos sobre hechos ocurridos y otros reaccionan, sin que el emisor sepa quién escucha. [T14, p. 15] Ver [Comunicación asincrónica y Kafka](temas/comunicacion-asincrona-y-kafka.md). |
| Event notification | Forma de evento con payload mínimo; quien necesita más datos consulta al emisor. [T14, p. 17] |
| Expand/contract | Técnica que la segunda entrega menciona como ejemplo para desplegar migraciones de esquema y cambios de contrato sin interrumpir el servicio, explicitando su orden respecto del despliegue de los servicios. [E05] La unidad de migración la ilustra con Split Table: crear la estructura nueva y copiar los datos, mover primero las lecturas y después las escrituras, y recién al final borrar lo viejo; nunca un `RENAME` in-place. [T15, p. 36] Con flags son cuatro fases —expandir, migrar, activar la lectura por cohorte y contraer—; las tres primeras son reversibles y contraer no tiene retorno. [T22, p. 20] |
| Event Modeling | Método complementario que intercala wireframes, commands, eventos y read models en un storyboard de cambios y vistas. Fuente externa: [B01, p. 7]. |
| EventStorming | Técnica colaborativa y visual que parte de eventos de dominio para descubrir procesos, aggregates y bounded contexts. [T03, p. 41] |
| Fallback (degradación elegante) | Experiencia reducida cuando falla una dependencia, en lugar de un error: lista genérica de recomendaciones, precio cacheado, ocultar reseñas o encolar un pago. Exige definir antes qué es crítico y qué es prescindible. [T21, p. 23] |
| Feature toggle | Interruptor de configuración que permite desplegar código apagado y prenderlo después, separando el deploy del release; no revierte datos. [T15, p. 28] [T15, p. 40] Desarrollado como feature flag en [Feature flagging](temas/feature-flagging.md). [T22, p. 5] |
| Fencing token | Número estrictamente creciente entregado en cada adquisición de un lease; el recurso rechaza operaciones con un token menor al mayor observado. [T12, p. 11] |
| Generic Subdomain | Parte necesaria pero no diferenciadora que suele poder resolverse con un producto o servicio de mercado. [T03, p. 20] |
| GitOps | Modelo de operación para sistemas declarativos con cuatro principios: declarativo, versionado e inmutable, obtenido automáticamente (*pull*) y reconciliado continuamente. Un agente trae el estado deseado de Git y un reconciliador hace converger el real. [T20, p. 3] Ver [GitOps y entrega continua](temas/gitops-y-entrega-continua.md). |
| GraphQL | Lenguaje de consulta con schema tipado que permite al cliente pedir los campos necesarios; la cátedra lo orienta a BFF y frontends complejos. [T09, p. 14] [T09, p. 17] |
| gRPC | RPC tipado basado en Protocol Buffers y HTTP/2, con generación de código y streaming; se propone para comunicación interna service-to-service. [T09, p. 11] [T09, p. 17] |
| Healthcheck | Comando periódico ejecutado dentro del contenedor que informa estado `starting`, `healthy` o `unhealthy` según su código de salida; no reinicia por sí solo. [T07, p. 17] La segunda entrega pide justificar qué verifica el de cada contenedor: uno que siempre responde OK es un error de diseño. [E05] Tampoco alcanza uno al que nadie responde: "un healthcheck del que nadie depende para actuar es información, no protección". [D02] En Kubernetes, la que actúa es la liveness probe, porque el kubelet reinicia el contenedor. [T18, p. 15] |
| Idempotencia | Propiedad por la cual procesar nuevamente la misma operación o mensaje no cambia el estado final. La consigna exige ese comportamiento ante reintentos y duplicados. La cátedra modela el ciclo de vida de una clave de idempotencia y exige que el registro y el efecto compartan una frontera atómica. [E01, p. 3] [E01, p. 4] [T12, p. 19] [T12, p. 20] Ver [Estado distribuido](temas/estado-distribuido.md). |
| Imagen de contenedor | Metadata y archivos organizados en capas inmutables y reutilizables, necesarios para crear un contenedor. [T06, p. 7] Ver [Imágenes](temas/imagenes-de-contenedores.md). |
| Inbox transaccional | Tabla de identificadores de mensaje con restricción `UNIQUE` que se inserta en la misma transacción que el cambio de dominio, para detectar reentregas; es el espejo del outbox del lado consumidor. [T12, p. 21] [T14, p. 50] |
| Integration test | Prueba de la interacción mínima entre servicios o con límites como HTTP y persistencia, aislando el resto cuando corresponde. [T10, p. 7] [T10, p. 8] La cátedra también usó oralmente `functional testing` como denominación; el material escrito separa alcance e intención. [N-2026-09-11-integration-test-functional-testing] [T10, p. 9] |
| Invariante de oro | Condición que debe valer tras cualquier secuencia de operaciones, fallos, reintentos y eventos duplicados o desordenados. Exige cantidades no negativas, ninguna copia perdida ni acreditada dos veces, contenido de sobre estable, ningún intercambio completado reejecutado y ninguna copia apartada por una oferta cancelada, vencida o rechazada de forma terminal. [E03, p. 5] En la defensa final se demuestra con un verificador que corre tras una secuencia con fallos, reintentos y duplicados y comprueba, además, que la suma total de copias del sistema se conserva. [E07, p. 7] Ver [Consigna general](temas/consigna-general-album-2026.md) y [Presentación final](temas/presentacion-final-album.md). |
| Kafka | Broker basado en un log distribuido, particionado y replicado, orientado a alto throughput, historial y replay. [T14, p. 7] [T14, p. 13] [T14, p. 36] |
| Layer cache | Reutilización de capas de build; un miss invalida la capa afectada y las posteriores. [T06, p. 20] [T06, p. 21] |
| Ley de Conway | Observación de que la estructura de un sistema tiende a reflejar la estructura de comunicación de la organización. [T02, p. 24] El *Inverse Conway Maneuver* la usa a favor: diseña los equipos con la forma que se quiere para la arquitectura. [T15, p. 44] |
| Lock distribuido | Exclusión mutua entre instancias mediante un servicio compartido; necesita propietario y expiración porque la caída del proceso no lo libera. [T12, p. 9] [T12, p. 10] |
| Load shedding | Rechazar trabajo temprano y barato, descartando primero lo menos crítico, para no fallar todo por saturación; se responde 503 con `Retry-After`. [T21, p. 18] |
| Métricas DORA | Deploy frequency, lead time for changes, change failure rate y time to restore (MTTR); se miden antes y durante una migración para saber si logra su objetivo. [T15, p. 46] |
| Microservicio | Servicio con interfaz definida que puede ejecutarse, desplegarse y escalarse por separado. [T02, p. 4] [T02, p. 42] Ver [Fundamentos](temas/fundamentos-de-microservicios.md). |
| Monolito distribuido | Conjunto de despliegues separados que continúa acoplado por datos o diseño. [T02, p. 32] Servicios que se despliegan juntos y comparten base: todos los costos de la red y ninguno de los beneficios. [T15, p. 33] [T15, p. 47] |
| Monolito modular | Un solo deployable con módulos de fronteras explícitas, cada uno un bounded context con API pública y, idealmente, schema propio; paso intermedio y muchas veces destino final. [T15, p. 10] Ver [Del monolito a microservicios](temas/del-monolito-a-microservicios.md). |
| Move Foreign-Key Relationship to Code | Patrón que reemplaza una FK que cruzaría bases por un ID sin constraint, validado en código o con eventos; se pierde la integridad referencial garantizada por la base. [T15, p. 37] |
| Multi-stage build | Dockerfile con etapas separadas, donde la imagen de runtime recibe solo los artefactos copiados desde la etapa de compilación. [T06, p. 27] |
| Namespace | Vista aislada de un recurso del kernel, como procesos, red, montajes, UTS, IPC o usuarios. [T04, p. 14] |
| NATS | Broker ultraliviano con pub/sub, request-reply y queue groups; sin JetStream el mensaje se pierde si nadie está escuchando. [T14, p. 12] |
| Negative caching | Cachear también la ausencia de un dato, con un valor centinela y TTL, para no consultar la base en cada pedido de una key inexistente. [G05-CACHE] Ver [Estado distribuido](temas/estado-distribuido.md). |
| OCI | Conjunto de contratos estándar para empaquetar imágenes y ejecutar contenedores mediante runtimes intercambiables. [T04, p. 29] |
| Offset | Próxima posición a leer de un consumer, guardada aparte del log; moverla hacia atrás permite replay. [T14, p. 38] |
| Open Host Service (OHS) | Interfaz estable mediante la cual un contexto ofrece capacidades a múltiples consumidores. [T03, p. 27] |
| Orquestador | Componente que define el flujo completo, envía comandos a cada participante, decide el siguiente paso y es el único que conoce la secuencia. [T11, p. 20] |
| OverlayFS | Filesystem de unión que combina capas de solo lectura con una capa escribible y presenta una vista `merged`. [T04, p. 19] [T04, p. 21] |
| Parallel Run | Ejecución de la implementación vieja y la nueva sobre cada request, devolviendo la vieja y registrando diferencias; en *dark launching* el servicio nuevo recibe tráfico espejado sin que su respuesta llegue al usuario. [T15, p. 26] |
| Partición | Subdivisión de un topic de Kafka para paralelizar; el hash de la key elige la partición y el orden solo se garantiza dentro de ella. [T14, p. 32] [T14, p. 33] |
| Perfil de Compose (`profiles`) | Etiqueta que hace que un servicio no arranque con `docker compose up` salvo que se pida su perfil; sirve para separar experimentos o herramientas a demanda. [G10] Ver [Docker Compose](temas/docker-compose.md). |
| Pipeline | Secuencia de etapas automatizadas de CI/CD, compuestas por jobs que corren en runners, que ante una falla vuelve al inicio para corregirla. [T13, p. 27] [T13, p. 29] |
| Poison message | Mensaje que no puede procesarse por payload corrupto o bug de deserialización; reintentarlo no lo arregla y debe ir a la DLQ. [T14, p. 52] |
| Presupuesto de latencia | Reparto de la latencia objetivo de una operación entre sus pasos (llamadas en secuencia, reintentos y esperas), de modo que el peor caso no supere lo declarado. La devolución de la segunda entrega lo pidió para aceptar una oferta, cuyo p99 de 1.500 ms no cubría 4 llamadas con hasta 3 reintentos cada una. [D02] En ejecución lo impone el deadline propagado, que deja menos tiempo en cada salto. [T21, p. 10] Ver [Devolución de la segunda entrega](temas/devolucion-segunda-entrega.md). |
| Published Language | Contrato público de integración, separado del modelo interno, como OpenAPI, AsyncAPI, JSON Schema o un esquema de eventos. [T03, p. 27] |
| Punto caliente (hot spot) | Recurso que concentra escrituras concurrentes bajo carga, como un código viral, una figurita muy buscada o una oferta popular, y puede volverse cuello de botella. [E03, p. 12] |
| Push / pull (despliegue) | En push, el sistema de CI entra al clúster y aplica cambios; en pull, un agente dentro del clúster busca el estado deseado y lo reconcilia. La diferencia cambia el modelo de seguridad: pull no expone el API server ni deja kubeconfigs en los runners. [T20, p. 10] [T20, p. 11] La tercera entrega exige pull. [E06] |
| Rate limiting | Límite de requests por cliente para proteger el servicio, con token bucket (permite ráfagas, limita el promedio) o leaky bucket (salida constante); se responde 429 Too Many Requests. [T21, p. 18] En un gateway con varias réplicas el contador tiene que ser compartido y vivir fuera del gateway: con contadores locales cada réplica lleva su propia cuenta. [T24, p. 20] [T24, p. 24] |
| Readiness | Señal de que un servicio puede aceptar trabajo; en Compose, `service_healthy` permite esperar esa condición. [T07, p. 18] La versión anterior de la segunda entrega la pedía para cada servicio y consideraba un error de diseño una readiness que siempre responde OK [E04]; la versión 1.2 pide healthchecks de contenedor. [E05] |
| Redlock | Algoritmo de lock distribuido sobre N nodos independientes: el lock se obtiene con quórum, se descuenta un margen de *clock drift* para calcular su validez y se libera con un compare-and-delete por token. [G05-LOCK] Ver [Estado distribuido](temas/estado-distribuido.md). |
| Registry de imágenes | Catálogo público o privado que almacena imágenes y sus tags. [T06, p. 34] |
| REST | Estilo de API basado en recursos y verbos HTTP, habitualmente con JSON; la cátedra lo presenta como opción predeterminada para APIs públicas. [T09, p. 8] [T09, p. 17] |
| Retry budget | Tope de requests adicionales por reintentos, alrededor del 10 %; corta la carga extra de una retry storm. [T21, p. 6] [T21, p. 11] En la malla se declara como proporción del tráfico (20 % en el ejemplo); pasado el tope, el proxy devuelve el error. [T25, p. 14] |
| Retry storm / thundering herd | Multiplicación de la carga cuando varias capas reintentan (tres capas con tres intentos llevan 27 llamadas a la dependencia) y los clientes reintentan sincronizados. Se mitiga reintentando en un solo nivel, solo errores transitorios, con jitter y con budget. [T21, p. 6] [T21, p. 11] |
| Reserva huérfana | Copia que quedó apartada por una operación de intercambio trabada. La resuelven los mecanismos automáticos de recuperación; el operador solo la inspecciona, sin liberarla ni cerrar nada (RF-36). [E07, p. 6] Ver [Presentación final](temas/presentacion-final-album.md). |
| Rolling deployment | Actualización progresiva de los nodos hasta reemplazarlos todos; exige que convivan versiones retrocompatibles. [T13, p. 40] |
| RPC | Remote Procedure Call: paradigma que hace que invocar una función en otra máquina se vea como una llamada local, con transparencia de ubicación. [T11, p. 14] |
| RTO / RPO | Cuánto tiempo puede estar caído un sistema / cuántos datos puede perder. Ordenan las estrategias de recuperación: backup y restore, pilot light, warm standby y active-active, de menor a mayor costo. [T21, p. 48] |
| runc | Runtime OCI que configura aislamiento, límites, rootfs y seguridad antes de ejecutar el proceso del contenedor. [T04, p. 31] |
| Saga | Transacción de negocio que cruza servicios como secuencia de pasos locales con compensaciones ante fallas, coordinada por coreografía u orquestación y con timeouts explícitos. [T14, p. 21] [T14, p. 27] [T14, p. 28] |
| Seam | Punto por donde se puede cortar un sistema existente; se busca en dependencias del código, historial de cambios, datos de runtime y organización. [T15, p. 15] [T15, p. 17] [T15, p. 20] |
| seccomp | Mecanismo que filtra las syscalls permitidas a un proceso. [T04, p. 32] [T05, p. 48] |
| Separate Ways | Decisión de no integrar dos contextos y aceptar duplicación para preservar autonomía. [T03, p. 28] |
| Serializabilidad | Propiedad de una ejecución concurrente que produce el mismo resultado que algún orden secuencial válido de sus transacciones. [T11, p. 22] |
| Servicio real / mock | En la tercera entrega, los dos servicios implementados de verdad y evaluados / los demás servicios de la arquitectura, que respetan el contrato con respuestas fijas o simples y exponen sondas, pero igual se construyen, versionan y despliegan a los tres ambientes. [E06] Ver [Tercera entrega](temas/tercera-entrega-album-cicd-aks.md). |
| Shared Kernel | Subconjunto de modelo compartido cuya evolución requiere coordinación entre los equipos participantes. [T03, p. 28] |
| Shift-left | Cultura de devolver al desarrollador cuanto antes los errores detectados por el pipeline, antes de que el problema llegue a producción. [T13, p. 45] |
| SLI / SLA | Métrica medida, como el % de requests 2xx en menos de 300 ms / compromiso contractual con consecuencias, como un crédito si baja de 99,5 %. [T21, p. 7] |
| SLO | Objetivo de nivel de servicio para una operación crítica, como la latencia p99 al abrir un sobre o aceptar una oferta, o una disponibilidad mínima. La consigna general pide definirlos y explicar cómo se validan. [E03, p. 12] La segunda entrega pide latencia p99 y disponibilidad objetivo como supuestos de diseño justificados, y admite "best effort, sin HA". [E05] La unidad de resiliencia lo define como objetivo interno (por ejemplo, 99,9 % en 30 días) que decide cuánta resiliencia vale la pena construir. [T21, p. 7] |
| Smoke test | Prueba corta de que un despliegue es operable. En la tercera entrega, IT-37 a IT-39 verifican sondas, punto de entrada y que la versión desplegada coincida con la declarada en Git, en cada ambiente, y no cuentan para el mínimo de cinco tests de integración. [E06] |
| Split Table | Partición de una tabla usada por dos contextos en dos tablas con sus columnas respectivas; exige decidir antes el dueño de cada columna escrita. [T15, p. 36] |
| Strangler Fig | Patrón de migración que pone una capa de interceptación delante del monolito y redirige ruta por ruta hacia servicios nuevos hasta reemplazarlo; el rollback es volver a apuntar la ruta. [T15, p. 23] [T15, p. 24] En el gateway es una regla de ruteo: lo ya extraído va al servicio nuevo y el resto, al monolito. [T24, p. 8] Ver [Del monolito a microservicios](temas/del-monolito-a-microservicios.md). |
| Subdomain | Recorte del problema de negocio dentro del dominio general. [T03, p. 19] [T03, p. 22] |
| Supporting Subdomain | Parte específica y necesaria del negocio que no constituye su diferenciador principal. [T03, p. 20] |
| Tag de imagen | Puntero con nombre hacia una imagen; tags como `latest` pueden moverse y no identifican contenido de manera inmutable. [T06, p. 35] |
| Team Topologies | Tipología de equipos de Skelton y Pais: stream-aligned, dueños de un flujo de negocio de punta a punta; platform, que provee CI/CD, observabilidad e infraestructura como producto interno; y enabling, que ayudan a adoptar prácticas. [T15, p. 44] |
| Terminación gradual (graceful shutdown) | Cierre ordenado ante `SIGTERM`: drenar, finalizar o cancelar lo en curso, cerrar conexiones y ACK, y salir antes de que venza el período de gracia, tras el cual llega `SIGKILL`. [T18, p. 6] Ver [Programar microservicios para Kubernetes](temas/programar-microservicios-para-kubernetes.md). |
| Test de caracterización | Prueba que fija el comportamiento actual del borde público de la funcionalidad a extraer; el corte se permite cuando sigue verde. [T15, p. 11] [T15, p. 20] |
| Test double | Sustituto usado durante una prueba: un stub devuelve respuestas fijas, un mock además verifica interacciones y un fake implementa comportamiento real simplificado. [T10, p. 6] |
| tmpfs | Filesystem residente en RAM, efímero y contabilizado contra el límite de memoria del contenedor; se usa para secretos o temporales que no deben persistir. [T08, p. 39] |
| Topic | Agrupación lógica de eventos del mismo tipo en Kafka; no es una cola, porque los eventos permanecen según la retención y cada consumidor lleva su offset. [T14, p. 32] |
| Transactional Outbox | Patrón que persiste el cambio de negocio y el evento pendiente en una transacción local para evitar el dual write; un relay los publica después con garantía at-least-once. [T14, p. 47] [T14, p. 48] También en la fuente externa [B01, p. 11]. Ver [Comunicación asincrónica y Kafka](temas/comunicacion-asincrona-y-kafka.md). |
| Two-Phase Commit (2PC) | Protocolo de commit atómico con fase de preparación, que persiste la intención y bloquea recursos, y fase de decisión del coordinador; es bloqueante y tiene un punto único de falla. [T11, p. 29] |
| Ubiquitous Language | Vocabulario preciso construido y usado por negocio y desarrollo dentro de un bounded context. [T03, p. 14] [T03, p. 17] |
| Valkey | Motor de datos in-memory, distribuido y open source, fork de Redis 7.2.4 bajo BSD-3-Clause y gobernanza de la Linux Foundation. [T12, p. 7] |
| Value Object | Objeto sin identidad propia, definido por sus atributos y normalmente inmutable. [T03, p. 36] |
| Volumen nombrado | Almacenamiento gestionado por Docker fuera de la unión OverlayFS y desacoplado del ciclo de vida del contenedor. [T08, p. 35] [T08, p. 37] |
| Whiteout | Marca en la capa superior de OverlayFS que oculta un archivo de una capa inferior sin modificar esa capa. [T04, p. 21] [T05, p. 50] |
| YAML anchor y merge key | `&nombre` define un nodo reutilizable, `*nombre` lo referencia y `<<:` copia sus claves en un mapa, en un solo nivel; lo resuelve el parser antes que Compose. [G10] |

## Kubernetes

Ver [Kubernetes — Parte 1](temas/kubernetes-parte-1.md) y [Kubernetes — Parte 2](temas/kubernetes-parte-2.md) para el desarrollo y las comparaciones; autoscaling y disponibilidad en [Resiliencia y escalabilidad](temas/resiliencia-y-escalabilidad.md), y Helm y ArgoCD en [Helm](temas/helm.md) y [GitOps](temas/gitops-y-entrega-continua.md).

| Término | Definición |
|---|---|
| Pod | Unidad mínima administrada por Kubernetes: uno o más contenedores que se ejecutan en un mismo nodo; su reemplazo tiene otro UID. [T16, p. 10] |
| Plano de control | Componentes que coordinan el estado deseado del clúster mediante la API. [T16, p. 6] [T16, p. 7] |
| kubelet | Agente del nodo que observa los Pods asignados y mantiene sus contenedores en ejecución. [T16, p. 9] |
| etcd | Almacén que persiste los datos de la API de Kubernetes. [T16, p. 8] |
| Requests / limits | Demanda de recursos considerada al elegir nodo / restricciones durante la ejecución del contenedor. [T16, p. 16] |
| Startup / readiness / liveness probe | Pruebas de arranque, preparación para tráfico y necesidad de reinicio, respectivamente. [T16, p. 20] Una liveness que devuelve siempre OK no protege: la corrección de la tercera entrega la marcó como parcial y sugirió medir el lag del event loop o el heartbeat de los consumidores, sin depender de servicios externos. [D03] [E06] |
| Environment protegido (GitLab) | Ambiente de despliegue de GitLab que restringe quién puede ejecutar los jobs que lo apuntan y puede exigir aprobaciones de personas determinadas. `E06` lo acepta como mecanismo de aprobación manual a `prod`. [E06] La corrección de la tercera entrega lo sugirió porque un job `when: manual` lo podía ejecutar cualquier Maintainer, incluido el autor del cambio. [D03] |
| Init container | Contenedor de preparación; los init comunes se ejecutan en orden y deben terminar con éxito antes de las aplicaciones. [T16, p. 17] |
| Sidecar nativo | Auxiliar que permanece activo, declarado en `initContainers` con `restartPolicy: Always`. [T16, p. 17] |
| Deployment | Recurso que gestiona ReplicaSets y actualizaciones declarativas; cambiar su template inicia un rollout. [T16, p. 26] [T16, p. 29] |
| ReplicaSet | Mantiene una cantidad de Pods; cambiar su template no actualiza los existentes. [T16, p. 28] [T16, p. 29] |
| StatefulSet | Mantiene identidad estable por Pod, con ordinal y nombre; puede crear PVCs propios mediante `volumeClaimTemplates`. [T16, p. 33] |
| DaemonSet | Mantiene un Pod por nodo elegible según selector, afinidad y tolerations. [T16, p. 31] |
| Job / CronJob | Tarea hasta completar éxitos previstos / creación programada de Jobs; CronJob exige tareas idempotentes ante posibles duplicados. [T16, p. 37] [T16, p. 38] |
| Reconciliación | Bucle que compara estado observado y deseado y actúa para acercarlos; la convergencia no es instantánea ni incondicional. [T16, p. 40] [T16, p. 41] |
| ServiceAccount | Identidad de una aplicación ante la API, separada de la autorización de sus permisos. [T16, p. 53] |
| Admisión | Etapa posterior a autenticación y autorización que puede modificar o rechazar solicitudes antes de persistir el objeto. [T16, p. 54] |
| Namespace de Kubernetes | Ámbito de nombres y organización de recursos; por sí solo no aísla seguridad ni red, y es distinto de un namespace de Linux. [T16, p. 13] [T16, p. 56] |
| CNI (Container Network Interface) | Estándar por el que el runtime invoca un plugin de red que conecta al Pod y le asigna IPs; el plugin decide entre ruteo nativo y overlay. [T17, p. 5] [T17, p. 6] |
| Service | Acceso estable a un conjunto de Pods elegido por selector, independiente de sus IPs y su ciclo de vida; da un destino, no permisos. [T17, p. 7] [T17, p. 10] |
| ClusterIP | IP virtual interna de un Service; `iptables`/`nftables` reparten por conexión, no por solicitud HTTP. [T17, p. 7] [T17, p. 17] |
| Service headless | Service con `clusterIP: None`: sin IP virtual ni proxy, el DNS devuelve las IPs de los Pods y el cliente elige. [T17, p. 17] |
| NodePort / LoadBalancer / ExternalName | Puerto publicado en los nodos (30000–32767 por defecto) / exposición mediante un proveedor o controlador, normalmente sobre NodePorts / CNAME externo sin proxy. [T17, p. 19] |
| EndpointSlice | Objeto que lista direcciones y puertos de los backends de un Service; reemplaza a la API Endpoints, deprecada desde v1.33. [T17, p. 9] |
| kube-proxy | Componente de cada nodo que programa IP virtual, NAT y balanceo de los Services a partir de Services y EndpointSlices; no conecta Pods entre sí. [T17, p. 14] |
| CoreDNS | Implementación habitual del DNS del clúster, que resuelve Services por nombre (`svc.ns.svc.cluster.local`). [T17, p. 10] [T17, p. 16] |
| Ingress / IngressClass | Reglas HTTP/S por host y path hacia Services / clase que asocia esas reglas a un controlador; sin controlador no hay tráfico. [T17, p. 21] [T17, p. 22] |
| Gateway API | Modelo de entrada L4/L7 con GatewayClass, Gateway y HTTPRoute, recomendado para nuevos despliegues; requiere CRDs e implementación instalados. [T17, p. 8] [T17, p. 23] La `HTTPRoute` resuelve el ruteo; identidad, límites y registro son políticas que agrega cada implementación. [T24, p. 5] |
| NetworkPolicy | Reglas L3/L4 aditivas que aíslan tráfico de los Pods seleccionados; solo tienen efecto si la red las aplica. [T17, p. 25] |
| PersistentVolume (PV) | Recurso de almacenamiento con ciclo de vida independiente de los Pods; los datos viven en el backend. [T17, p. 29] [T17, p. 30] |
| PersistentVolumeClaim (PVC) | Solicitud de almacenamiento por tamaño, modo de acceso y clase, que el Pod referencia sin conocer el backend. [T17, p. 33] |
| StorageClass | Clase de almacenamiento con provisioner, parámetros, reclaim policy y modo de vinculación; permite aprovisionamiento dinámico. [T17, p. 35] |
| Modos de acceso (RWO, ROX, RWX, RWOP) | Alcance de lectura/escritura de un volumen por nodo o por Pod; no son permisos. [T17, p. 31] |
| Reclaim policy | Qué pasa con el almacenamiento al eliminar el PVC: `Retain`, `Delete` (predeterminada en PV dinámicos) o `Recycle`, deprecada. [T17, p. 31] |
| CSI | Interfaz estándar que permite a un driver de almacenamiento, instalado aparte, aprovisionar volúmenes sin modificar Kubernetes. [T17, p. 36] |
| Operator | Recurso personalizado registrado con un CRD más un controlador que reconcilia tareas específicas de una aplicación. [T17, p. 39] [T17, p. 40] |
| ConfigMap | Datos de configuración no confidenciales, hasta 1 MiB, consumidos como variables, argumentos, archivos o vía API. [T17, p. 41] [T17, p. 42] |
| Secret | Objeto para datos confidenciales; Base64 no es cifrado y su protección depende de RBAC y del cifrado *at rest*. [T17, p. 49] [T17, p. 51] |
| Minikube | Cluster local de un solo nodo que cumple los roles de control plane y worker; con el driver Docker, el nodo es un contenedor y los Pods corren con containerd. [G08] |
| AKS (Azure Kubernetes Service) | Kubernetes gestionado por Azure: el control plane queda fuera de los nodos y la nube crea IPs públicas y discos cuando un Service o un PVC los piden. Es el cluster del TP. [G09] Ver [Kubernetes en AKS](temas/kubernetes-en-aks.md). |
| Envoy Gateway | Implementación de Gateway API instalada con Helm en el cluster del TP; la `GatewayClass` `eg` le asigna los Gateway. [G09] |
| PodDisruptionBudget (PDB) | Recurso que limita cuántas réplicas pueden bajarse a la vez por interrupciones voluntarias; sin él, el drenado de un nodo puede bajar todas. [T21, p. 26] Ver [Resiliencia y escalabilidad](temas/resiliencia-y-escalabilidad.md). |
| `topologySpreadConstraints` / `podAntiAffinity` | Reglas para repartir réplicas por zona o nodo (`maxSkew`, `topologyKey`) / para no ubicarlas en el mismo nodo. Con `DoNotSchedule`, si falta capacidad el Pod queda `Pending`. [T21, p. 27] |
| Clase QoS | BestEffort (sin requests ni limits), Burstable y Guaranteed (requests = limits); según la lámina, define el orden de desalojo cuando el nodo se queda sin recursos. [T21, p. 28] |
| PriorityClass | Prioridad de un Pod que le permite desplazar (*preempt*) a otros de menor prioridad; separa servicios críticos, batch y Pods de relleno. [T21, p. 28] |
| HPA (Horizontal Pod Autoscaler) | Ajusta réplicas con `ceil(réplicas × métrica_actual / objetivo)`, entre un mínimo y un máximo; requiere requests de CPU y puede usar métricas de recurso, por Pod o externas. [T21, p. 32] [T21, p. 33] |
| VPA (Vertical Pod Autoscaler) | Recomienda (`Off`) o aplica (`Initial`, `Auto`) requests y limits; no se combina con un HPA sobre la misma métrica. [T21, p. 34] |
| KEDA | Escalado por eventos (lag de Kafka, colas, Prometheus, cron), incluso hasta cero, mediante un `ScaledObject` que crea y gestiona un HPA. [T21, p. 35] |
| Cluster Autoscaler / Karpenter | Ajusta los grupos de nodos existentes / elige el tipo de instancia según los Pods pendientes; aprovisionar un nodo toma minutos. [T21, p. 36] |
| Helm | Gestor de paquetes para Kubernetes: instala, actualiza y administra aplicaciones empaquetadas como charts. [T19, p. 4] Ver [Helm](temas/helm.md). |
| Chart / release (Helm) | Paquete con los recursos configurables de una aplicación (`Chart.yaml`, `values.yaml`, `templates/`) / instalación concreta y versionada de un chart, que permite rollback. [T19, p. 5] [T19, p. 8] |
| ArgoCD | Control plane GitOps orientado a aplicaciones, con `argocd-server`, `repo-server`, `application-controller`, Redis y ApplicationSet Controller. Si cae, las aplicaciones siguen corriendo pero se pierden la sincronización y la detección de drift. [T20, p. 16] [T20, p. 19] [T20, p. 20] Ver [GitOps](temas/gitops-y-entrega-continua.md). |
| Application / ApplicationSet (ArgoCD) | Recurso que une una fuente (repo, revisión, path) con un destino (clúster, namespace) y su `syncPolicy` / generador de Applications a escala, por clúster o namespace. [T20, p. 17] [T20, p. 19] En la tercera entrega, una por ambiente, que debe quedar *Synced* y *Healthy*. [E06] |
| Self-heal (ArgoCD) | Opción de `syncPolicy.automated` por la que ArgoCD revierte un cambio manual sobre un recurso gestionado; sin ella, el cambio queda marcado *OutOfSync*. [T20, p. 17] [E06] Sin una política de incidentes puede revertir cambios necesarios durante una emergencia. [T20, p. 14] |
| Flux | Herramienta GitOps formada por una CLI y controladores independientes (GitOps Toolkit: `source`, `kustomize`, `helm`, `notification`, image automation) que reconcilian CRDs. [T20, p. 23] [T20, p. 24] |

## Borde, malla, observabilidad y feature flags

Ver [API Gateway](temas/api-gateway.md), [Service mesh](temas/service-mesh.md), [Observabilidad](temas/observabilidad.md) y [Feature flagging](temas/feature-flagging.md).

| Término | Definición |
|---|---|
| API gateway | Único punto de entrada al sistema: el cliente conoce una sola dirección y el gateway decide, sobre cada request, a dónde va, quién es, cuánto puede pedir y qué queda registrado. Lo que necesita datos del negocio queda en los servicios. [T24, p. 4] [T24, p. 28] |
| Tráfico norte-sur / este-oeste | El que entra desde Internet al sistema, que pasa por el gateway / el que va de un servicio a otro, que el gateway no ve y que cubre la malla. [T24, p. 5] [T24, p. 26] |
| BFF (Backend for Frontend) | Un gateway por tipo de cliente (móvil, web, socios), a cargo del equipo que hace ese cliente. [T24, p. 11] También puede evaluar flags para el browser. [T22, p. 4] |
| Agregación (gateway) | Armar una respuesta a partir de varias llamadas a servicios; si uno no responde, la pantalla entera espera. [T24, p. 10] |
| Autenticación / autorización | Quién es / si puede hacer esto. En el borde, sin token se responde 401 y sin permiso, 403. [T24, p. 13] |
| OAuth 2.0 / OIDC | Protocolos con los que el usuario inicia sesión ante un proveedor de identidad y la app obtiene un access token; el gateway solo ve un request con un token. [T24, p. 14] |
| IdP (proveedor de identidad) | Quien emite y firma los tokens, por ejemplo Google. [T24, p. 14] |
| JWT | Token con encabezado, contenido (claims `iss`, `sub`, `scope`, `exp`) y firma. El gateway verifica la firma con la clave pública del proveedor (JWKS); si alguien cambia un claim, la firma deja de coincidir y se responde 401. [T24, p. 15] |
| Introspección | Validar un token preguntándole al proveedor de identidad, en lugar de validarlo localmente con la firma. [T24, p. 16] |
| Scope | Permiso que trae el token y que la política de la ruta exige según el método, como `pedidos:read` para `GET`. Autoriza por tipo de operación, no por recurso. [T24, p. 18] |
| `X-User-Id` | Header interno con el que el gateway le pasa al servicio la identidad que sacó del token. Vale solo si el gateway descarta el que llega de afuera y si la malla impide que lo invente otro servicio. [T24, p. 17] [T24, p. 27] [T25, p. 10] |
| Access log | Registro por request del borde: quién, método y path, código y duración. [T24, p. 21] |
| Service mesh (malla de servicios) | Capa en la que cada llamada entre servicios pasa por dos proxies, que resuelven fuera del código la identidad, el cifrado y los reintentos, con la misma política para todos. [T25, p. 5] [T25, p. 20] |
| Proxy sidecar | Segundo contenedor del Pod por el que pasa todo el tráfico de la app; las reglas de red del Pod desvían las llamadas sin cambiar el código. [T25, p. 4] [T25, p. 5] |
| Control plane / data plane | El control plane define y distribuye políticas, lento y auditado; el data plane las aplica en cada operación. En la malla, el control plane reparte la política y firma certificados, y el data plane son los proxies. [T25, p. 5] [T25, p. 6] [T25, p. 8] En flags, el control plane publica reglas versionadas y el data plane las evalúa en memoria. [T22, p. 8] |
| mTLS | TLS mutuo: los dos extremos presentan un certificado, así que cada uno sabe con quién habla. En la malla lo hacen los proxies y la app sigue hablando HTTP con el suyo. [T25, p. 7] |
| SPIFFE ID | Identidad de un workload con la forma `spiffe://<dominio de confianza>/ns/<namespace>/sa/<ServiceAccount>`, que va en un certificado firmado por el control plane, con vencimiento a las 24 h y renovación automática. [T25, p. 8] |
| PeerAuthentication | Recurso de Istio que fija el modo de mTLS (`PERMISSIVE` o `STRICT`) con que un workload acepta conexiones. [T25, p. 9] |
| AuthorizationPolicy | Recurso de Istio que declara qué identidades pueden llamar a un servicio; el resto recibe 403 en el proxy. [T25, p. 10] |
| Outlier detection | El proxy que llama deja de enviarle por un tiempo a un Pod que acumula errores (5 errores, 30 s en el ejemplo) y después vuelve a probar, con un tope de cuántos puede expulsar. [T25, p. 15] |
| Ambient / ztunnel / waypoint | Modo de Istio sin sidecar: un `ztunnel` por nodo hace L4 (cifrado, identidad, autorización por identidad, métricas de TCP) y un waypoint, proxy L7 aparte y opcional, interpreta HTTP para quien lo necesita. [T25, p. 18] [T25, p. 19] |
| Observabilidad | Medida de qué tan bien pueden inferirse los estados internos de un sistema a partir de sus salidas externas; en microservicios esas salidas son logs, métricas y trazas. [T23, p. 5] |
| Log estructurado | Evento en JSON con `timestamp` en UTC, `level`, `service`, `traceId`, un `message` de texto fijo y las variables de negocio en `data`. [T23, p. 9] |
| Wide event | Un solo evento rico por operación, con todo el contexto y filtrable por cualquier dimensión, en lugar de muchos logs chicos. En OpenTelemetry, los atributos de un span son un wide event. [T23, p. 10] [T23, p. 11] |
| Counter / gauge / histogram | Tipos de métrica: solo sube y se mira con `rate()` / sube y baja / cuenta valores por rangos y da los percentiles. [T23, p. 12] |
| Cardinalidad | Cantidad de series que genera una métrica: una por cada combinación de valores de labels. Por eso `userId`, `orderId` o `traceId` no van como labels. [T23, p. 13] [T22, p. 33] |
| Percentil (P50, P95, P99) | Valor por debajo del cual queda ese porcentaje de los requests; P50 es la mediana y P99 muestra el peor 1 % de las experiencias, que el promedio esconde. [T23, p. 15] [T23, p. 16] |
| RED / USE | RED mide un servicio como lo ve el usuario: *rate*, *errors*, *duration*. USE mide un recurso: *utilization*, *saturation*, *errors*. La alerta salta por RED y se investiga con USE. [T23, p. 17] |
| Prometheus | Sistema de métricas con modelo pull: va a buscar `/metrics` a cada servicio cada `scrape_interval` y se consulta con PromQL. [T23, p. 18] |
| Grafana | Visualización y alertas sobre varios backends (Prometheus, Loki, Tempo, Jaeger); no guarda datos. [T23, p. 19] |
| Trace / span | Vista de punta a punta de una solicitud / unidad de trabajo dentro de un servicio. Los spans tienen parent y forman el árbol causal; el ancho es la duración. [T23, p. 20] [T23, p. 21] |
| `traceparent` (W3C Trace Context) | Header estándar que propaga versión, trace-id, parent-id y flags entre servicios, también en los headers de un mensaje. Un servicio sin instrumentar corta la traza. [T23, p. 22] |
| OpenTelemetry / OTLP | Estándar de instrumentación con SDK y auto-agente: se instrumenta una vez y se cambia de backend por configuración / su protocolo de transporte. [T23, p. 24] [T23, p. 25] |
| OTel Collector | Intermediario que recibe la telemetría, la procesa (sampling, enriquecimiento, filtrado, batching) y la exporta a varios backends; desacopla a los servicios del backend. [T23, p. 26] |
| Exemplar | El trace ID que Prometheus guarda junto a una muestra de la métrica; permite saltar de la alerta a la traza. [T23, p. 29] |
| Span link | Span que apunta a otra traza; une, por ejemplo, la compensación que dispara un job con la operación original. [T23, p. 34] |
| Feature flag | Decisión configurable que elige comportamiento en ejecución, con un toggle point, un evaluador y una configuración (variantes, audiencia, porcentaje y fallback). [T22, p. 4] [T22, p. 5] |
| Toggle point | Lugar del código donde cambia el comportamiento según la flag. [T22, p. 4] |
| Cohorte / stickiness | Grupo de unidades que recibe la misma variante / propiedad por la que la misma unidad recibe la misma variante entre requests, lograda con `hash(salt + clave) mod N`. [T22, p. 4] [T22, p. 11] |
| Tenant | La tienda o cliente que usa el sistema; en el caso de la clase, la unidad de asignación de la flag. [T22, p. 4] |
| Flag de release / experimento / operacional / entitlement | Liberar código gradualmente / comparar variantes con asignación estable / apagar trabajo costoso o riesgoso / habilitar una capacidad por plan o cliente, que el servidor debe autorizar igual. [T22, p. 7] |
| Kill switch | Flag operacional para apagar algo en un incidente; necesita un objetivo medido de propagación y una ruta de emergencia independiente y ensayada. [T22, p. 24] [T22, p. 29] |
| Exposición | Que la variante se haya ejecutado de verdad, a diferencia de haber sido evaluada: abrir la pantalla no es confirmar el checkout. [T22, p. 6] [T22, p. 31] |
| Guardrail (rollout) | Condición que hay que cumplir para pasar a la etapa siguiente de un rollout, y regla que lo pausa o revierte ante degradación. [T22, p. 36] |
| Shadow traffic | Copia de operaciones hacia el camino nuevo para ver qué haría, aislando sus efectos. [T22, p. 16] |
| OpenFeature | API estándar de evaluación de flags que desacopla el código del proveedor. [T22, p. 17] |
