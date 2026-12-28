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


**Fuentes:** [Scrum Guide oficial](https://scrumguides.org/scrum-guide.html); [Manifiesto Ágil](https://agilemanifesto.org/iso/es/manifesto.html); [Git: documentación](https://git-scm.com/docs); [GitHub Actions](https://docs.github.com/actions); [ISTQB](https://www.istqb.org/); [NIST SSDF](https://csrc.nist.gov/pubs/sp/800/218/final); [Métrica v3](https://administracionelectronica.gob.es/). Redacción y ejemplos propios.
