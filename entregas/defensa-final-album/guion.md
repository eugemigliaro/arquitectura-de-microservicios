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
ADR-0057); prod no los tiene a propósito. Las cuentas `a` y `b` quedan precargadas por la preparación de la
suite; `operador` tiene el rol Operador.

> Los comandos de esta sección son un **borrador sin ejecutar**: salen de la API documentada y de la suite
> (`integration/src/`), pero hay que correrlos y ajustarlos en el ensayo. Conviene llevarlos a un script
> `demo.sh` en el repositorio del TP, que además cumple la reproducibilidad que pide `E07` (p. 7).

```sh
export CA=gitops/entrada/ca.crt
export BASE=https://album-g10-tvi3r7.newzealandnorth.cloudapp.azure.com:8442/v1   # staging
# TOKEN_A, TOKEN_B y TOKEN_OP: el campo "token" que devuelve /v1/sesion/callback después del login
# con Google de cada cuenta (abrir $BASE/sesion/login en el navegador).
api() {   # uso: TOKEN=$TOKEN_A api -X PUT "$BASE/…" -d '{…}'
  curl -s --cacert "$CA" -H "authorization: Bearer $TOKEN" \
       -H "x-correlation-id: ${CORR:-demo.$(uuidgen)}" -H 'content-type: application/json' \
       -w ' → %{http_code}\n' "$@"
}
```

| Paso | Bloque | Qué hacer | Qué tiene que verse | Plan B |
|---:|---|---|---|---|
| — | Arquitectura | ArgoCD (`kubectl -n argocd port-forward svc/argocd-server 8080:443`) | `album-dev`, `album-staging` y `album-prod` Synced/Healthy | `docs/evidencias/ambientes.md` |
| 1 | Arquitectura | Login en el navegador; `GET $BASE/incorporacion` y `GET $BASE/coleccion`; una solicitud sin token | Álbum y sobres creados solos; sin sesión, `401` | IT-01 e IT-02 del último pipeline |
| 3 | Dominio | `GET $BASE/coleccion`; dos `PUT $BASE/publicaciones/$(uuidgen)` con la misma copia; `GET $BASE/coleccion` | Cantidades sin cambios; con la última copia, `422 ULTIMA_COPIA` | IT-13 e IT-14 |
| 2 | Idempotencia | Tres `PUT $BASE/sobres/$S/solicitudes-de-apertura/$A1` en paralelo (`&` y `wait`) con el mismo `$A1`; un sobre ajeno o ya abierto | `201` y dos `200` con el mismo contenido; copias acreditadas una vez | IT-08 a IT-11 |
| 4 | Coordinación | A publica; B acepta con `PUT $BASE/ofertas/$O/operaciones/$(uuidgen)` y `{"loteAportado":[{"copiaId":"…"}]}` | Las dos copias cambian de dueño una vez; colección de A y B; trace en Jaeger | IT-19 |
| 5 | Coordinación | Dos aceptaciones de la misma oferta en paralelo, con distintos `operacionId` | Una `COMPLETADA`, otra `NO_CONCRETADA`; `GET $BASE/supervision/reservas` sin reservas | IT-22 e IT-23 |
| 6 | Coordinación | Aceptar con `CORR=it-cortar-revalidar.$(uuidgen)` y otra con `CORR=it-cortar-transferir.$(uuidgen)`; esperar 75 s y consultar | La primera termina `NO_CONCRETADA` (`PLAZO_VENCIDO`), la segunda `COMPLETADA` una vez | IT-24 |
| 7 | Coordinación | Repetir el mismo PUT de la aceptación; `GET $BASE/operaciones/$P` | El resultado conservado, sin nuevos efectos | IT-26 |
| 8 | Coordinación | Cancelar (`DELETE $BASE/ofertas/$O`) y aceptar en paralelo | Un único resultado: intercambio completo u oferta cerrada | IT-25 e IT-16 |
| 9 | Idempotencia | Abrir un sobre y leer enseguida `GET $BASE/coleccion` y el resumen de panorama; repetir con `CORR=it-duplicar.$(uuidgen)` | Colección al instante, porcentaje después; el reto no suma dos veces | IT-06 e IT-30 |
| 10 | Idempotencia | Dos `PUT $BASE/canjes/$(uuidgen)` en paralelo con el código de último uso que deja la preparación | Uno aceptado, otro `CODIGO_SIN_CUPO` | IT-33 |
| 11 | Observabilidad | `TOKEN=$TOKEN_OP api $BASE/supervision/inconsistencias` y `/reservas` | Clasificaciones; la reserva huérfana sembrada | IT-35 e IT-36 |
| 2, 4, 6 | Observabilidad | Jaeger (`kubectl -n observabilidad port-forward svc/jaeger 16686:16686`), buscar por `app.correlation_id` | Trace de la apertura; del intercambio exitoso; del cortado, con su retoma enlazada | Capturas exportadas a `docs/evidencias/` |
| 12 | Observabilidad | Fase `invariante-staging` del último pipeline | Verde, con totales de copias en el JUnit | `node integration/local.mjs` |
| 13 | CI/CD | Pipeline verde; gate que cortó; rollback con `revertir-prod`; deriva | Prod con el digest de staging; rollback por Git | `docs/evidencias/*.md` |

Jaeger guarda hasta 3000 traces en memoria y una corrida de la suite deja unos 925: hacer la demo después
de la última corrida, no antes, y exportar los traces que se muestran.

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

Del TP, no de la presentación:

1. **Prod sincronizado.** El último pipeline de `main` dejó `album-prod` OutOfSync: el hook `migrar-retos`
   falla en prod porque los manifiestos comunes ya cambiaron y el overlay de prod sigue con digests viejos.
   Prod tiene que correr los mismos digests que staging antes de la defensa.
2. **README del TP.** Sigue diciendo "Entrega 3" y "cinco servicios reales y un mock". Además, `E07` pide que un
   tercero pueda repetir los 16 escenarios siguiendo el README, sobre AKS y con Google: falta esa sección.
3. **Evidencias.** Regenerar con los seis servicios reales: ArgoCD de los tres ambientes, corrida completa y
   deriva. El rollback de `rollback.md` es por `git revert` (2026-11-14); hay que repetirlo con `revertir-prod`
   (ADR-0063). Exportar los traces de Jaeger que se muestran (ADR-0060).
4. **ADRs 0055 a 0063** siguen en estado Propuesta.
5. **Refresh tokens** de las cuentas de prueba: vencen alrededor del 2026-12-10; renovarlos la semana de la
   defensa, o la suite de staging no corre.
6. **Deuda conocida**, para decirla si preguntan: la purga diaria de outbox e inbox está diseñada (§7) y no
   implementada; el gateway tiene un límite de tasa global provisional y el límite por cuenta y ruta de §7
   sigue pendiente (lo dice el propio `gitops/entrada/base/envoy.yaml`); las sondas `vivo` no responden igual
   en todos los servicios (`estado` en unos, `status` en otros).
7. **Ensayo.** La guía pide la demo completa al menos dos veces sobre AKS con los datos precargados.
