# Presentación final del TP: qué mostrar y qué justificar

## Propósito y fuente

`E07` es la guía oficial de la cátedra para la defensa final del Álbum 2026. No reemplaza las consignas: ordena lo que piden según cómo se evalúa. [E07, p. 1] El PDF se generó el 2026-11-30, después de la [tercera entrega](tercera-entrega-album-cicd-aks.md) y de su [devolución](devolucion-tercera-entrega.md).

Remite a dos archivos por nombre. `consigna-funcional.md` corresponde a los [requerimientos funcionales](entrega-album-2026.md) (`E01`, incorporada como PDF v1.1). Las secciones que cita (4, 6, 7 y 8), los RF y los 16 escenarios coinciden con esa versión. [E01, p. 5] [E01, p. 6] `criterios-evaluacion.md` sigue sin incorporar. [E07, p. 1]

## La idea central

La defensa no es un recorrido por el código ni por los documentos. Es una demostración con argumentos: el sistema corre en AKS, se lo hace fallar a propósito y se explica por qué el diseño resiste. [E07, p. 1]

El mensaje que tiene que quedar: cada dato tiene un único dueño; las operaciones distribuidas se coordinan con reserva, confirmación y compensación; todo es idempotente. Por eso una copia nunca se pierde, no se duplica y no queda apartada para siempre. [E07, p. 1]

## Condición previa: sin esto no se evalúa

| Requisito | Qué hay que poder mostrar |
|---|---|
| RNF-01 | Pipeline que compila y corre tests unitarios y funcionales en cada cambio |
| RNF-02 | Despliegue automático a `staging` |
| RNF-03 | Tests de integración en `staging` que detienen la promoción si fallan |
| RNF-04 y RNF-05 | Producción en AKS, alcanzada solo por el pipeline; una demo con docker compose no cuenta |
| RNF-06 | Login real con Google (OAuth 2.0/OIDC), sin `userId` por header ni login simulado |
| Tercera entrega | GitOps pull con ArgoCD: el pipeline nunca hace `kubectl apply` ni `helm upgrade` |

Fuente: [E07, p. 2]. Además, en la entrega final **todos los servicios son reales** (no valen mocks) y toda la funcionalidad es demostrable, sin partes "solo diseño". [E07, p. 2] Coincide con lo que adelantaba `E06`. [E06]

## Rúbrica y reparto del tiempo

| Criterio | Peso | Qué se busca |
|---|---:|---|
| Fronteras y arquitectura | 20 % | Context map, un único dueño por dato, ninguna base escribible compartida |
| Modelo de dominio | 15 % | Glosario consistente, agregados e invariantes; figurita, copia, disponible y apartada |
| Coordinación distribuida | 20 % | Intercambio con reserva, confirmación, rechazo, compensación y recuperación |
| Idempotencia y consistencia | 20 % | Reintentos, duplicados, fuera de orden; fuerte frente a eventual |
| Observabilidad y demo | 15 % | Escenarios reproducibles, traces de éxito y de fallo, invariante de oro |
| Justificación | 10 % | Decisiones explícitas y coherentes |

Fuente: [E07, p. 3]. Es la misma tabla de la [consigna general](consigna-general-album-2026.md#rúbrica) [E03, p. 13], no la de `E01`. El cambio respecto de lo que registraba la wiki está en [Dudas y conflictos](../dudas-y-conflictos.md).

**El 60 % está en fronteras, coordinación e idempotencia**, y ahí va la mayor parte del tiempo. Un ranking elegante o un servicio extra no suman, y restan si debilitan el tratamiento de fallos. [E07, p. 3]

| Bloque, para 25 a 30 minutos | Tiempo |
|---|---:|
| Arquitectura y fronteras | 4 min |
| Dominio: copia, disponible, apartada, ofrecible | 3 min |
| Coordinación: intercambio feliz, fallo y recuperación | 8 min |
| Idempotencia y concurrencia | 5 min |
| Observabilidad: trace e invariante de oro | 3 min |
| CI/CD, GitOps y rollback, con evidencia | 3 min |
| Decisiones y cierre | 2 min |

Fuente: [E07, p. 3] [E07, p. 4].

## Criterio por criterio

### Fronteras y arquitectura (20 %)

**Mostrar:** el diagrama de contenedores (C4 nivel 2) con la trazabilidad de cada bounded context a su servicio, de la primera a la segunda entrega. También la tabla de propiedad de datos, con un único escritor por dato, y las proyecciones de solo lectura: porcentaje, rankings y retos, quién las materializa, desde qué eventos y con cuánto atraso aceptable. [E07, p. 4]

**Responder:**

- Por qué se cortaron así los servicios. La respuesta fuerte sale de la sección 4 de `E01`: lo que tiene que ser correcto al instante (cantidades, sobres, resultado de ofertas e intercambios) vive junto a su invariante, y lo que puede demorar (porcentaje, retos, rankings, notificaciones) queda detrás de eventos. [E07, p. 4] [E01, p. 5]
- Quién posee las cantidades y quién coordina el intercambio, y por qué no son el mismo. [E07, p. 4]
- Qué sigue funcionando sin el broker. [E07, p. 4]
- Cualquier desvío respecto de los contextos de la primera entrega. [E07, p. 4]

**Error clásico:** una base compartida, o un servicio que lee la base de otro. Es el mayor descuento del criterio. [E07, p. 5]

### Modelo de dominio (15 %)

**Mostrar:** la diferencia entre figurita (tipo del catálogo), copia (unidad poseída), disponible, apartada y ofrecible, y las fórmulas: [E07, p. 5]

```text
poseídas   = disponibles + apartadas
repetidas  = max(poseídas - 1, 0)
ofrecibles = max(disponibles - 1, 0)
```

Publicar una oferta no aparta la copia, y una copia ofrecible puede respaldar varias ofertas. La copia se aparta recién cuando una aceptación inicia el intento de intercambio. [E07, p. 5] Es la semántica de `E01`. [E01, p. 2] [E01, p. 3]

**Responder:** qué agregado sostiene cada regla. Si una regla no la garantiza un solo agregado, como "una copia nunca se acredita a dos usuarios", qué la sostiene en su lugar: la saga, la reserva o la idempotencia. También por qué los agregados tienen ese tamaño. El glosario tiene que ser el mismo en el código, los endpoints, los eventos, la presentación y la primera entrega. [E07, p. 5]

### Coordinación distribuida (20 %)

La guía lo llama el corazón técnico: hay que poder explicarlo sin leer. [E07, p. 5]

**Mostrar:** [E07, p. 5] [E07, p. 6]

- la máquina de estados completa del intercambio: estados, quién dispara cada transición, timeouts y compensaciones;
- el estilo, orquestado o coreografiado, con la alternativa descartada;
- el flujo: aceptación → apartar la copia de A → apartar la de B → revalidar (¿la oferta sigue activa?, ¿las copias siguen elegibles y apartadas?) → transferir → liberar o confirmar;
- los dos caminos de falla: **rechazo** (no se pudo apartar) y **compensación** (se apartó una y falló la otra);
- la **recuperación**: quién detecta una operación trabada, cómo la reanuda o la compensa y por qué no duplica efectos.

| Escenario en vivo | Qué tiene que verse |
|---|---|
| 3. Intercambio 1:1 exitoso | Las dos copias transferidas una sola vez |
| 5. Interrupción con una copia apartada | No se confirma y la reserva se libera |
| 6. Interrupción con ambas apartadas | Se completa una sola vez, o se liberan las dos |
| 7. Respuesta perdida con la operación completada | Una consulta posterior revela el resultado real, sin reejecutar |
| 12. Vencimiento o cancelación contra aceptación | Un único resultado: intercambio completo u oferta cerrada, nunca ambos |

Fuente: [E07, p. 6].

**Responder:** qué pasa si el orquestador se cae justo después de apartar la primera copia y qué impide que una copia quede apartada indefinidamente. Ante una reserva huérfana, el operador **solo inspecciona**: no libera ni cierra nada, porque eso lo resuelven los mecanismos automáticos (RF-36). [E07, p. 6]

### Idempotencia y consistencia (20 %)

**Mostrar:** [E07, p. 6] [E07, p. 7]

- **En la API:** la misma clave da el mismo resultado. Dónde se guarda la clave, con qué alcance y por cuánto tiempo.
- **En los consumidores:** el mismo evento entregado dos veces no cambia nada (escenario 8).
- **Fuera de orden:** qué orden garantiza la clave de partición y qué pasa si igual llega un evento desordenado (escenario 9).
- **Concurrencia:** dos aceptaciones simultáneas de la misma oferta (escenario 11), dos ofertas respaldadas por la misma copia (escenario 4) y el último uso de un código promocional (escenario 15). Hay que mostrar el mecanismo (bloqueo optimista, restricción única u operación condicional) y aclarar que no depende de la memoria de una instancia.
- **Fuerte frente a eventual, dato por dato:** tras abrir un sobre, la colección es correcta al instante y el porcentaje o el reto se actualizan después (escenario 10).

**Responder:** por qué el porcentaje puede ser eventual y las cantidades no; qué pasa si se publica el evento y falla la base, o al revés (outbox transaccional u otro mecanismo de reparación); cuánto se guardan las claves de idempotencia y qué pasa cuando expiran. [E07, p. 7]

**Para la demo:** disparar tres veces en paralelo la misma apertura de sobre y mostrar que las copias se acreditaron una sola vez. [E07, p. 7]

### Observabilidad y demo (15 %)

**Mostrar:** [E07, p. 7]

- un `traceId` o `correlationId` que atraviesa llamadas síncronas y eventos, para una apertura de sobre y para un intercambio;
- dos traces del mismo intercambio, uno exitoso y uno fallido o compensado; el fallo es lo que más se valora;
- el **invariante de oro** verificado: una corrida con fallos, reintentos y duplicados, seguida de un chequeo de que no hay cantidades negativas ni copias perdidas o duplicadas, y de que la suma total de copias se conserva;
- la vista del operador: ofertas activas, copias apartadas con su operación y las inconsistencias detectadas (RF-33 a RF-35).

**Reproducibilidad:** un tercero tiene que poder repetir los 16 escenarios siguiendo el README, sobre AKS, autenticándose con Google y con datos precargados para al menos dos usuarios. [E07, p. 7]

Cómo armar la traza y qué atributos llevan los spans está en [Observabilidad](observabilidad.md).

### Justificación (10 %)

Cada decisión significativa necesita un ADR con al menos dos alternativas reales descartadas y su motivo. [E07, p. 7] Las más probables en la defensa: recorte de servicios; estilo de comunicación; broker y clave de partición; coordinación del intercambio; estrategia de idempotencia; publicación confiable de eventos; motor de persistencia de las cantidades; organización de ambientes; despliegue y promoción; y observabilidad. [E07, p. 7] [E07, p. 8]

"Porque corre en Kubernetes" y "es la que conocemos" no son justificaciones. [E07, p. 8]

## CI/CD y GitOps

No tiene peso propio, pero es condición de entrega y se pide en vivo. [E07, p. 8] Son tres demostraciones:

1. **Un cambio llega a producción:** push → CI (build, lint, tests unitarios y funcionales con más de 80 % de cobertura) → imagen inmutable → commit al estado deseado → ArgoCD sincroniza `dev` → `staging` → tests de integración → aprobación manual → `prod`.
2. **Un fallo detiene la promoción:** un test roto, o un test de integración que falla, y la prueba de que `prod` no cambió.
3. **Rollback por Git:** `git revert` del cambio de versión y ArgoCD convergiendo. Un rollback con `kubectl` o `helm` no cuenta.

Fuente: [E07, p. 8].

**Una imagen, muchos ambientes:** lo que corre en `prod` es exactamente lo que se probó en `staging`, con el mismo digest o tag inmutable, sin `latest` y sin reconstruir. Tampoco lleva código ni endpoints de testing, y los ambientes se diferencian solo en configuración y datos. También hay que poder mostrar que el pipeline no tiene credenciales de administración del cluster, que un cambio manual se revierte (self-heal) o queda *OutOfSync*, y que no hay secretos en el repositorio. [E07, p. 8] El detalle está en [Tercera entrega](tercera-entrega-album-cicd-aks.md) y en [GitOps](gitops-y-entrega-continua.md).

## Guion de la demo

Hay que ensayarlo completo al menos dos veces, sobre AKS y con los datos precargados. [E07, p. 8]

| Paso | Qué se muestra | Escenarios |
|---:|---|---|
| 1 | Login con Google y álbum creado automáticamente (RF-A01, RF-A02); una solicitud sin token rechazada | 16 |
| 2 | Abrir un sobre y repetir la solicitud: mismo contenido, sin duplicar; abrir uno ajeno o ya abierto | 1, 2, 13 |
| 3 | Varias ofertas respaldadas por la misma copia, sin cambiar cantidades; una oferta inválida | 14 |
| 4 | Intercambio exitoso, con la colección de ambos usuarios y el trace | 3 |
| 5 | Dos aceptaciones simultáneas: quién ganó, quién fue rechazado y que no quedaron reservas | 11, 4 |
| 6 | Falla inyectada a mitad del intercambio: compensación y estado final sano | 5, 6 |
| 7 | Respuesta perdida: consultar el resultado real | 7 |
| 8 | Vencimiento o cancelación contra aceptación | 12 |
| 9 | Colección inmediata y porcentaje eventual; retos con eventos duplicados o desordenados | 10, 8, 9 |
| 10 | Doble canje del último uso de un código promocional | 15 |
| 11 | Operador: inspección de ofertas, reservas e inconsistencias | — |
| 12 | Verificador del invariante de oro | — |
| 13 | Pipeline: cambio a producción, fallo del gate y rollback, o sus evidencias si no alcanza el tiempo | — |

Fuente: [E07, p. 8] [E07, p. 9]. **Hay que priorizar los fallos:** el camino feliz demuestra que se programó; el fallo, que se diseñó. [E07, p. 9]

## Qué hace perder puntos

- Una base escribible compartida, o servicios que no se rastrean a un contexto del dominio.
- Decir "es eventual" sin explicar qué mecanismo converge y cuánto tarda.
- Un intercambio sin recuperación: si cae el coordinador, la copia queda apartada para siempre.
- Idempotencia que depende de la memoria de una instancia.
- Nombres genéricos (`manager`, `handler`, `core-service`) o distintos de los del glosario.
- Funcionalidad "solo diseño", mocks o escenarios que no se pueden reproducir.
- Un pipeline que empuja al cluster, usa `latest`, reconstruye para producción o tiene gates que no bloquean.
- Sondas triviales, como una readiness que siempre responde OK.
- Rankings, retos o microservicios de más a costa del tratamiento de fallos.
- No justificar la falta de alta disponibilidad y de autoscaling. No hace falta implementarlos (sección 6 de `E01`), pero hay que mencionarlo y explicar cómo escalaría el diseño y qué lo impediría.

Fuente: [E07, p. 9] [E07, p. 10].

## Preguntas probables y dónde está el material

La guía pide practicarlas en voz alta, en menos de un minuto cada una. [E07, p. 10] La columna de material es una *ayuda de estudio*: indica dónde están los conceptos en la wiki, no la respuesta del grupo.

| Pregunta | Material |
|---|---|
| ¿Qué garantiza que una copia nunca se acredite a dos usuarios? | [Estado distribuido](estado-distribuido.md), [Sistemas distribuidos](sistemas-distribuidos.md) |
| ¿Qué pasa si el sistema cae entre apartar la primera y la segunda copia? | [Kafka: Sagas](comunicacion-asincrona-y-kafka.md), [Sistemas distribuidos](sistemas-distribuidos.md) |
| ¿Por qué publicar una oferta no aparta la copia y qué se rompería si la apartara? | [Requerimientos del Álbum](entrega-album-2026.md), [Consigna general](consigna-general-album-2026.md#comparación-con-la-consigna-funcional-v11) |
| Dos aceptaciones a la vez: ¿quién gana y qué pasa con el perdedor? | [Estado distribuido](estado-distribuido.md), [Sistemas distribuidos](sistemas-distribuidos.md) |
| El mismo evento llega dos veces: ¿qué pasa y dónde se evita? | [Kafka: inbox](comunicacion-asincrona-y-kafka.md), [Estado distribuido](estado-distribuido.md) |
| ¿Qué pasa si un evento llega antes que el que lo precede? | [Kafka: particiones y orden](comunicacion-asincrona-y-kafka.md) |
| ¿Cómo sabe el usuario el resultado real si se le cortó la conexión? | [Estado distribuido: idempotencia](estado-distribuido.md) |
| ¿Cómo se evita que el cambio de estado y la publicación del evento diverjan? | [Kafka: outbox](comunicacion-asincrona-y-kafka.md) |
| ¿Por qué el porcentaje puede estar desactualizado y la colección no? | [Requerimientos del Álbum](entrega-album-2026.md) |
| ¿Qué cambió respecto de la primera entrega y por qué? | [Primera entrega](primera-entrega-album-ddd.md), [Segunda entrega](segunda-entrega-album-arquitectura.md) |
| Ante un código promocional viral, ¿qué escalaría primero y qué lo impediría? | [Resiliencia y escalabilidad](resiliencia-y-escalabilidad.md) |
| ¿Cómo se sabe que lo que está en `prod` es lo que se probó en `staging`? | [GitOps](gitops-y-entrega-continua.md), [Tercera entrega](tercera-entrega-album-cicd-aks.md) |
| ¿Qué haría un operador ante una reserva trabada y qué no puede hacer? | [Requerimientos del Álbum](entrega-album-2026.md) |
| ¿Qué decisión de diseño cambiarían si empezaran de nuevo? | ADRs del grupo |

Fuente de las preguntas: [E07, p. 10].

## Checklist del día anterior

**Entrega y condiciones:** el cluster AKS encendido y accesible para la cátedra; el pipeline llega a `prod` sin intervención manual salvo la aprobación; el login con Google funciona en `staging` y `prod`; y no queda ningún mock en `prod`. [E07, p. 10] [E07, p. 11]

**Datos y escenarios:** al menos dos usuarios con colección e inventario para los 16 escenarios; cada escenario con su IT en el pipeline, **o una deuda registrada explícitamente**; el README de reproducción probado por alguien ajeno al equipo; y una corrida del verificador del invariante de oro con fallos, reintentos y duplicados. [E07, p. 11]

**Evidencias en `docs/evidencias/`:** [E07, p. 11]

- una corrida completa de commit a producción;
- una con un check de CI fallido y sin imagen publicada;
- una con integración fallida en `staging` y `prod` intacto;
- un rollback por Git, con el commit y la reconciliación de ArgoCD;
- una captura de ArgoCD con los tres ambientes en *Synced* y *Healthy*, y una deriva corregida o detectada.

**Documentos:** `docs/analisis-ddd.md`, `docs/arquitectura.md`, `docs/adr/` y `docs/cicd.md`, coherentes entre sí y con el código, con los cambios respecto de entregas anteriores registrados junto con su motivo. [E07, p. 11] [E07, p. 12]

**Equipo:** cualquier integrante puede explicar cualquier etapa del pipeline y cualquier decisión, porque la defensa es grupal. Además, la demo se ensayó con cronómetro y hay un plan B (capturas o videos) que se declara si hay que usarlo. [E07, p. 12]

## Cómo exponer

- Empezar por el problema, no por la tecnología: "la copia no puede perderse ni duplicarse aunque todo falle".
- Cada tecnología llega con su porqué y su alternativa descartada.
- Mostrar en vez de contar: un trace con un fallo compensado vale más que tres diapositivas.
- Admitir límites, porque los riesgos y las preguntas abiertas también se evalúan.
- Cada integrante habla de algo que construyó.
- Ante una pregunta sin respuesta, decir qué se sabe, qué se supondría y cómo se verificaría. Inventar es peor que dudar.

Fuente: [E07, p. 12].

## Diferencias con lo que ya decía la wiki

- **Rúbrica.** La wiki daba como vigente la rúbrica de `E01` (autenticación, RF core y ampliados, invariantes, escenarios, consistencia y reproducibilidad), por el criterio de la cátedra de que, ante la duda, rige la consigna funcional. [E01, p. 7] [N-2026-10-04-criterio-consignas-tp-album] `E07`, específica de la defensa final y posterior, evalúa con los seis criterios de `E03` y `D02`. [E07, p. 3] [E03, p. 13] [D02] Los escenarios siguen siendo los 16 de `E01`. [E07, p. 7]
- **`criterios-evaluacion.md`.** `E07` lo cita junto con la sección 8 de `E01` como fuente de la condición previa, y `E06` lo describe por sus criterios "fronteras, dominio, coordinación". [E07, p. 1] [E06] *Inferencia:* la tabla de seis criterios es la de ese archivo, que es también la que aplicó `D02`.
- **Cobertura de escenarios.** `E06` cuenta un IT ausente o fallido como escenario sin cubrir. [E06] El checklist de `E07` admite, en su lugar, "una deuda explícitamente registrada". [E07, p. 11] *Lectura razonable:* la deuda evita que el escenario pase desapercibido, pero no lo da por cubierto.
- **Observabilidad.** `E06` no la exigía más allá de los logs y las sondas. [E06] `E07` le da 15 % y pide traces de éxito y de fallo que crucen eventos, aunque no nombra un backend de tracing. [E07, p. 3] [E07, p. 7]
- **Alta disponibilidad y autoscaling.** Se confirma que no hace falta implementarlos, pero sí justificar su ausencia y explicar cómo escalaría el diseño. [E07, p. 10] La guía no menciona una prueba de carga.

## Puntos abiertos

- **Consigna formal de la entrega final.** `E07` dice que no reemplaza las consignas, y una consigna propia de la entrega final sigue sin incorporar. Ver [Dudas y conflictos](../dudas-y-conflictos.md).
- **Estado del grupo frente al checklist.** *Inferencia:* los ítems pendientes de la [devolución de la tercera entrega](devolucion-tercera-entrega.md#seguimiento-de-los-arreglos) caen dentro de esta guía. C3.6 y C3.9 corresponden a "gates que no bloquean", y la renovación de los refresh tokens de Google, a "login real en `staging` y `prod`". Los tres servicios que siguen como mocks (`retos-y-promociones`, `panorama-del-coleccionista` y `supervision-operativa`) corresponden a "ningún mock en `prod`".
