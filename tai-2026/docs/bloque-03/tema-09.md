# Tema 9. Repositorios, metodologías, integración continua, pruebas y control de versiones

**Programa:** estructura y actualización de repositorios, generación de código y documentación, métodos clásicos y ágiles, integración continua, herramientas, pruebas, control de versiones y plataformas colaborativas.

## 1. Ciclo de vida y repositorio de un sistema

El ciclo de vida incluye concepción, requisitos, análisis, diseño, construcción, pruebas, despliegue, operación, mantenimiento y retirada. Las fases pueden repetirse e intercalarse. Un repositorio conserva artefactos de desarrollo, evolución y colaboración: código fuente, pruebas, documentación, modelos, configuración no secreta, scripts de construcción y migraciones, metadatos de licencias y automatización. Un repositorio de artefactos conserva paquetes binarios/imágenes generadas, dependencias o resultados de construcción. No es lo mismo un repositorio Git que un registro de imágenes OCI o un repositorio Maven/NuGet.

La estructura debe facilitar localizar responsabilidades y reproducir construcción. Un proyecto web puede separar src, tests, docs, config, migrations y scripts. README explica propósito, requisitos, ejecución, pruebas y contribución. LICENSE fija condiciones; CONTRIBUTING orienta colaboración; CHANGELOG registra cambios relevantes; SECURITY explica canal de vulnerabilidades; archivos de CI definen procesos. Incluir ejemplos de configuración sin credenciales y excluir claves, tokens, datos personales, temporales de compilación y dependencias regenerables según contexto. Las migraciones forman parte del código y se prueban contra esquemas reales representativos.

```text
proyecto/
  src/
  tests/
  docs/
  migrations/
  scripts/
  .github/workflows/
  .gitignore
  README.md
  LICENSE
  CHANGELOG.md
```

Un monorepo reúne varios servicios/librerías, posibilita cambios coordinados y herramientas comunes, pero requiere controlar construcción y permisos a escala. Varios repositorios permiten cadencias y gobierno independientes, con coste de sincronizar dependencias y contratos. La estructura no debe replicar organigrama sin razón técnica. Usar código generado reproducible y decidir qué se conserva: si puede regenerarse con versión fija y no se modifica manualmente, versionar fuente generadora puede bastar; si herramientas externas exigen salida, conservarla y comprobar que no diverge.

## 2. Ingeniería de requisitos, planificación y métodos clásicos

Un requisito funcional expresa capacidad/comportamiento; uno no funcional expresa propiedad de calidad y restricciones (rendimiento, confidencialidad, accesibilidad). Una necesidad como «consulta rápida» debe convertirse en criterio medible bajo carga y condiciones. Los casos de uso, historias, modelos de datos, prototipos y entrevistas ayudan a descubrir requisitos. La especificación registra criterios de aceptación y trazabilidad: requisito → diseño → cambio → prueba → evidencia. Validar requisitos significa comprobar que reflejan necesidad real; verificar solución significa comprobar conformidad con especificación.

El modelo en cascada organiza fases sucesivas con entregables y revisiones. Es adecuado cuando requisitos son estables y se necesita documentación/hitos claros, pero descubrir errores tarde encarece cambios. El modelo en V vincula etapas de diseño con niveles de prueba: requisitos de usuario con aceptación, requisitos de sistema con pruebas de sistema, diseño arquitectónico con integración y diseño detallado con unidad. No exige que toda prueba se ejecute solo al final: se planifican desde el principio. El modelo incremental entrega funcionalidades por incrementos; el iterativo refina una solución mediante ciclos repetidos. Pueden coexistir (un producto evoluciona con incrementos y revisa lo anterior).

Prototipado permite explorar requisitos antes de completar la solución; un prototipo desechable no debe convertirse sin revisión en producción. Espiral de Boehm orienta iteraciones por riesgos: establecer objetivos, alternativas y restricciones; analizar riesgo; desarrollar/verificar; planificar ciclo siguiente. El proceso unificado organiza fases inicio, elaboración, construcción y transición, con iteraciones y disciplinas. RUP es una implementación/metodología asociada, no UML (lenguaje). Métrica v3, metodología de planificación, desarrollo y mantenimiento de sistemas de información de la Administración, organiza procesos y actividades con interfaces de gestión, seguridad, calidad y configuración; no asumir que es la única metodología oficial aplicable a todo proyecto.

Planificación incluye alcance, estructura de desglose de trabajo, dependencias, recursos, tiempos y riesgos. Gantt representa tareas sobre calendario; camino crítico es secuencia de actividades que determina duración mínima de plan bajo restricciones del modelo. Holgura permite retraso sin afectar fecha final. Ejemplo: A dura 3 días; tras A se ejecutan B=5 y C=2 en paralelo; D=4 espera ambas. Duración mínima 3+max(5,2)+4=12 días. Camino A-B-D; C tiene holgura 3 días si recursos independientes. Retrasar C dos días no altera fecha final; retrasar B uno sí. Añadir personas no acelera automáticamente trabajo debido a dependencias, coordinación y curva de aprendizaje.

## 3. Agilidad y Scrum

El Manifiesto Ágil (2001) prioriza personas/interacciones, software funcionando, colaboración con cliente y adaptación al cambio respecto a los elementos del otro lado, sin negar valor a procesos, documentación, contratos y planes. Sus principios favorecen entrega frecuente, feedback, ritmo sostenible, excelencia técnica y reflexión. Ágil no significa ausencia de diseño, seguridad, estimaciones o contratos. En administración se pueden combinar entregas incrementales con requisitos legales, hitos contractuales y evidencias de aceptación.

Scrum, según guía oficial de noviembre de 2020, es marco de trabajo ligero basado en empirismo (transparencia, inspección, adaptación) y pensamiento lean. El Scrum Team reúne Product Owner, Scrum Master y Developers, sin subequipos jerárquicos descritos por guía. Product Owner maximiza valor y responde por gestión efectiva de Product Backlog; puede delegar tareas, no responsabilidad. Developers crean Increment utilizable, planifican Sprint, mantienen calidad según Definition of Done y adaptan plan. Scrum Master establece Scrum y ayuda a efectividad, facilita eliminación de impedimentos y comprensión del marco; no es jefe que distribuye tareas.

Sprint es evento contenedor de duración fija de un mes o menos, dentro del cual se realizan eventos Scrum. Sprint Planning inicia Sprint y aborda por qué es valioso (Sprint Goal), qué puede realizarse y cómo; timebox máximo 8 h para Sprint de un mes. Daily Scrum, 15 minutos, es para Developers, inspecciona progreso hacia objetivo y adapta Sprint Backlog; no parte de estado obligatorio al jefe. Sprint Review inspecciona resultado con partes interesadas y adapta siguiente trabajo; máximo 4 h para Sprint mensual. Sprint Retrospective revisa cómo mejorar calidad y efectividad; máximo 3 h para Sprint mensual. Refinement es actividad continua de descomponer y detallar Product Backlog, no evento obligatorio separado definido por la guía.

| Artefacto | Contenido | Compromiso |
|---|---|---|
| Product Backlog | Lista emergente y ordenada del trabajo para producto | Product Goal |
| Sprint Backlog | Objetivo, elementos seleccionados y plan ejecutable | Sprint Goal |
| Increment | Resultado utilizable que cumple calidad acordada | Definition of Done |

Un incremento puede entregarse antes de terminar Sprint; Sprint Review no es puerta obligatoria para liberar valor. Si un elemento no cumple Definition of Done, no forma parte del incremento y vuelve al Product Backlog para consideración. Durante Sprint no introducir cambios que pongan en peligro objetivo; alcance puede aclararse y renegociarse con Product Owner al aprender. Solo Product Owner puede cancelar Sprint si objetivo se vuelve obsoleto. Puntos de historia, velocidad y gráficos burndown son herramientas posibles, no elementos obligatorios de Scrum. La velocidad no compara productividad entre equipos; estimaciones no son compromisos absolutos.

Ejemplo: Sprint Goal permitir consulta accesible de expediente por código. Backlog elegido incluye API con autorización, interfaz teclado, pruebas, logs sin datos sensibles. A mitad, se descubre formato de identificadores alternativo. Developers discuten ajuste con Product Owner sin perder objetivo. Si no puede completarse una exportación adicional, no comprometer controles de acceso para ganar puntos. Review demuestra flujo real y recoge feedback; retro identifica que integración tardía generó fallos y acuerda pipeline temprano.

## 4. Kanban, XP y enfoques híbridos

Kanban permite gestionar flujo visualizando trabajo, definiendo políticas, limitando trabajo en curso (WIP) y mejorando flujo. Tablero To do, Doing, Review, Done; un WIP de 3 en Doing significa que al llegar límite se trabaja para terminar/desbloquear antes de empezar otra tarea. Lead time mide tiempo desde solicitud hasta entrega según definición adoptada; cycle time desde inicio trabajo hasta final. Throughput cuenta elementos completados por tiempo. Limitar WIP reduce multitarea y hace cuellos visibles. Kanban no exige Sprint ni roles Scrum, puede combinarse con Scrum.

Extreme Programming (XP) potencia prácticas técnicas: TDD (prueba primero), programación en pareja, refactorización continua, integración frecuente, diseño simple, propiedad colectiva y feedback. TDD realiza rojo (prueba que falla), verde (mínimo código que pasa) y refactor (mejora sin alterar comportamiento observable). No sustituye pruebas de aceptación o seguridad. Pair programming comparte desarrollo y revisión inmediata; no implica que dos personas realicen siempre doble trabajo. Refactorización modifica estructura sin cambiar comportamiento esperado, diferenciándose de añadir funcionalidad.

DevOps promueve colaboración entre desarrollo y operaciones, automatización, feedback y responsabilidad sobre servicio completo. CI/CD son prácticas dentro de ese enfoque, no sinónimo de DevOps. DevSecOps integra seguridad desde diseño, código, dependencias hasta operación. SRE aplica ingeniería a fiabilidad con objetivos de servicio, presupuestos de error y automatización. Un SLI mide indicador (p. ej. porcentaje de peticiones exitosas); SLO es objetivo; SLA acuerdo de nivel de servicio con consecuencias según contrato. Un SLO 99,9% en mes de 30 días permite aproximadamente 43,2 minutos de indisponibilidad si se mide tiempo continuo (no necesariamente métrica de peticiones). Un presupuesto agotado orienta priorizar fiabilidad.

## 5. Control de versiones y modelo Git

Un VCS registra versiones y facilita comparación, revertir, colaboración y trazabilidad. Los sistemas centralizados como Subversion emplean repositorio central y copias de trabajo. Los distribuidos como Git o Mercurial disponen de repositorios locales con historial; servicios remotos facilitan coordinación pero no son requisito de commit local. Git registra snapshots de árboles y referencias a objetos, no solo diferencias lineales. Sus objetos principales: blob (contenido), tree (estructura de directorio), commit (árbol, padres y metadatos) y tag anotado (objeto etiquetado). Una rama es referencia móvil a commit; HEAD normalmente referencia rama actual, o commit directo en detached HEAD.

Zonas: working tree contiene archivos editados; index/staging prepara snapshot; repositorio local mantiene commits; remoto es otro repositorio con referencias. git add actualiza index para contenido indicado; git commit crea commit a partir del index; cambios no preparados no entran. git status muestra estado; git diff compara trabajo no preparado; git diff --staged compara index con HEAD; git log inspecciona historial; git show muestra objetos. Un commit no es subida a GitHub.

```bash
git clone URL_DEL_REPOSITORIO
cd proyecto
git switch -c feature/consulta
git status
git add src/consulta.py tests/test_consulta.py
git diff --staged
git commit -m "Añade consulta validada"
git push -u origin feature/consulta
```

clone crea repositorio local y normalmente remoto origin; origin es nombre convencional, no servidor especial. switch crea/cambia ramas; checkout es comando histórico con varias funciones. fetch descarga objetos y actualiza referencias de seguimiento remoto sin fusionar rama de trabajo. pull combina fetch con integración (merge o rebase según opciones/configuración); push envía objetos y solicita actualizar referencias remotas. origin/main es referencia local que recuerda rama remota en última actualización, no consulta en directo.

Una merge fast-forward mueve rama si no divergen; si hay historias divergentes Git puede crear commit de fusión con padres múltiples. Rebase reaplica commits sobre otra base, creando nuevos identificadores. No se debe reescribir historial publicado sin coordinación. Cherry-pick reaplica cambio de commit seleccionado como nuevo commit. Reset mueve referencias y puede cambiar index/trabajo según modo: --soft modifica HEAD/referencia dejando index/trabajo, --mixed actualiza index, --hard modifica también trabajo y puede destruir cambios sin guardar. Revert crea commit inverso, apropiado para deshacer cambio compartido preservando historial. Restore ayuda a restaurar archivos/index; antes de descartar verificar diff y respaldo. Stash guarda modificaciones temporalmente local, sin sustituir commit o backup.

```text
A---B---C   main
     \
      D---E feature

Tras merge sin fast-forward:
A---B---C---M main
     \     /
      D---E
```

Un conflicto surge cuando Git no puede combinar cambios automáticamente. Revisar intención de ambas versiones, editar marcadores, probar y añadir solución; no elegir siempre ours/theirs sin entender. git merge --abort y git rebase --abort permiten cancelar operación en condiciones apropiadas. Un tag ligero apunta a commit; anotado incluye metadatos y puede firmarse. Un release en plataforma puede asociar notas y artefactos a tag, no es objeto Git equivalente por sí solo.

.gitignore afecta archivos no seguidos; si un secreto ya se registró, ignorarlo no lo elimina del historial. Revocar/rotar primero y seguir procedimiento autorizado de saneamiento, coordinando copias y referencias. Los archivos grandes binarios pueden usar Git LFS o repositorio de artefactos; versionar grandes resultados en cada commit aumenta tamaño. Los submódulos fijan commit de repo externo; las dependencias de paquetes se fijan en manifiestos/lockfiles según ecosistema.

## 6. Plataformas colaborativas y políticas de repositorio

GitHub, GitLab, Bitbucket y Forgejo ofrecen alojamiento Git y prestaciones como pull/merge requests, issues, revisión, proyectos, CI, registro de artefactos y gestión de permisos. Un PR propone integrar cambios y permite revisar diff, comentar, ejecutar checks y aprobar bajo políticas. No es comando de Git básico. Un fork es copia de repositorio en otro espacio de plataforma con su propia evolución; clone es copia local. Una issue registra tarea, error o discusión; enlazar commits/PR con requisitos mejora trazabilidad. CODEOWNERS puede asociar revisores a rutas según plataforma; protección de ramas exige checks, revisión y evita modificaciones directas según configuración.

Flujos: trunk-based development integra cambios pequeños frecuentes en rama principal con pruebas y feature flags; feature branches breves aíslan trabajo hasta revisión; GitFlow clásico usa main, develop, feature, release y hotfix, con mayor complejidad. Elegir según frecuencia de entrega y mantenimiento de versiones. Semantic Versioning expresa MAJOR.MINOR.PATCH en relación al API público: incompatible, funcionalidad compatible y corrección compatible; versiones pre-1.0 tienen consideraciones propias. No convertir convención de nombre de commit en sustituto de revisión.

El permiso de publicar código se limita a responsables. Tokens personales y claves CI mínimo alcance, expiración y gestión de secretos; no imprimirlos a logs ni compartirlos con PR no confiables. Las ramas protegidas pueden resistir cambios accidentales, no protegen contra toda cuenta comprometida. Revisiones incluyen calidad, seguridad, accesibilidad, pruebas, licencia y efectos en despliegue. Los repositorios de documentación deben tener versión y reconstrucción coherentes con binarios.

## 7. Construcción, generación de código y documentación

Un proceso de build transforma fuentes en artefactos: compila, analiza, empaqueta, prueba y publica. Maven y Gradle para Java, MSBuild/dotnet para .NET, Make/CMake para C/C++, npm/pnpm para JavaScript y herramientas Python como pip/build según proyecto. Un build reproducible fija versiones, entorno, herramientas y dependencias y evita resultados dependientes de fecha/estado no controlado cuando es posible. El lockfile registra resolución exacta conforme a ecosistema; un manifiesto describe dependencias y rangos.

Generación de código parte de modelos/contratos: OpenAPI produce clientes o stubs HTTP; protobuf genera clases y stubs; ORM puede crear código o migraciones desde modelos y hacer ingeniería inversa; herramientas CASE producen modelos/esqueletos. No confiar ciegamente en código generado: verificar versión, opciones, seguridad, compilación y pruebas. Evitar editar salida regenerable directamente; extender mediante clases/parciales o plantillas versionadas. Un generador con entrada no confiable también puede generar código inseguro.

Documentación técnica incluye arquitectura, decisiones ADR (contexto, decisión, consecuencias), interfaces, configuración, dependencias, despliegue, recuperación, datos y operación. Manual de usuario describe tareas, no clases internas. Javadoc, XML docs de C#, Sphinx, MkDocs y Doxygen generan documentación a partir de código o fuentes. OpenAPI puede mantener contrato API. La documentación generada no explica por sí sola el porqué de decisiones ni procedimientos de recuperación. Validar enlaces, ejemplos y versión; separar secretos y datos reales.

## 8. Integración, entrega y despliegue continuos

CI (Continuous Integration) integra cambios pequeños y verifica automáticamente cada integración mediante build y pruebas. Un pipeline puede reaccionar a push, PR, tag o programación. Runner ejecuta jobs, stages organizan dependencias, steps ejecutan comandos. Un artefacto conserva salida; una caché acelera restauración de dependencias, no es almacenamiento fiable de release. Jenkins, GitHub Actions, GitLab CI, Azure Pipelines y otros proporcionan automatización.

Continuous Delivery mantiene software desplegable en cualquier momento mediante pipeline reproducible, con decisión de producción a menudo manual; Continuous Deployment publica automáticamente a producción cambios que superan controles. CD puede referirse a ambos, precisar contexto. El flujo ideal construye una vez y promueve el mismo artefacto firmado a prueba y producción; no recompilar con dependencias nuevas entre entornos. Configuración específica se inyecta separadamente. Infrastructure as Code versiona infraestructura; configuración y secretos tienen controles distintos.

```yaml
name: CI
on: [push, pull_request]
permissions:
  contents: read
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.12"
      - run: pip install -r requirements.txt
      - run: python -m pytest
```

Ejemplo didáctico de GitHub Actions, con versiones de acciones ilustrativas; en producción comprobar versiones soportadas y fijar referencias verificadas (por ejemplo SHA), dependencias y permisos. Requiere pytest instalado por requirements. CI en PR externo no debe entregar secretos ni ejecutar código no confiable con permisos de escritura. Separar build de PR y publicación protegida. Los runners autohospedados requieren aislamiento, limpieza y control de red. Añadir análisis de dependencias, secrets scanning y SAST, pruebas y publicación bajo aprobación cuando corresponda.

Estrategias de despliegue: rolling actualiza instancias progresivamente; blue-green mantiene dos entornos y cambia tráfico; canary dirige pequeño porcentaje al nuevo y amplía según métricas; feature flags desacoplan despliegue de activación funcional. Rollback de código puede no revertir migraciones incompatibles: aplicar cambios expand/contract, añadir campos compatibles, migrar datos, cambiar consumidores y retirar columnas después. Tener backup y ensayo de restauración. Un despliegue exitoso técnicamente no demuestra que objetivo usuario se cumpla: observar tasa de errores, latencia y transacciones reales.

## 9. Pruebas: niveles, técnicas y gestión

Prueba compara comportamiento observado con esperado. Error humano puede introducir defecto, que bajo condiciones se manifiesta como fallo. Verificación comprueba especificación; validación adecuación a uso. Pruebas estáticas revisan artefactos sin ejecutar (reviews, análisis); dinámicas ejecutan software. Unidad prueba componente aislado; integración contratos/interacciones entre componentes; sistema solución completa; aceptación criterios de usuario/negocio. End-to-end comprueba flujo extremo a extremo desde interfaz; no equivale automáticamente a aceptación formal.

Pruebas funcionales evalúan qué hace sistema; no funcionales evalúan cualidades como rendimiento, accesibilidad, seguridad, fiabilidad y compatibilidad. Smoke verifica funciones esenciales de build para decidir continuar; regresión comprueba que cambios no rompan comportamiento anterior; re-testing confirma corrección de un defecto concreto. Carga mide comportamiento esperado, estrés límite, spike picos, endurance/sostenida estabilidad a lo largo del tiempo; utilizar entornos y datos controlados.

Caja negra deriva casos de especificación. Particiones de equivalencia agrupan entradas similares; análisis de valores frontera prueba límites y vecinos; tablas de decisión combinan condiciones; transición de estados verifica eventos válidos e inválidos; prueba por pares selecciona combinaciones para cubrir pares, no todas las interacciones. Caja blanca estudia estructura interna: cobertura de sentencias, decisiones/ramas y condiciones. 100% de líneas no garantiza ramas, ausencia de fallos ni requisitos completos. Cobertura de ramas tampoco garantiza todas las combinaciones de condiciones. Caja gris combina información parcial.

Ejemplo: campo de edad permitido 18..65 inclusive. Particiones: menores de 18, válidos, mayores de 65; considerar no numérico y ausente si interfaz admite. Valores frontera 17,18,19,64,65,66. Para transición de ticket ABIERTO→RESUELTO→CERRADO, probar permitidas, cerrar directamente si prohibido, repetición, reapertura autorizada y concurrente. La expectativa debe incluir estado y efectos laterales (auditoría, mensaje, no cambio si rechazo).

```python
import pytest

def prioridad(impacto):
    if not 1 <= impacto <= 5:
        raise ValueError("impacto")
    return "alta" if impacto >= 4 else "normal"

@pytest.mark.parametrize("n,esperado", [
    (1,"normal"), (3,"normal"),
    (4,"alta"), (5,"alta")
])
def test_validos(n, esperado):
    assert prioridad(n) == esperado

@pytest.mark.parametrize("n", [0,6])
def test_invalidos(n):
    with pytest.raises(ValueError):
        prioridad(n)
```

Este ejemplo prueba fronteras y clases; faltaría tipo de entrada si contrato no asegura entero. Fixtures preparan datos/recursos; teardown limpia; stub devuelve respuestas predeterminadas; mock permite verificar interacciones; fake implementación funcional simplificada; spy observa llamadas. Terminología puede variar por framework. Prueba de integración con base real revela diferencias de SQL que fake en memoria no simula. No hacer depender pruebas unitarias de Internet; una prueba intermitente (flaky) erosiona confianza y requiere investigar causa, no reintentar sin límite.

Un plan de pruebas documenta objetivo, alcance, exclusiones, entorno, datos, criterios entrada/salida, responsabilidades, riesgos y evidencia. Caso contiene ID, precondiciones, entradas, pasos, resultado esperado/obtenido y estado. Defecto registra entorno, versión, pasos reproducibles, severidad técnica y prioridad de corrección (distintas), evidencias sin datos sensibles. No usar datos de producción con información personal sin garantías y autorización; preferir datos sintéticos realistas. La matriz de trazabilidad vincula requisitos a pruebas y defectos. ISTQB aporta glosario y técnicas; ISO/IEC/IEEE 29119 familia de normas de pruebas; ISO/IEC 25010 modelo de calidad de producto (consultar edición aplicable).

## 10. Caso integrado y autoevaluación

Un equipo mantiene aplicación de gestión de incidencias que necesita permitir reasignar expediente. Registra requisito de negocio y autorización en issue; crea rama; escribe prueba de transición válida e inválida, implementa servicio con transacción y control de concurrencia; actualiza OpenAPI y documentación. PR revisa que no se exponga dato personal. CI restaura dependencias fijadas, analiza código, compila, ejecuta unidad e integración, genera artefacto. Entorno de preproducción prueba aceptación y carga; se promueve mismo artefacto con aprobación, después se monitoriza. Si aumenta tasa de errores, rollback de versión compatible o desactivación feature flag; registrar incidente y mejorar pruebas. En retro se observa que una migración no estaba ensayada y se añade caso automatizado.

- ¿git add crea commit? No, actualiza staging.
- ¿git fetch modifica por sí solo archivos del working tree? Normalmente no.
- ¿Revert y reset son equivalentes? No; revert añade commit inverso, reset puede modificar referencias y trabajo.
- ¿Daily Scrum es reunión del jefe para repartir tareas? No, permite Developers inspeccionar y adaptar plan.
- ¿Refinement es evento Scrum obligatorio? No.
- ¿Delivery y deployment continuos son iguales? Delivery mantiene listo; deployment automatiza producción.
- ¿Un test que pasa demuestra ausencia de defectos? No, evidencia solo condiciones comprobadas.
- ¿Qué significa WIP? Trabajo en curso.
- ¿La documentación generada demuestra seguridad? No, necesita revisión y evidencia.
- ¿Una cobertura 100% de líneas demuestra validación de requisitos? No.

## Laboratorio. Flujo completo de colaboración, revisión y pruebas

### Historia de commits y resolución de conflicto

En un repositorio, main apunta a A. Dos personas crean ramas a partir de A. La primera cambia la función calcular prioridad y añade B; la segunda añade C en la misma función. B se integra antes, main apunta a B. Para integrar C, puede actualizar rama mediante merge de main o rebase si es rama privada y política lo permite. Si cambios coinciden en líneas, Git marca conflicto. Resolver no consiste en concatenar versiones; revisar criterios de aceptación. Si B añadió validación de rango y C cambió umbral, conservar ambas cuando no contradicen requisito. Ejecutar pruebas de límites y añadir caso que combine validación y umbral. Tras resolver, git add marca archivo y completar merge o rebase con comando correspondiente.

```bash
git fetch origin
git switch feature/prioridad
git merge origin/main
# Si existe conflicto: editar, comprobar y probar.
git status
git add src/prioridad.py
git commit
git push
```

El commit posterior a merge es necesario cuando operación queda en conflicto; en un merge automático Git puede haber creado commit por sí mismo, y git commit sin cambios no procede. Si se trabaja con rebase en lugar de merge, después de resolver se usa git rebase --continue. No ejecutar ambos indistintamente. Una rama publicada puede no permitir push de historial reescrito; la política de revisión y coordinación se aplica. Antes de ejecutar cualquier comando que descarte cambios, comprobar status/diff y guardar copia autorizada.

### Diseño del pipeline y gates de calidad

El pipeline de una aplicación de gestión comienza con restauración de dependencias según lockfile, compilación y lint. Ejecuta pruebas unitarias rápidas, análisis estático/SCA y detecta secretos; en integración crea base de prueba y aplica migraciones. Los tests HTTP verifican autorización y contrato. El artefacto se construye con metadatos de versión y procedencia, se publica en registro autorizado, y despliegue de preproducción ejecuta smoke, migración/rollback ensayado y pruebas de aceptación. Gate de producción verifica aprobación, artefacto exacto, riesgos y ventana de cambio cuando se requiere. Los secrets de producción solo están disponibles al job autorizado.

Un ejemplo de uso de matrix en CI es ejecutar pruebas en Python 3.11 y 3.12 para plataforma que declara soporte; repetir en Linux y Windows si se distribuye en ambos. El fallo en una combinación significa incompatibilidad de esa combinación, no implica que deba quitarse de matrix para pasar. Las cachés se indexan por SO, versión y hash de lockfile; una caché antigua no debe sobreescribir resolución exacta. Los artefactos de cobertura y resultados XML/JUnit ayudan al diagnóstico, pero su retención y acceso deben seguir política.

### Casos de prueba y cobertura

Una función calcula descuento según rol y cantidad (ejemplo sin implicación de seguridad): si cantidad < 0 rechaza, si rol autorizado y cantidad >= 10 devuelve 10%, en otro caso 0%. Tabla de decisiones:

| Cantidad válida | Rol autorizado y cantidad >=10 | Resultado |
|---|---|---|
| No | Irrelevante | Error |
| Sí | Sí | 10% |
| Sí | No | 0% |

Para cubrir ramas: entrada -1, rol válido y 10, rol no autorizado y 10 o rol válido y 9. Para condiciones en conjunción, probar ambas falsas/verdaderas de manera separada: rol válido 9 y rol no válido 10, además rol válido 10. Las entradas 0,9,10,11 cubren fronteras relevantes. Si el tipo decimal es permitido, 9.99/10.00 son candidatos. Las especificaciones determinan domain; no extrapolar pruebas de entero a cualquier decimal.

Si el código tiene 20 sentencias ejecutables y las pruebas ejecutan 18, cobertura de sentencias=90%. Si hay 8 resultados de ramas posibles y se ejecutan 6, 75%. Los valores se calculan sobre definiciones de herramienta (p. ej. líneas vs sentencias). Una nueva prueba que solo ejecuta sentencias ya cubiertas puede mejorar detección de errores de datos sin subir porcentaje. El mutation testing introduce cambios artificiales para comprobar si pruebas los detectan; un mutante equivalente no puede distinguirse por comportamiento y debe interpretarse con cuidado.

Para un test de integración de repositorio, iniciar BD efímera compatible, aplicar migraciones, insertar datos sintéticos, ejecutar operación, comprobar filas y limpiar. Si se utiliza transacción rollback por cada test, no se verifican ciertos efectos que ocurren al commit o en conexiones paralelas; introducir pruebas específicas. Para test e2e, simular usuario desde interfaz, autenticación de pruebas y confirmación; elegir rutas críticas porque son más lentas y frágiles. Un test de accesibilidad combina automatizado para reglas con revisión manual del flujo.

### Métricas de flujo y planificación

Un equipo recibe 12 tickets por semana y termina 9. Si se mantiene, backlog aumenta 3 por semana. Si WIP de media 6 y throughput promedio 3 por día en régimen estable, Little estima cycle time de 2 días para flujo medido. No mezclar solicitudes nuevas con trabajo iniciado sin aclarar frontera de medida. En Scrum, si Sprint anterior completó 18 puntos, no es garantía de 18 futuro; cambios en complejidad, ausencias y aprendizaje influyen. Los puntos son escala relativa interna si se usan. Un burnup muestra trabajo completado y alcance total; si alcance crece, ambas curvas lo revelan; burndown muestra trabajo restante y puede subir si se añade alcance. No bonificar individualmente por cantidad de puntos: incentiva estimaciones infladas y trabajo fragmentado.

En un plan clásico, tareas A=2, B=4 tras A, C=6 tras A, D=3 tras B y C. Duración 2+6+3=11 días, A-C-D crítico, B holgura 2. A medida que se ejecuta proyecto, el camino crítico puede cambiar. Un riesgo de dependencia de versión externa puede mitigarse con pruebas tempranas y contrato, no con añadir colchón opaco únicamente. Un enfoque iterativo permite validar prototipo y reducir incertidumbre antes de comprometer calendario final.

### Incidente de despliegue

Tras desplegar versión nueva, 5xx pasa de 0,1% a 4% y p95 de 200 a 1100 ms. Canary suministra solo 5% de tráfico, permite pausar expansión. El sistema observa que consulta introducida no usa índice y satura pool. Se retira tráfico de versión, se verifica que esquema anterior sigue compatible, se despliega corrección ensayada con plan de consulta. Si migración hubiera eliminado columna usada por versión previa, rollback de binario no restauraría servicio: expand/contract habría prevenido. El postmortem sin culpabilización registra impacto, detección, respuesta y acciones concretas, por ejemplo prueba de carga con volumen representativo y gate de regresión de latencia. No confundir responsabilidad de mejora con ocultar fallo.

## Ampliación técnica y conceptual

Los siguientes apartados son una selección adaptada de material con autorización expresa de distribución (licencia MIT). Complementan el desarrollo anterior; no sustituyen las fuentes oficiales del tema.

**Fuente de los apartados siguientes:** [Gabrilov / tai, b3_9](https://github.com/gabrilov/tai/blob/main/md/b3_9.md), Copyright (c) 2026 Gabrilov, licencia MIT. Adaptación y selección para esta edición.

### Repositorios locales, centralizados y distribuidos

**Sistemas de Control de Versiones Locales (LVCS)**

Los LVCS representan la forma más simple de control de versiones. En este modelo, todos los archivos versionados y su historia se almacenan exclusivamente en la máquina local del usuario.

Históricamente, herramientas como RCS (Revision Control System) y SCCS (Source Code Control System) implementaban este modelo creando un directorio oculto (típicamente `.RCS` o similar) donde almacenaban "deltas" o parches (las diferencias línea por línea entre versiones de un archivo). 

Ventajas y limitaciones:
- **Simplicidad:** Es fácil de entender y configurar, siendo apto para proyectos puramente individuales.
- **Falta de colaboración:** No proporciona un mecanismo nativo para compartir cambios con otros usuarios o integrar trabajo simultáneo.
- **Baja resiliencia:** Si el disco local falla, se pierde toda la historia del proyecto al constituir un punto único de fallo local.

### Generación automática de código: scaffolding y plantillas

**Evolución hacia la Inteligencia Artificial Generativa (GenAI)**

Recientemente, los avances en inteligencia artificial generativa (GenAI) y los grandes modelos de lenguaje (LLMs) han transformado fundamentalmente el concepto de scaffolding tradicional. 

En lugar de depender exclusivamente de plantillas estáticas predefinidas, los desarrolladores pueden emplear la IA para generar artefactos que sean conscientes del contexto específico de la aplicación.

Entre los elementos que se benefician significativamente de esta generación automática dinámica destacan los esqueletos de controladores REST, las suites de pruebas unitarias y los objetos de transferencia de datos (DTOs, Data Transfer Objects). 

La automatización en la generación de este código base y de mapeo reduce sustancialmente el esfuerzo manual invertido en tareas repetitivas de codificación.

### Documentación técnica integrada: comentarios estructurados y estándares (Javadoc, JSDoc, Doxygen)

**Estructura general de los comentarios**

Un comentario de documentación estructurado debe preceder a la declaración del elemento de la Interfaz de Programación de Aplicaciones (API) que documenta, como puede ser una clase, interfaz, método o espacio de nombres.

El bloque de comentario se compone de dos partes lógicas:
- Descripción: Consiste en una primera frase de resumen obligatoria (que debe ser corta y exacta) y una descripción detallada opcional con información adicional.
- Etiquetas de bloque (Block tags): Directivas especiales precedidas comúnmente por un símbolo `@` o `\` que instruyen al generador sobre cómo formatear una parte específica del comentario (ej. parámetros, valores de retorno).

A nivel sintáctico, en lenguajes derivados de C (como Java o JavaScript), estos comentarios se diferencian de los comentarios multilínea tradicionales añadiendo un asterisco adicional al inicio (`/** ... */`).

**Javadoc (Estándar para Java)**

Introducido con el lenguaje Java en la década de 1990, Javadoc estableció el paradigma fundamental para los comentarios estructurados. 

Es una herramienta estándar que procesa el código fuente y genera páginas web en formato HTML interconectadas. Utiliza etiquetas de bloque (block tags) específicas para definir el contrato de las interfaces. 

Las etiquetas más comunes de Javadoc son:
- `@author`: Describe al autor del código.
- `@version`: Proporciona la versión de la clase o interfaz.
- `@param`: Ofrece información sobre un parámetro de un método o los datos de entrada que requiere.
- `@return`: Proporciona una descripción del valor de retorno de un método.
- `@throws` (o `@exception`): Documenta las excepciones que pueden ser generadas durante la ejecución del método.
- `@see`: Genera un enlace a otro elemento del documento o referencia cruzada.

A nivel de validación, Javadoc soporta comprobaciones a nivel de compilador (a través de opciones como `-Xdoclint`), lo que permite validar el contenido detectando documentación faltante, discrepancias entre las etiquetas y las firmas de los métodos, o puntuación incorrecta.

**Doxygen (Estándar Multilenguaje)**

Doxygen es una herramienta gratuita y de código abierto (bajo licencia GNU GPL) altamente favorecida en la programación de sistemas. 

A diferencia de Javadoc o JSDoc, Doxygen es una herramienta multilenguaje que soporta C++, C#, Java, Python, PHP, Objective-C, entre otros. Extrae las sentencias de los comentarios y crea código HTML formateado o documentos en LaTeX y RTF.

Destaca por sus características avanzadas de visualización y validación:
- Diagramas: Tiene la capacidad de generar diagramas de relaciones complejos (similares a UML), grafos de llamadas (call graphs) y grafos de dependencias de directorios.
- Validación: Puede configurarse para generar alertas (warnings) cuando detecta entidades públicas que carecen de documentación.

### Generación automática de documentación desde el código fuente

**Limitaciones estructurales para la comprensión**

A pesar de su eficiencia técnica, la documentación generada automáticamente recibe críticas frecuentes por su escaso soporte para la "comprensión del programa" (program comprehension), especialmente para perfiles junior o desarrolladores que abordan el proyecto por primera vez.

Las limitaciones radican en la organización de la información:
- **Estructura basada en el código:** La arquitectura del documento resultante suele ser un simple índice basado en el orden lexicográfico de paquetes, clases y métodos.
- **Falta de flujo narrativo:** Carece de un orden de lectura lógico, de un punto de partida claro y de una narrativa adecuada para el aprendizaje conceptual de alto nivel.

Como solución metodológica a este problema, los proyectos de software profesional separan la documentación en dos grandes bloques: la "Referencia de la API" (API Reference), generada automáticamente y orientada a la consulta técnica detallada, y la "Guía del Desarrollador" (Developer Guide), escrita manualmente en estilo libre para explicar conceptos, diagramas y tutoriales.

### DevOps como cultura y práctica asociada al ciclo de vida del software

**Origen y evolución**

El concepto comenzó a gestarse a finales de la década de los 2000 como respuesta a la disfunción tradicional y los silos organizativos existentes entre los desarrolladores (cuyo incentivo es el cambio y la entrega rápida de nuevas funcionalidades) y los operadores de sistemas (cuyo incentivo es la estabilidad y aversión al cambio). 

El término se popularizó en 2009 tras la primera conferencia "DevOps Days" celebrada en Gante (Bélgica), fundada por Patrick Debois, consolidando un marco de trabajo que integraría la agilidad más allá de la fase de codificación, llevándola hasta la fase de entrega y soporte operativo.

**Los pilares fundamentales: El modelo CAMS**

La filosofía y adopción de DevOps en las organizaciones se asienta sobre cuatro pilares fundamentales, articulados habitualmente mediante el modelo o acrónimo CAMS (propuesto originariamente por Damon Edwards y John Willis):

| **Pilar (Acrónimo CAMS)** | **Descripción conceptual** | **Impacto en el ciclo de vida** |
| --- | --- | --- |
| Culture (Cultura) | Colaboración, comunicación y confianza, eliminando los silos organizacionales tradicionales. | Los equipos asumen la responsabilidad compartida. |
| Automation (Automatización) | Uso de la tecnología para automatizar tareas repetitivas de integración, prueba y despliegue. | Minimiza el error humano y acelera la entrega. |
| Measurement (Medición) | Recopilación de telemetría y métricas de rendimiento en tiempo real para tomar decisiones. | Permite la mejora continua basada en datos reales. |
| Sharing (Compartir) | Intercambio transparente de conocimientos, herramientas y lecciones aprendidas de fallos. | Crea un entorno de aprendizaje y evita la culpa. |

### Herramientas de prueba de integración y API: Postman, SoapUI

**SoapUI**

SoapUI es la herramienta de referencia a nivel empresarial para el diagnóstico y prueba de servicios web, especialmente diseñada para arquitecturas orientadas a servicios (SOA) y el protocolo SOAP, aunque también ofrece soporte pleno para servicios REST.

A diferencia de las herramientas más ligeras centradas puramente en peticiones HTTP, SoapUI destaca en entornos corporativos legados y complejos gracias a las siguientes capacidades distintivas:
- **Inspección formal de contratos:** Proporciona capacidades avanzadas para la importación, análisis y generación automática de peticiones a partir de archivos de definición de servicios web como **WSDL** (para SOAP) y **WADL** (para REST).
- **Generación de Mocks:** Permite la creación local y dinámica de servicios simulados (mock services) que responden a las peticiones del cliente, facilitando el diseño de pruebas de integración descendentes (Top-down) cuando el servicio real aún no está desplegado.
- **Scripting avanzado:** La extensión de la lógica de prueba, la parametrización condicional y el control de flujo dentro de SoapUI se programan de forma estándar utilizando el lenguaje **Groovy**.
- **Aserciones y Seguridad:** Ofrece un robusto catálogo de aserciones estructurales y validaciones de seguridad especializadas (como escaneos de inyección y exposición de información sensible) integradas nativamente en la propia herramienta.

### Gestión de defectos: ciclo de vida de un defecto y herramientas de seguimiento

**Herramientas de seguimiento y gestión (Bug Tracking Systems)**

El volumen de incidencias en proyectos de mediano y gran alcance hace inviable su gestión manual, siendo imperativo el uso de herramientas centralizadas conocidas como Sistemas de Seguimiento de Errores (Bug Tracking Systems o Incident Management Tools). Entre los exponentes más consolidados del mercado se encuentran **Jira**, **Bugzilla**, **Mantis** y **GitHub Issues**.

Estas herramientas proveen una base de datos relacional que facilita:
- La asignación de un identificador único (ID) a cada incidencia.
- El almacenamiento de adjuntos probatorios (trazas de log, volcados de memoria, capturas de pantalla).
- La aplicación automática del flujo de trabajo (workflow) según los roles configurados, impidiendo transiciones de estado ilógicas.
- La generación de métricas de calidad, como la densidad de defectos, el tiempo medio de resolución y el índice de rebote (re-open rate).

Un aspecto estructural implementado en estas herramientas y exigido por la norma IEEE 1044 es la categorización obligatoria de cada defecto mediante dos parámetros independientes pero complementarios:

| **Dimensión Analítica** | **Gravedad (Severity)** | **Prioridad (Priority)** |
| --- | --- | --- |
| Enfoque principal | Impacto técnico en la operatividad del sistema. | Urgencia de negocio para su resolución en el tiempo. |
| Evaluador habitual | Probador (Tester) o QA. | Jefe de Proyecto o Product Owner. |
| Niveles de escala | Crítica, Mayor, Menor, Inconsecuente. | Alta, Media, Baja. |

Un defecto estético (como el logotipo de la empresa descentrado en la pantalla de inicio) posee una **Gravedad muy baja** (no bloquea el sistema), pero puede recibir una **Prioridad muy alta** por directriz del negocio dado su impacto comercial.

### Modelo cliente-servidor: CVS y Subversion (SVN)

**Concurrent Versions System (CVS)**

Desarrollado a finales de la década de 1980, CVS fue el primer gran exponente en superar las limitaciones de bloqueo estricto de archivos (file-locking) de los sistemas locales precursores. 

CVS permitió a múltiples desarrolladores trabajar en el mismo proyecto de forma concurrente mediante un modelo de "copiar, modificar y fusionar" (copy-modify-merge). 

Originalmente construido sobre el formato de almacenamiento de revisiones RCS (Revision Control System), CVS presenta defectos de diseño arquitectónico significativos evaluados bajo los estándares actuales de ingeniería de software:
- Carencia de confirmaciones atómicas (atomic commits): Una caída de la red o interrupción durante una subida de código puede dejar el repositorio en un estado parcial e inconsistente, al tratar los cambios archivo por archivo.
- Gestión ineficiente de archivos binarios: Al no aplicar compresión diferencial (delta) a los ficheros binarios, cada modificación exige almacenar una copia completa del archivo, provocando un crecimiento desmesurado del repositorio.
- Incapacidad para versionar directorios: CVS únicamente realiza el seguimiento a nivel de archivos de texto individuales. Tampoco soporta renombrar o mover ficheros de ubicación sin fragmentar y perder la continuidad del historial asociado.
- Numeración disgregada: Los números de revisión (ej. 1.1, 1.2) se incrementan de forma independiente para cada archivo, careciendo del concepto de instantánea global del proyecto.
- Ramificaciones costosas: Las operaciones de bifurcación (branching) y etiquetado (tagging) resultan computacionalmente pesadas, ya que el sistema debe procesar y añadir metadatos a cada archivo del proyecto iterativamente.

**Subversion (SVN)**

Subversion fue introducido en el año 2000 impulsado por CollabNet como un reemplazo directo y natural de CVS, diseñado específicamente para solventar sus debilidades históricas, preservando al mismo tiempo la familiaridad del flujo de trabajo centralizado.

Entre sus aportaciones arquitectónicas más destacadas frente a su predecesor se encuentran:
- Confirmaciones atómicas: SVN trata cada commit como una unidad transaccional indivisible, garantizando que todos los archivos modificados se aplican conjuntamente en el repositorio o ninguno lo hace, preservando la integridad del sistema frente a interrupciones.
- Versionado de primera clase: Otorga control de versiones completo a la estructura de directorios, metadatos (propiedades clave-valor) y operaciones directas de renombrado y movimiento (svn move).
- Gestión óptima de binarios: Utiliza un algoritmo de diferencias binarias (binary deltas) que transmite y almacena únicamente las alteraciones de bytes, ahorrando drásticamente espacio de almacenamiento y ancho de banda.
- Revisiones globales: Cada commit genera un único número de revisión ascendente que aplica a todo el árbol de archivos del repositorio, representando una instantánea (snapshot) completa del estado del proyecto en ese instante temporal.
- Operaciones offline mejoradas: Gracias al directorio administrativo oculto `.svn` (que almacena copias prístinas o intactas de los archivos base tras la descarga), SVN permite ejecutar comandos críticos como `svn diff`, `svn status` o `svn revert` sin requerir conexión inmediata al servidor.
- Bifurcaciones y etiquetas eficientes: Las ramas (branches) y etiquetas (tags) en SVN se implementan internamente como enlaces o copias superficiales de directorios (operaciones de tiempo constante), convirtiéndolas en acciones prácticamente instantáneas (cheap branching).

### Gestión de ramas y etiquetas en sistemas centralizados

**Convención estándar de estructura de directorios**

Dado que Subversion ignora semánticamente qué ruta representa una rama o una etiqueta, la organización y segmentación del desarrollo recae en una convención humana adoptada de forma estandarizada por la industria. 

La disposición arquitectónica recomendada consiste en dotar a cada proyecto de tres subdirectorios de primer nivel en la raíz del repositorio:

```text
Raiz_del_Proyecto/
├── trunk/      (Línea principal de desarrollo)
├── branches/   (Bifurcaciones de desarrollo)
└── tags/       (Instantáneas inmutables)
```
- **Trunk (Tronco):** Actúa como el directorio principal que alberga la línea base de desarrollo activo del proyecto.
- **Branches (Ramas):** Subdirectorio destinado a contener las copias divergentes del código (rutas alternativas) empleadas para el desarrollo paralelo de nuevas características o resoluciones de errores sin comprometer la estabilidad del tronco.
- **Tags (Etiquetas):** Subdirectorio concebido para alojar instantáneas y versiones nominales definitivas del proyecto (por ejemplo, versión 1.0). La distinción fundamental frente a una rama es exclusivamente metodológica: los usuarios adoptan la política estricta de no realizar confirmaciones (commits) sobre el contenido del directorio `tags`, manteniendo así su integridad como punto de control histórico inmutable.

### Flujo de trabajo Git: áreas de trabajo, staging y commits

**Los tres estados fundamentales de un archivo**

Como consecuencia directa de las tres áreas mencionadas, Git categoriza cualquier archivo versionado en uno de estos tres estados inmutables:
- **Modificado (Modified):** El archivo ha sufrido alteraciones o ediciones en el disco local (dentro del Directorio de trabajo), pero esos cambios aún no se han registrado ni marcado para su guardado.
- **Preparado (Staged):** El usuario ha seleccionado el archivo modificado en su versión actual y lo ha marcado (moviéndolo al Índice) para que forme parte de la próxima captura o commit.
- **Confirmado (Committed):** Los datos y modificaciones del archivo han sido guardados de forma segura como una instantánea permanente dentro de la base de datos local (el Repositorio).

### Revisión de código (code review): proceso y herramientas

**Herramientas y automatización en la revisión**

Para optimizar el proceso de MCR y mitigar desafíos como la fatiga del revisor o el exceso de carga cognitiva, las plataformas colaborativas integran tres categorías principales de herramientas especializadas:

| **Categoría de Herramienta** | **Función principal en el proceso de revisión** | **Ejemplos / Aplicaciones tecnológicas** |
| --- | --- | --- |
| Analizadores estáticos (Static Analysis) | Escaneo automático de código buscando patrones inseguros o de estilo. | Herramientas SAST, Linters, SonarQube, CodeQL. |
| Sistemas de recomendación de revisores | Sugerencia del desarrollador más apto basándose en experiencia previa. | Algoritmos de análisis de historial (CHRev). |
| Asistentes de Inteligencia Artificial (IA) | Resúmenes automáticos y sugerencias de refactorización en tiempo real. | GitHub Copilot, GitLab Duo, agentes autónomos. |

### Webhooks y APIs de las plataformas colaborativas

**Interfaces de Programación de Aplicaciones (APIs)**

Las APIs proporcionan un modelo de "atracción" (pull), en el cual las aplicaciones externas solicitan datos de forma estructurada o ejecutan acciones administrativas directamente en la plataforma colaborativa. 

El funcionamiento de las APIs se basa en un paradigma de petición-respuesta (request-response), siendo un mecanismo de naturaleza síncrona. En el contexto de las plataformas como GitHub o GitLab, existen dos arquitecturas principales:
- **REST (Representational State Transfer):** Es el estándar tradicional para servicios web. Se caracteriza por su diseño sin estado (stateless) y su uso de métodos HTTP estándar (GET, POST, PUT, DELETE) asociados a endpoints específicos para realizar operaciones CRUD.
- **GraphQL:** Lenguaje de consultas moderno que ha ganado tracción como alternativa a REST. Su principal ventaja técnica es que evita los problemas de "sobrecarga" (over-fetching) o "falta de datos" (under-fetching), permitiendo al cliente solicitar de forma estructurada y en una única petición HTTP exactamente la información que necesita.

Las APIs son la solución idónea para la construcción de cuadros de mando, integración con sistemas de monitorización y la ejecución programática de tareas administrativas.

**Webhooks (Llamadas de retorno HTTP)**

Los Webhooks, a menudo denominados "APIs inversas", operan bajo un modelo de "empuje" (push) orientado a eventos (event-driven).

Cuando ocurre un evento predefinido en la plataforma colaborativa (como la creación de un nuevo commit, la apertura de una incidencia o la fusión de una rama), la plataforma envía automáticamente una solicitud HTTP POST que contiene una carga útil (payload) en formato JSON hacia una URL previamente registrada por el consumidor.

La implementación empresarial de webhooks exige consideraciones críticas:
- **Seguridad y firmas criptográficas:** Dado que los endpoints de recepción suelen ser públicos, la forja firma la carga útil utilizando un secreto compartido. Habitualmente se emplea el algoritmo **HMAC-SHA256**. El receptor debe recalcular este hash y compararlo con el recibido en la cabecera (por ejemplo, `X-Hub-Signature-256`) para garantizar la autenticidad y que los datos no han sido alterados en tránsito.
- **Respuestas y tiempos de espera (Timeouts):** El servidor receptor debe responder a la petición HTTP de manera inmediata, típicamente con un código `200 OK`, antes de procesar lógicas pesadas. Si la respuesta excede unos pocos segundos, la plataforma colaborativa asumirá que la entrega ha fallado y activará políticas de reintento, lo que puede saturar el sistema.
- **Idempotencia:** Debido a las políticas de reintento de las plataformas, los consumidores deben ser idempotentes, garantizando que si un evento se recibe por duplicado, no se corrompa el estado del sistema.

### Gestión de accesos, permisos y seguridad del repositorio

**Gestión de identidad y Control de Acceso (IAM y RBAC)**

La gestión de accesos se fundamenta en el modelo de Control de Acceso Basado en Roles (RBAC), el cual permite asignar permisos basándose en las responsabilidades laborales en lugar de hacerlo sobre usuarios individuales. 

Las prácticas fundamentales de autenticación y autorización incluyen:
- **Principio de mínimo privilegio**: Cada usuario y cuenta de servicio (incluyendo los runners o agentes de CI/CD) debe poseer exclusivamente los permisos estrictamente necesarios para completar su tarea.
- **Autenticación fuerte**: Es imperativa la obligatoriedad de la autenticación multifactor (MFA) utilizando estándares modernos como FIDO2 o passkeys. 
- **Federación de identidades (SSO)**: Integración con proveedores de identidad corporativos mediante protocolos Single Sign-On como SAML u OIDC, centralizando así el alta y baja de usuarios.

**Fuentes:** [Scrum Guide oficial](https://scrumguides.org/scrum-guide.html); [Manifiesto Ágil](https://agilemanifesto.org/iso/es/manifesto.html); [Git: documentación](https://git-scm.com/docs); [GitHub Actions](https://docs.github.com/actions); [ISTQB](https://www.istqb.org/); [NIST SSDF](https://csrc.nist.gov/pubs/sp/800/218/final); [Métrica v3](https://administracionelectronica.gob.es/). Redacción y ejemplos propios.
