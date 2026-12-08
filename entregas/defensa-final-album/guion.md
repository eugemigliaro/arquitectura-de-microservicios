# Guion de la defensa final

Para 25 a 30 minutos, con el reparto de `E07` (p. 3-4). Las notas de cada diapositiva tienen el texto
completo; acá va el orden, el tiempo, quién presenta, la demo y lo que hay que preparar. Nada de esto aparece
en las diapositivas, que son solo apoyo visual.

La regla de la guía: **primero el fallo**. El camino feliz demuestra que se programó; el fallo, que se diseñó.

## Bloques

| Bloque | Escena | Tiempo | Presenta (sugerido) | Idea que tiene que quedar |
|---|---|---:|---|---|
| Apertura | `Apertura` | 1 min | Eugenio | Tres ideas: un único dueño por dato, reserva → confirmación → compensación, todo idempotente |
| Fronteras y arquitectura | `Arquitectura` | 4 min | Eugenio | Lo que tiene que ser correcto al instante vive junto a su invariante; lo que puede demorar, en otro servicio |
| Modelo de dominio | `Dominio` | 3 min | Eugenio | Figurita no es copia; publicar no aparta; la última copia nunca se ofrece |
| Coordinación | `Saga` y `Fallas` | 8 min | Franco | Punto de no retorno: antes se libera todo, después se completa una vez |
| Idempotencia y concurrencia | `Idempotencia` | 5 min | Francisco | La clave es el recurso; decide la base, no la memoria |
| Observabilidad | `Observabilidad` | 3 min | Pablo | Un fallo y su compensación se ven juntos en Jaeger; el invariante lo verifica |
| CI/CD | `CiCd` | 3 min | Pablo | Prod corre lo que staging probó; el rollback es Git |
| Cierre | `Cierre` | 2 min | Francisco | Decisiones con alternativas descartadas y límites honestos |

El 60 % de la nota está en fronteras, coordinación e idempotencia: si falta tiempo, se recorta CI/CD
(mostrar evidencias en lugar de la demo) y nunca la coordinación.

## Demo en vivo

La diapositiva **Demo en vivo** de cada bloque solo nombra lo que se va a ver. El paso a paso es esta tabla, y
también está en las notas de esa diapositiva.

Sobre **staging** en AKS, que tiene el interceptor de fallas y el duplicador de eventos (ADR-0048 y
ADR-0057); prod no los tiene a propósito. Cada escenario se corre con el script narrado del repositorio del TP,
`integration/demo.mjs` (ADR-0064). El script hace los pedidos con las cuentas `a` y `b` y muestra cada respuesta
con las colecciones antes y después. Al final de cada escenario dice qué comprobó e imprime la correlación para
buscar el trace en Jaeger.

**Preparación, en este orden:**

1. **Último pipeline:** que el último pipeline de `main` haya terminado con la suite de staging en verde. La
   suite vacía las cuentas al terminar, así que va antes que la siembra.
2. **Siembra:** correr el job manual **`preparar-demo`** de ese pipeline, unos 5 minutos. Siembra `a` y `b`
   con los datos de la suite y no toca dev ni prod. Una siembra alcanza para unas dos corridas completas, y
   el código de último uso del paso 10 para una sola. Entre el ensayo y la defensa, volver a correrla.
3. **Máquina de quien presenta:**
   - `kubectl` conectado al cluster con su cuenta de Entra ID: si `kubectl get nodes` falla, `az login`. La
     sesión de Azure vence a los 14 días, así que conviene renovarla el día de la defensa;
   - el puerto 8765 libre;
   - en el navegador, las cuentas de Google de prueba A, B y Operador.
4. **Arranque:** `node integration/demo.mjs` desde el repositorio del TP. Abre los túneles a Jaeger y a ArgoCD,
   imprime sus direcciones, pide los tres logins en el navegador y muestra un resumen de las dos cuentas y el
   menú. Los túneles viven mientras corre el script y se reabren solos si se cortan. La sesión dura una hora:
   arrancarlo justo antes de empezar.

No correr el script en dos máquinas a la vez, porque usarían las mismas copias. Si un escenario no encuentra
datos, lo dice: volver a correr `preparar-demo`.

**Qué tener abierto, para que se vea que todo pasa de verdad:**

| Pantalla | Comando o dirección | Qué muestra en vivo |
|---|---|---|
| Terminal principal | `node integration/demo.mjs` (con `--detalle`, además, cada respuesta JSON completa) | Al arrancar, la salud de los seis servicios preguntada al gateway. En cada escenario, cada pedido numerado (`→ #7 B PUT /v1/ofertas/…`) con su respuesta (`← #7 201 312 ms estado=COMPLETADA …`), la correlación que devolvió el gateway y el link a su trace |
| Jaeger | `http://localhost:16686`, por el túnel que abre el script (si el puerto estaba ocupado, el que imprime al arrancar) | Clic en el link `trace …` de un pedido: el trace de esa solicitud, recién generado, con la saga por gRPC y los eventos hasta panorama y retos. Al final de cada escenario, el script imprime además el link de búsqueda con su correlación, que incluye la retoma del recuperador |
| Terminal de eventos | `node integration/demo.mjs --eventos` | Cada evento que llega a Kafka (`SobreAbierto`, `OfertaCerrada`, `IntercambioCompletado`, `ColeccionActualizada`…) con su hora y su correlación. En el escenario 8 marca los duplicados que reenvía el duplicador (`← DUPLICADO, mismo id` y `otro id`) |
| Terminal de fallas | `node integration/demo.mjs --fallas` | Cada llamada de intercambios a colección que pasa por el interceptor. En los escenarios 5 y 6, el corte inyectado (`✗ corte inyectado … Unavailable FI`) y, decenas de segundos después, la retoma (`↻ retoma del recuperador … origen=recuperador`) |
| ArgoCD | `https://localhost:8080`, por el túnel que abre el script (si el puerto estaba ocupado, el que imprime al arrancar). Usuario `admin`; el script imprime el comando que lee la contraseña | Bloque de arquitectura: el árbol de `album-staging` con los seis servicios, el interceptor y el duplicador. Bloque de CI/CD: `album-prod` leyendo la rama `prod` y su historial de sincronizaciones |

Disposición sugerida: la terminal principal a la izquierda, a pantalla completa en alto; a la derecha, Jaeger
arriba y las terminales de eventos y de fallas abajo, una al lado de la otra. Antes de empezar,
`node integration/demo.mjs --salud` comprueba que staging responde.

| Paso | Bloque | En el script | Qué tiene que verse | Plan B |
|---:|---|---|---|---|
| — | Arquitectura | ArgoCD, en la dirección que imprime el script | `album-dev`, `album-staging`, `album-prod` y `album-observabilidad` Synced/Healthy | `docs/evidencias/ambientes.md` |
| 1 | Arquitectura | Los tres logins al arrancar; `16` | Álbum y sobres creados solos (resumen de A y B al arrancar); sin sesión o con una inválida, `401` y nada cambia | IT-01 e IT-02 del último pipeline |
| 3 | Dominio | `4` (dos ofertas con la misma copia) y `14` | Publicar dos veces la misma copia no cambia las cantidades; copia inexistente, ajena, última o apartada: `422 COPIA_NO_OFRECIBLE`, y el reintento repite el rechazo | IT-13 e IT-14 |
| 2 | Idempotencia | `1`, `2` y `13` | Tres aperturas en paralelo con la misma clave: un `201` y dos `200` con el mismo contenido, copias acreditadas una vez; un sobre ajeno da `404` y uno ya abierto `409` | IT-08 a IT-11 |
| 4 | Coordinación | `3` | Cada copia cambia de dueño una vez, con su misma identidad; las dos partes ven el mismo resultado | IT-19; `docs/evidencias/traces.md` |
| 5 | Coordinación | `11` (y el final de `4`) | Gana una sola aceptación; la otra no deja reservas, y el Operador no ve ninguna | IT-22 e IT-23 |
| 6 | Coordinación | `6` y después `5` | Cortada al transferir: el recuperador la completa una vez, en unos 35 s. Cortada antes de decidir: no se confirma y se libera al vencer el plazo, en unos 75 s. Mientras tanto se ven las copias apartadas | IT-24; `docs/evidencias/traces.md` |
| 7 | Coordinación | `7` | La operación no existía; B acepta sin leer la respuesta y la consulta revela `COMPLETADA`; reintentar devuelve el resultado conservado sin transferir de nuevo | IT-26 (apertura: IT-11) |
| 8 | Coordinación | `12` | Cancelación durante la aceptación: un único resultado, intercambio completo u oferta cancelada, sin reservas | IT-25 e IT-16 |
| 9 | Idempotencia | `10`, `8` y `9` | Colección al instante y porcentaje después, con el tiempo que tardó; la aceptación reenviada no repite nada; el evento duplicado y desordenado no suma dos veces al reto | IT-06, IT-27 e IT-30 |
| 10 | Idempotencia | `15` | Dos canjes a la vez del último uso: uno aceptado y otro `CODIGO_SIN_CUPO`; solo el ganador recibe el sobre | IT-33 |
| 11 | Observabilidad | `o` | Ofertas activas, reservas con su operación (las sembradas, sin operación, son huérfanas) e inconsistencias clasificadas; un Coleccionista recibe `403` y el Operador no puede jugar | IT-04, IT-35 e IT-36 |
| 2, 4, 6 | Observabilidad | Jaeger, en la dirección que imprime el script, etiqueta `app.correlation_id` con la que imprime el escenario | La apertura; el intercambio exitoso, con la saga y los eventos hasta panorama y retos; el cortado y su retoma enlazada, con el evento `compensación` | `docs/evidencias/traces.md` (traces de IT-19, IT-23 e IT-24) |
| 12 | Observabilidad | `i`, y el caso del invariante en el último pipeline | Ninguna cantidad negativa ni copia repetida; en el pipeline, las copias de los sobres abiertos conservadas | `docs/evidencias/invariante.md` |
| 13 | CI/CD | GitLab y ArgoCD | Prod con el digest de staging; un gate que cortó; rollback con `revertir-prod`; deriva | `docs/evidencias/*.md` |

**Tiempos.** La mayoría de los escenarios tarda pocos segundos. El 8 y el 9 esperan 10 s más, para mostrar que
no llega un duplicado; el 10 y el 15 esperan a que converja lo eventual. El 6 tarda unos 35 s y el 5 unos 75,
porque esperan al recuperador: correrlos mientras se explica la máquina de estados (`6 5` en una sola línea del
menú). Medido el 2026-12-08 sobre staging: la corrida completa, con los 16 escenarios, la vista del Operador, el
invariante y los tres logins, tardó 5 min 36 s; el 6, 34 s, y el 5, 73 s. Cronometrar igual el ensayo con la explicación.

Jaeger guarda hasta 3000 traces en memoria y una corrida de la suite deja unos 925: hacer la demo después de
la última corrida, no antes. Los traces que se muestran, si hay que conservarlos, se exportan como los de
`docs/evidencias/traces.md`.

## Preguntas

La escena `Respaldo` tiene una diapositiva por tema para las preguntas probables de `E07` (p. 10), con una
respuesta de menos de un minuto. El título de cada diapositiva es el tema, no la pregunta; la pregunta está en
las notas. Para saltar a una: `make respaldo N=<diapositiva>`, o el HTML de respaldo (`Esc` abre la vista
general).

| N | Diapositiva | Pregunta | Para ampliar |
|---:|---|---|---|
| 1 | Una copia, un dueño | ¿Qué garantiza que una copia nunca se acredite a dos usuarios? | ADR-0005, 0008, 0015, 0061 |
| 2 | Caída entre dos reservas | ¿Qué pasa si el sistema cae entre apartar la primera y la segunda copia? | escenarios 5 y 6, IT-24, QA-03 |
| 3 | Publicar no aparta | ¿Por qué publicar una oferta no aparta la copia y qué se rompería si la apartara? | RF-12, RF-15, ADR-0016 |
| 4 | Dos aceptaciones a la vez | ¿Quién gana y qué pasa con el perdedor? | escenarios 11 y 4, IT-22 e IT-23 |
| 5 | Eventos duplicados | El mismo evento llega dos veces: ¿qué pasa y dónde se evita? | escenario 8, IT-30, ADR-0006 y 0057 |
| 6 | Eventos fuera de orden | ¿Qué pasa si un evento llega antes que el que lo precede? | escenario 9, ADR-0004 |
| 7 | Conexión cortada | ¿Cómo sabe el usuario el resultado real si se le cortó la conexión? | escenario 7, IT-11 e IT-26, RF-22 |
| 8 | Cambio de estado y evento | ¿Cómo se evita que el cambio de estado y la publicación del evento diverjan? | ADR-0007 |
| 9 | Colección y porcentaje | ¿Por qué el porcentaje puede estar desactualizado y la colección no? | escenario 10, IT-06, QA-11 |
| 10 | Cambios desde el primer diseño | ¿Qué cambió respecto de la primera entrega y por qué? | `docs/arquitectura.md` §11.1 |
| 11 | Código promocional viral | ¿Qué escalaría primero y qué lo impediría? | escenario 15, IT-33, §7 |
| 12 | De staging a prod | ¿Cómo se sabe que lo que está en prod es lo que se probó en staging? | ADR-0063, IT-39, `docs/cicd.md` §§4 y 5 |
| 13 | Reserva trabada | ¿Qué haría un operador ante una reserva trabada y qué no puede hacer? | RF-33 a RF-36, ADR-0017 y 0062 |

La pregunta 14, "¿qué decisión de diseño cambiarían si empezaran de nuevo?", no tiene diapositiva: la tiene
que contestar el equipo, eligiendo una y defendiéndola. Candidatas del propio historial:

- guardar la correlación y el `traceparent` en la Operación desde el principio (se agregó con ADR-0060);
- no adoptar Valkey para rankings antes de medir (se revirtió con ADR-0059);
- separar prod en su propia rama desde la primera promoción (ADR-0063).

Ante una pregunta sin respuesta: decir qué se sabe, qué se supondría y cómo se verificaría (`E07`, p. 12).

## Pendientes antes de la defensa

Del TP, no de la presentación. Resuelto el 2026-12-08: prod con los seis servicios reales (pipeline
`3166928589`), README de reproducción con los 16 escenarios, evidencias nuevas (corrida completa, integración
fallida, invariante, traces y ambientes), ADRs aceptados, análisis de dominio alineado con el código y el script
de la demo.

1. **Prod igual a staging.** El último pipeline de `main` reconstruyó las imágenes y espera `promover-prod`, que
   aprueba alguien distinto de quien lo disparó. Antes de la defensa, prod tiene que correr los mismos digests
   que staging.
2. **Refresh tokens** de las cuentas de prueba: vencen alrededor del 2026-12-10. Renovarlos con
   `node integration/cuentas-de-prueba.mjs --con-it02` antes de cualquier pipeline posterior y en la semana de
   la defensa; si no, la suite de staging no corre. El script de la demo no depende de ellos.
3. **Evidencias del ensayo.** Llevar un cambio a prod, volver atrás con `revertir-prod` (ADR-0063) y provocar
   una deriva que `selfHeal` revierta. Registrarlas en `rollback.md` y `deriva.md`, que hoy son de la Entrega 3.
   `revertir-prod` vuelve a la publicación anterior de la rama `prod`: correrlo solo después de una publicación
   sana nueva.
4. **Capacidad del nodo:** 49 de 50 Pods. Ningún Pod permanente nuevo antes de la defensa, o las
   sincronizaciones de los tres ambientes se traban (ADR-0060).
5. **Actualizaciones automáticas de AKS:** con un solo nodo, cada una reinicia los tres ambientes, como pasó
   el 2026-12-07 a las 22:32 UTC. Fijar una ventana de mantenimiento que no caiga en la defensa.
6. **Deuda conocida**, para decirla si preguntan:
   - la purga diaria de outbox e inbox está diseñada (§7) y no implementada;
   - el gateway tiene un límite de tasa global provisional, y el límite por cuenta y ruta de §7 sigue
     pendiente (lo dice el propio `gitops/entrada/base/envoy.yaml`);
   - las sondas `vivo` no responden igual en todos los servicios (`estado` en unos, `status` en otros).
7. **README probado por alguien ajeno al equipo**, como pide el checklist de `E07` (p. 11).
8. **Ensayo.** La guía pide la demo completa al menos dos veces sobre AKS con los datos precargados, con
   cronómetro.
