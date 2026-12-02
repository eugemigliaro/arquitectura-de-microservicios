# Wiki de la materia

Índice del conocimiento canónico compilado para Arquitectura de Microservicios. Las afirmaciones específicas se vinculan con el material oficial mediante citas `[ID, p. N]`; ante una diferencia con el Campus u otra comunicación oficial más reciente, prevalece esa fuente y debe registrarse el conflicto.

## Navegación

- [Glosario](glosario.md)
- [Dudas y conflictos](dudas-y-conflictos.md)
- [Preguntas de repaso](repaso/preguntas.md)

## Temas

- [Programa y organización](temas/programa-y-organizacion.md): objetivos, recorrido de la materia, bibliografía y versiones del régimen de evaluación.
- [Fundamentos de microservicios](temas/fundamentos-de-microservicios.md): definición, comparación con monolitos y SOA, propiedades, costos y criterios de adopción.
- [Diseño de servicios](temas/diseno-de-servicios.md): acoplamiento, cohesión, capacidades de negocio, contratos y anatomía interna.
- [DDD estratégico](temas/ddd-estrategico.md): lenguaje ubicuo, subdominios, bounded contexts, context mapping y fronteras de servicio.
- [DDD táctico y EventStorming](temas/ddd-tactico-y-eventstorming.md): entidades, value objects, aggregates, comandos, eventos y taller de e-commerce.
- [Práctica de DDD](temas/practica-ddd.md): resolución 2025 de Pedidos y ejercicio abierto 2026 de Huella.
- [Contenedores sobre Linux](temas/contenedores-linux.md): namespaces, cgroups, OverlayFS, OCI, runtime stack, seguridad y demo manual.
- [Imágenes de contenedores y Dockerfile](temas/imagenes-de-contenedores.md): capas, instrucciones, cache, build context, multi-stage, seguridad y trazabilidad.
- [Docker CLI, redes y volúmenes](temas/docker-cli-redes-y-volumenes.md): ciclo de vida, diagnóstico, modos de red, publicación de puertos, DNS y persistencia.
- [Docker Compose](temas/docker-compose.md): servicios, redes, volúmenes, configuración, secretos, builds y orden de arranque.
- [Comunicación síncrona](temas/comunicacion-sincrona.md): REST, gRPC, GraphQL, ConnectRPC, capacidad, sobrecarga y arquitectura multi-protocolo.
- [Comunicación asincrónica y Kafka](temas/comunicacion-asincrona-y-kafka.md): brokers, queue y pub/sub, CloudEvents, EDA, CQRS light, Sagas, particiones, offsets, consumer groups, lag, outbox, inbox y DLQ.
- [Testing de microservicios](temas/testing.md): niveles y dimensiones de prueba, contract testing, dobles, estructura, cobertura y seguridad.
- [Sistemas distribuidos](temas/sistemas-distribuidos.md): modelos de falla de red, nodos y tiempo, RPC, orquestación, serializabilidad, locking, 2PC y coreografía.
- [Estado distribuido y patrones con Valkey](temas/estado-distribuido.md): estado entre instancias, locks con fencing, semáforos, colas, cache, idempotencia, inbox, semánticas de entrega y streams.
- [DevOps y CI/CD](temas/devops-y-ci-cd.md): ciclo DevOps, CI y CD, pull requests, pipelines en GitLab, estrategias de despliegue y shift-left.
- [Del monolito a microservicios](temas/del-monolito-a-microservicios.md): cuándo migrar, monolito modular, seams, Strangler Fig, Branch by Abstraction, Parallel Run, separación de datos, CDC, Conway inverso, métricas DORA y taller MegaShop.
- [Kubernetes — Parte 1](temas/kubernetes-parte-1.md): arquitectura del clúster, Pods, recursos y probes, controladores de workloads, reconciliación, API, ServiceAccounts y Namespaces.
- [Kubernetes — Parte 2](temas/kubernetes-parte-2.md): red del clúster, Services, kube-proxy, DNS, Ingress, Gateway API, NetworkPolicy, PV/PVC/StorageClass, Operators, ConfigMaps y Secrets.
- [Kubernetes en AKS: el cluster del TP](temas/kubernetes-en-aks.md): costo, creación del cluster, control plane gestionado, LoadBalancer, Secret, PVC con Azure Disk, NetworkPolicy, Envoy Gateway y scripts `up.sh`/`down.sh`.
- [Programar microservicios para Kubernetes](temas/programar-microservicios-para-kubernetes.md): responsabilidades de la aplicación y la plataforma, contrato del contenedor, terminación gradual, estado local, requests y concurrencia, semántica de las probes, workers con ACK e idempotencia, y antipatrones operativos.
- [Helm](temas/helm.md): charts, releases y repositorios, instalación de un chart de PostgreSQL, estructura de un chart propio y su lugar en GitOps.
- [GitOps y entrega continua](temas/gitops-y-entrega-continua.md): principios de OpenGitOps, declarativo frente a imperativo, tags y digests, push frente a pull, reconciliación y drift, antipatrones, ArgoCD y Flux.
- [Resiliencia y escalabilidad en Kubernetes](temas/resiliencia-y-escalabilidad.md): fallas en cascada, SLOs y error budget, timeouts, retries, circuit breaker, bulkhead, rate limiting, PDB y distribución de réplicas, HPA, VPA, KEDA, multi-región, RTO/RPO, chaos engineering y costo.
- [Feature flagging](temas/feature-flagging.md): desplegar, activar y exponer; tipos de flags; control plane y data plane; asignación estable por tenant; evaluación en browser, red, backend y datos; expandir, migrar y contraer; decisión fijada en la orden; fallas de la plataforma; métricas por variante; rollout con guardrails y retiro.
- [Observabilidad](temas/observabilidad.md): logs estructurados y wide events, métricas, cardinalidad, percentiles, RED y USE, Prometheus y Grafana, trazas y spans, `traceparent`, OpenTelemetry y Collector, del síntoma a la causa, y la traza del intercambio que cruza NATS con `traceId` y `correlationId`.
- [API Gateway](temas/api-gateway.md): acceso directo frente a un único punto de entrada; las cuatro decisiones del borde (ruteo, identidad, límites y registro); Strangler Fig, traducción de protocolo, agregación y BFF; OAuth/OIDC, JWT, scope y recurso; rate limiting con réplicas; qué no va en el gateway.
- [Service mesh](temas/service-mesh.md): tráfico este-oeste, proxy sidecar, control plane y data plane, mTLS e identidad SPIFFE, PeerAuthentication y AuthorizationPolicy, métricas y spans del proxy, timeout, retry budget y outlier detection, sidecar frente a ambient y eBPF, y cuándo conviene.
- [Laboratorios de la cátedra](temas/laboratorios-de-la-catedra.md): mapa de guías y demos del repositorio de GitLab, herramientas, advertencias y diferencias entre documentos y código.
- [Consigna general del trabajo práctico: Álbum 2026](temas/consigna-general-album-2026.md): relato del producto, alcance implementable y de solo diseño, invariante de oro, escenarios mínimos, CI/CD, escala y comparación con la consigna funcional.
- [Requerimientos funcionales del Álbum 2026 (v1.1)](temas/entrega-album-2026.md): invariantes, RF/RNF, escenarios y rúbrica.
- [Primera entrega TP1: análisis DDD del Álbum](temas/primera-entrega-album-ddd.md): alcance, estructura obligatoria, trazabilidad y rúbrica del primer avance.
- [Segunda entrega TP1: arquitectura del Álbum](temas/segunda-entrega-album-arquitectura.md): documento de arquitectura en once secciones según la versión 1.2, despliegue en contenedores, ADRs obligatorios, reglas de calidad, rúbrica, cambios entre versiones y puntos a resolver.
- [Devolución de la segunda entrega](temas/devolucion-segunda-entrega.md): nota 91/100 por criterio, fortalezas que conviene conservar y diez observaciones, cada una con su efecto en la tercera entrega.
- [Devolución de la tercera entrega](temas/devolucion-tercera-entrega.md): veredicto PASS en las seis secciones, cuatro ítems parciales (aprobación a `prod`, liveness, cliente OAuth y justificación de herramientas), qué se revisa en la defensa y qué falta para la entrega final.
- [Tercera entrega TP1: CI/CD y despliegue en AKS](temas/tercera-entrega-album-cicd-aks.md): cluster con tres namespaces, GitOps con ArgoCD, dos servicios reales y el resto mocks, CI con cobertura mayor al 80 %, promoción `dev → staging → prod` con gates, rollback por Git, catálogo IT-01 a IT-39 y rúbrica.
- [Presentación final del TP](temas/presentacion-final-album.md): condición previa, rúbrica de seis criterios y reparto del tiempo, qué mostrar y responder en cada criterio, demostraciones de CI/CD y GitOps, guion de la demo por escenario, qué resta puntos, preguntas probables, checklist y evidencias.
- [DDD moderno: lectura complementaria](temas/ddd-complementario.md): Event Modeling, arquitectura hexagonal, outbox, idempotencia y Data Mesh desde una fuente externa.

## Fuentes incorporadas

| ID | Fuente y autoridad | Páginas | Cobertura principal |
|---|---|---:|---|
| `T01` | *Presentación de la materia* — oficial | 25 | Objetivos, cronograma, recursos, bibliografía y evaluación |
| `T02` | *Conceptos acerca de microservicios* — oficial | 44 | Fundamentos, criterios de diseño, adopción y anatomía |
| `T03` | *Domain-Driven Design* — oficial | 58 | DDD estratégico y táctico, context mapping y EventStorming |
| `T04` | *Linux y contenedores* — oficial | 41 | Primitivas de kernel, capas, runtimes y seguridad |
| `T05` | *Demo: construyendo un container a mano* — oficial | 59 | Laboratorio paso a paso y ciclo de vida manual |
| `T06` | *Imágenes de contenedores* — oficial | 42 | Dockerfile, cache, build context, multi-stage, seguridad, tags y digests |
| `T07` | *Docker Compose* — oficial | 25 | Orquestación local, configuración, secretos, redes, volúmenes y healthchecks |
| `T08` | *Docker CLI, redes y volúmenes* — oficial | 47 | Operación y diagnóstico, drivers de red, NAT, DNS, mounts y persistencia |
| `T09` | *Comunicación síncrona* — oficial | 37 | REST, gRPC, GraphQL, ConnectRPC, sobrecarga y arquitectura multi-protocolo |
| `T10` | *Testing* — oficial | 24 | Pirámide, niveles y dimensiones de prueba, contratos, cobertura y seguridad |
| `T11` | *Sistemas distribuidos* — oficial | 40 | Modelos de falla, RPC, transacciones concurrentes, 2PC, orquestación y coreografía |
| `T12` | *Estado distribuido: patrones con Valkey* — oficial | 33 | Coordinación entre instancias, locks, cache, idempotencia, entrega de mensajes y streams |
| `T13` | *DevOps* — oficial | 47 | Ciclo DevOps, CI/CD, repositorios y PR, pipeline, despliegues y shift-left |
| `T14` | *Comunicación asincrónica y Kafka* — oficial | 63 | Mensajería, EDA, Sagas coreografiadas y orquestadas, internals de Kafka y patrones de confiabilidad |
| `T15` | *Del monolito a microservicios* — oficial | 58 | Decisión de migrar, seams, patrones incrementales, partición de la base, organización, métricas y taller MegaShop |
| `T16` | *Kubernetes — Parte 1* — oficial | 57 | Plano de control y nodos, Pods, workloads, reconciliación, identidad, admisión y ámbito de recursos |
| `T17` | *Kubernetes — Parte 2* — oficial | 54 | Networking, Services y descubrimiento, entrada al clúster, NetworkPolicy, almacenamiento persistente, Operators, ConfigMaps y Secrets |
| `T18` | *Programar microservicios para Kubernetes* — oficial | 33 | Contrato del contenedor, cierre gradual, réplicas reemplazables, recursos, probes, workers y jobs, reintentos, seguridad y ejercicio de pagos |
| `T19` | *Helm* — oficial | 11 | Problema que resuelve, charts, releases, repositorios, instalación y chart propio |
| `T20` | *GitOps y entrega continua* — oficial | 27 | Principios de GitOps, inmutabilidad, push y pull, reconciliación y drift, ArgoCD y Flux |
| `T21` | *Resiliencia y escalabilidad en Kubernetes* — oficial | 55 | Patrones de resiliencia, alta disponibilidad y autoscaling en Kubernetes, multi-región, DR, validación y costo |
| `T22` | *Feature flagging en microservicios* — oficial | 45 | Liberación gradual con flags: conceptos, capas de evaluación, propagación entre servicios, observación, operación y retiro; apéndice técnico |
| `T23` | *Observabilidad* — oficial | 36 | Logs, métricas y trazas, Prometheus y Grafana, OpenTelemetry, investigación de incidentes y traza del intercambio del TP |
| `T24` | *API Gateway* — oficial; láminas animadas exportadas en un solo estado | 28 | Borde del sistema: ruteo, identidad con OAuth/OIDC y JWT, rate limiting, registro, riesgos y límites |
| `T25` | *Service Mesh: el data plane* — oficial; láminas animadas exportadas en un solo estado | 22 | Tráfico entre servicios: sidecar, mTLS, identidad de workload, autorización, reintentos, outlier detection, variantes del data plane y adopción |
| `P01` | *Ejercicio DDD: Pedidos — resolución* — oficial, ciclo 2025 | 16 | Fronteras, EventStorming y detalle por dominio |
| `P02` | *Ejercicio de DDD: Huella* — oficial | 10 | Taller sin solución, entregables y rúbrica |
| `E01` | *Requerimientos funcionales: Álbum de Figuritas Mundial 2026* — oficial, v1.1 | 7 | Consigna evaluada, invariantes, escenarios y condiciones de entrega |
| `E02` | *Primera entrega TP1: análisis de dominio DDD del Álbum 2026* — oficial | — | Primer avance grupal, estructura de `docs/analisis-ddd.md`, alcance y rúbrica |
| `E03` | *Consigna general del trabajo práctico: El álbum que se completa en comunidad* — oficial, v1.2 según el nombre del archivo | 13 | Relato del producto, alcance, preguntas de diseño, escenarios mínimos, CI/CD, un millón de usuarios y rúbrica |
| `E04` | *Segunda entrega TP1: documentación de arquitectura del Álbum 2026* — oficial, sin número de versión; reemplazada por `E05` | — | Versión anterior: doce secciones, Kubernetes en AKS y observabilidad |
| `E05` | *Segunda entrega TP1: documentación de arquitectura del Álbum 2026* — oficial, v1.2 | — | Estructura vigente de `docs/arquitectura.md`, despliegue en contenedores, ADRs, reglas de calidad, rúbrica y changelog |
| `E06` | *Tercera entrega TP1: CI/CD y despliegue en AKS del Álbum 2026* — oficial, v1.1 | — | Cluster AKS con `dev`, `staging` y `prod`, GitOps con ArgoCD, CI de dos servicios reales, gates, rollback por Git, tests de integración IT-01 a IT-39 y rúbrica |
| `D02` | *Devolución de la segunda entrega TP1: grupo 10* — oficial; el número sigue al de la entrega | — | Nota por criterio, fortalezas, diez observaciones y sugerencias sobre `docs/arquitectura.md` y los ADRs |
| `D03` | *Devolución de la tercera entrega TP1: grupo 10* — oficial; texto pegado por el grupo, con las tablas reconstruidas en Markdown | — | Veredicto por sección e ítem, grafo del pipeline, verificación de evidencias con `glab`, cuatro ítems parciales, puntos para la defensa y acciones priorizadas |
| `E07` | *Guía para la presentación final del TP: Álbum 2026* — oficial | 12 | Defensa final: condición previa, rúbrica, qué mostrar por criterio, guion de la demo, errores que restan puntos, preguntas probables y checklist |
| `B01` | *Modern Domain-Driven Design Guide* — externa | 17 | Extensiones y patrones complementarios de DDD |
| `G00` | *Repositorio de guías prácticas 2026 S2: índice* — oficial | — | Organización por tema, mapa clase → guía y prerrequisitos |
| `G01`, `G01-S01`…`G01-S21` | *Construir contenedores paso a paso con Linux* — oficial, guía de la clase 3 | — | Índice y 21 pasos: namespaces, cgroups v2, capabilities, seccomp, OverlayFS, OCI y ciclo de vida |
| `G02`, `G02-TEORIA`, `G02-SOLUCION` | *Dockerfile y Docker Compose* — oficial, guía de la clase 4 | — | Dockerfile endurecido, Compose con healthchecks, redes segregadas y watch; demo `FROM scratch`; solución |
| `G03` | *Pipelines de CI/CD con GitLab* — oficial, clase 6 | — | Stages, plantillas, reglas por rama y tag, SAST; release y deploy simulados |
| `G04` | *Microservicio GraphQL con Apollo Server* — oficial, clase 6 | — | Queries, mutations y subscriptions sobre datos mock |
| `G05-LOCK`, `G05-CACHE`, `G05-EVAL`, `G05-MONOREPO` | *Laboratorio Redis patterns* — oficial, clase 7 | — | Redlock, cache-aside con negative caching, evaluación y monorepo con child pipelines |
| `G06`, `G06-CONTEXTO` | *Saga coreografiada con Kafka* — oficial, clase 7; `G06` con una línea redactada | — | Flujo de venta, inventario y pago con compensaciones |
| `G07` | *Orquestación con 2PC sobre Kafka* — oficial, clase 7 | — | Coordinador `checkout`, topics de prepare/decisión y de votos |
| `G08` | *Fundamentos de Kubernetes con Minikube* — oficial, clase 10 | — | Imágenes en el cluster, Deployment, NodePort, DNS y self-healing |
| `G09` | *Kubernetes en la nube: cluster AKS* — oficial, clase 11 | — | Cluster del TP: costo, control plane gestionado, LoadBalancer, PVC, NetworkPolicy, Gateway API y scripts |
| `G10` | *Demo de capacidad: sincrónico vs. cola* — oficial, clase 6 | — | Código, calibración y resultados del experimento de sobrecarga |
