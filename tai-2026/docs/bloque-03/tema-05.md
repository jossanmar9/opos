# Tema 5. Java EE, Jakarta EE y plataforma .NET

**Programa:** arquitectura, componentes, persistencia, seguridad, lenguajes y funciones de los dos entornos y desarrollo de interfaces.

## 1. Plataformas de aplicaciones empresariales

Una aplicación empresarial atiende múltiples usuarios, aplica reglas de negocio, persiste información, integra sistemas y debe mantener disponibilidad, seguridad y trazabilidad. El programador necesita recursos que no conviene reinventar, como gestión de conexiones, transacciones, autorización, serialización, enrutamiento y ciclo de vida de componentes. Java EE/Jakarta EE y .NET proporcionan ecosistemas para estos problemas, aunque no son equivalentes exactos: Jakarta EE es un conjunto de especificaciones empresariales sobre Java; .NET es una plataforma de desarrollo y ejecución con varios marcos para diferentes tipos de aplicaciones.

Una plataforma incluye lenguaje o lenguajes, compilador, formato intermedio, entorno de ejecución, bibliotecas y herramientas. Un framework web añade enrutamiento, procesamiento de peticiones, vistas o API. Un servidor de aplicaciones ofrece un contenedor para componentes, administra recursos y aplica servicios declarativos. Un contenedor de componentes no es lo mismo que un contenedor OCI como Docker: el primero administra objetos y ciclo de vida en el runtime; el segundo aísla procesos y dependencias a nivel de sistema operativo.

Las aplicaciones se pueden organizar en presentación, negocio, persistencia e integración. Esta división es lógica, no implica que cada componente se ejecute en una máquina. Un monolito modular puede tener todas las capas en un proceso. Un servicio remoto exige gestión de fallos de red y contratos más explícitos.

## 2. Java SE, JVM y herramientas

Java SE proporciona lenguaje, API estándar y runtime. El compilador javac traduce archivos .java a bytecode en .class. La JVM carga, verifica y ejecuta clases, interpretando o compilando JIT partes del bytecode. El JDK incluye herramientas de desarrollo y entorno necesario; JRE se emplea históricamente para el entorno de ejecución sin compilador, aunque las distribuciones actuales de Java pueden empaquetarse de otras maneras. Una aplicación AOT puede reducir trabajo en arranque según herramientas, sin eliminar necesidad de comprender el entorno de ejecución.

El classloader localiza clases y recursos; la verificación comprueba propiedades del bytecode; la JVM administra heap y pilas, excepciones y recolección de basura. Un archivo JAR empaqueta clases y recursos mediante formato ZIP con metadatos de manifiesto. Maven define proyecto/dependencias y ciclo de construcción en pom.xml; Gradle ofrece un modelo de tareas y configuración declarativa/programática. Las dependencias se resuelven desde repositorios, sus versiones deben controlarse y verificar integridad/procedencia. javadoc genera documentación de API desde comentarios y firmas.

Los lenguajes de JVM incluyen Java, Kotlin y otros; comparten bytecode pero no necesariamente idénticas reglas de tipos. Java utiliza interfaces, clases, genéricos, excepciones checked y unchecked, anotaciones y lambdas. El recolector evita liberar memoria de objetos manualmente, pero retener referencias innecesarias produce fugas lógicas. try-with-resources cierra recursos AutoCloseable, incluso si hay excepción. Las pilas son por hilo; los objetos pueden compartirse, por lo que un recurso mutable de ámbito aplicación necesita concurrencia segura.

## 3. Evolución Java EE y Jakarta EE

Java EE (antes J2EE) fue la plataforma empresarial de Java. Tras su transferencia a Eclipse Foundation evolucionó como Jakarta EE. Jakarta EE 8 conservó el espacio de nombres javax.* de las API empresariales; Jakarta EE 9 introdujo el cambio a jakarta.* en las especificaciones afectadas. No se renombraron todas las clases java.* ni todas las javax.* de Java SE; JDBC sigue usando java.sql y javax.sql, por ejemplo. Migrar implica modificar imports, descriptores, versión de bibliotecas y probar compatibilidad de servidor. No basta sustituir texto si APIs y requisitos de versión también cambian.

Jakarta EE especifica contratos y pruebas de compatibilidad que implementan productos. Hay plataforma completa, Web Profile para servicios de aplicaciones web y Core Profile para subconjunto ligero de servicios orientado a aplicaciones pequeñas y microservicios. La lista exacta de APIs depende de versión. GlassFish, WildFly, Open Liberty y Payara son ejemplos de servidores/implementaciones con compatibilidad según versión y perfil. Apache Tomcat implementa especificaciones web como Servlet y Pages, no por sí solo toda la plataforma. Spring Framework/Spring Boot es ecosistema distinto que puede integrar Jakarta APIs; no debe confundirse Spring con Jakarta EE.

| API histórica | Nombre Jakarta | Función |
|---|---|---|
| Servlet | Jakarta Servlet | Petición y respuesta HTTP |
| JSP | Jakarta Pages | Vistas del lado servidor |
| JSF | Jakarta Faces | Componentes de interfaz |
| JAX-RS | Jakarta REST | Servicios REST |
| JPA | Jakarta Persistence | ORM y persistencia |
| CDI | Contexts and Dependency Injection | Inyección y ámbitos |
| EJB | Jakarta Enterprise Beans | Componentes empresariales |
| JMS | Jakarta Messaging | Mensajería |
| JTA | Jakarta Transactions | Transacciones |
| Bean Validation | Jakarta Validation | Restricciones de datos |

## 4. Contenedores, componentes y ciclo de vida

Un Servlet recibe peticiones y produce respuestas. El contenedor crea instancias, invoca inicialización, procesa mediante service/doGet/doPost y destruye cuando corresponde. Habitualmente una instancia puede atender peticiones concurrentes, por lo que no se deben guardar datos de usuario en campos mutables del servlet. Variables locales de cada invocación se aíslan, pero servicios compartidos requieren diseño thread-safe. Los filtros interceptan peticiones y respuestas para tareas transversales como trazas, cabeceras, compresión o autenticación. Los listeners reaccionan a eventos de aplicación, sesión o solicitud.

Jakarta REST expone recursos mediante anotaciones como @Path, @GET, @POST y @Produces. El runtime selecciona método por URI, método HTTP, tipo de contenido y otras condiciones. Un proveedor serializa objetos a JSON o XML. La capa de negocio se invoca desde el recurso; evitar que toda lógica quede en métodos HTTP.

```java
import jakarta.ws.rs.*;
import jakarta.ws.rs.core.MediaType;

@Path("/estado")
public class EstadoResource {
    @GET
    @Produces(MediaType.TEXT_PLAIN)
    public String estado() {
        return "operativo";
    }
}
```

El fragmento requiere una aplicación Jakarta REST configurada, un runtime y una ruta base; no es una aplicación autónoma completa. GET consulta el estado y devuelve texto. Para crear recurso se utiliza POST y un cuerpo validado; si crea entidad, 201 y Location suelen ser apropiados. La API no debe devolver datos internos ni traza de excepción sin filtrado.

CDI permite inyectar dependencias con @Inject, seleccionar implementaciones con calificadores y administrar ámbitos: @RequestScoped durante solicitud, @SessionScoped por sesión, @ApplicationScoped a nivel aplicación y @Dependent asociado al objeto que lo usa. El ámbito condiciona concurrencia y ciclo de vida; no se debe inyectar una conexión a base de datos global y mantenerla indefinidamente. Los interceptores encapsulan comportamiento transversal; los productores proporcionan dependencias que requieren creación especializada.

Jakarta Enterprise Beans incluye stateless session beans (sin estado conversacional propio entre llamadas), stateful (mantienen estado de conversación), singleton (instancia del componente en ámbito correspondiente) y message-driven beans que consumen mensajes. Los servicios pueden recibir transacciones y seguridad declarativas gestionadas por contenedor. Stateless no quiere decir que no existan atributos internos, sino que no deben conservar estado específico de cliente entre invocaciones. Los pools reutilizan instancias. Un stateful no debe confundirse con sesión HTTP.

JNDI (Java Naming and Directory Interface) proporciona API de nombres y directorios para localizar recursos, como DataSource, en un contexto. JDBC presenta API para conexiones, sentencias y resultados. Un DataSource facilita obtener conexiones gestionadas por pool. PreparedStatement enlaza parámetros y evita concatenación de valores SQL. El cierre devuelve una conexión al pool si corresponde. Una transacción debe conservar coherencia de operaciones: inyectar varios recursos no garantiza coordinación sin configurar gestor de transacciones y recursos compatibles.

## 5. Persistencia Jakarta Persistence

ORM (object-relational mapping) permite relacionar clases con tablas, atributos con columnas y asociaciones con claves. Jakarta Persistence es especificación; Hibernate ORM y EclipseLink son implementaciones. Una entidad se marca @Entity, requiere identidad @Id y reglas de construcción y mapeo. @GeneratedValue configura generación; @Table y @Column ajustan nombres y restricciones. El mapeo no sustituye un modelo relacional correctamente normalizado.

```java
import jakarta.persistence.*;

@Entity
@Table(name="ticket")
public class Ticket {
    @Id
    private Long id;
    private String estado;
    @Version
    private long version;
    protected Ticket() {}
    public void cerrar() {
        if (!"abierto".equals(estado))
            throw new IllegalStateException();
        estado = "cerrado";
    }
}
```

El fragmento ilustra estado, identidad y control optimista. @Version detecta modificaciones concurrentes mediante versión; si otra transacción cambia la fila, la actualización basada en versión anterior debe fallar y tratarse. EntityManager gestiona contexto de persistencia. Una instancia nueva aún no está gestionada; persist incorpora entidad nueva; managed sincroniza cambios; detached está separada; removed está programada para borrado. merge copia estado a instancia gestionada y devuelve esa instancia; el objeto original puede continuar detached. flush sincroniza cambios con base en el contexto de la transacción, no confirma por sí solo.

@OneToMany, @ManyToOne, @OneToOne y @ManyToMany describen asociaciones; mappedBy identifica lado inverso en asociaciones bidireccionales. Cascade propaga operaciones de persistencia según configuración, no es automáticamente igual a ON DELETE CASCADE de SQL. orphanRemoval puede eliminar un dependiente separado de relación cuando se cumplen condiciones. Lazy loading retrasa carga; eager la solicita conforme a especificación, no necesariamente mediante un único join. Acceder a relaciones en un bucle puede provocar N+1 consultas. Soluciones: fetch join cuando adecuado, entity graphs, proyecciones DTO y consultas por lote; medir antes de modificar.

JPQL consulta entidades y atributos, no nombres físicos de tabla/columna. Criteria API construye consultas programáticamente; native queries ejecutan SQL del motor. El ORM no elimina necesidad de índices, estadísticas o control transaccional. En consultas paginadas con asociaciones múltiples, un join fetch puede multiplicar filas; diseñar consulta para devolver resultados consistentes.

## 6. Seguridad y transacciones en Jakarta

Jakarta Security integra mecanismos de autenticación y almacenamiento/verificación de identidades. Jakarta Servlet permite restricciones declarativas de recursos y roles, y anotaciones de seguridad. @RolesAllowed limita acceso de componente según entorno compatible; @PermitAll permite acceso conforme a otras capas; @DenyAll lo deniega. La autorización debe verificar tanto rol como acceso al objeto: ser técnico no implica poder consultar cualquier expediente. Jakarta Validation define @NotNull, @Size y @Pattern entre otras; validar DTO no sustituye controles de negocio.

Jakarta Transactions define gestión de transacciones; @Transactional puede delimitar ámbito en componentes compatibles. Atributos como REQUIRED (usar existente o crear), REQUIRES_NEW (suspender existente e iniciar otra), MANDATORY (exigir existente), SUPPORTS, NOT_SUPPORTED y NEVER tienen comportamientos distintos. Un servicio que crea expediente y auditoría de negocio puede usar REQUIRED para unidad atómica; REQUIRES_NEW separaría confirmación y podría dejar auditoría de operación que finalmente falla, según propósito. Una transacción distribuida XA coordina recursos participantes mediante protocolo apropiado, con costes y limitaciones. Para mensajes y base, patrón outbox guarda evento en misma transacción y lo publica después con control de duplicados.

La seguridad incluye HTTPS, sesiones con expiración, protección CSRF cuando se usan credenciales automáticas del navegador, codificación contextual de salida y gestión segura de secretos. No incluir contraseña de base de datos en WAR ni pom.xml. Los servidores permiten configuración externa y fuentes de identidad. Las excepciones internas se registran con correlación y respuesta reducida al cliente. Los permisos del proceso deben ser limitados. El despliegue actualiza servidor y dependencias para corregir vulnerabilidades.

## 7. Plataforma .NET y modelo de ejecución

.NET ofrece runtime, bibliotecas y SDK. .NET Framework histórico es una implementación ligada principalmente a Windows; .NET Core inició una línea multiplataforma, unificada bajo nombre .NET desde .NET 5. El CLR (Common Language Runtime) gestiona ejecución de código administrado, tipos, memoria, excepciones y otros servicios. El estándar CLI (Common Language Infrastructure, ECMA-335) describe, entre otros aspectos, sistema de tipos y formato intermedio. C#, F# y Visual Basic son lenguajes importantes del ecosistema.

Los compiladores producen CIL (Common Intermediate Language, históricamente MSIL) y metadatos empaquetados en ensamblados .dll o .exe. El runtime utiliza JIT o técnicas de compilación anticipada. CTS (Common Type System) define tipos y reglas de interacción; CLS (Common Language Specification) establece un subconjunto/reglas que facilita interoperabilidad de APIs públicas entre lenguajes. BCL (Base Class Library) aporta colecciones, E/S, red, criptografía y otros servicios. El GC gestiona memoria administrada; IDisposable y using permiten liberación determinista de recursos no gestionados o recursos que necesitan cierre, independientemente de GC.

SDK incluye CLI dotnet, compiladores, plantillas y herramientas. dotnet restore resuelve dependencias NuGet; dotnet build compila; dotnet test ejecuta pruebas; dotnet publish prepara artefactos para distribución. Los proyectos usan archivos .csproj y MSBuild. Una publicación puede depender del runtime instalado o ser autocontenida según configuración; tamaño, compatibilidad y actualizaciones varían. ASP.NET Core ejecuta aplicaciones web sobre .NET moderno; Kestrel es servidor web y puede operar directamente o tras proxy/IIS según entorno. IIS es servidor de Windows, no el runtime .NET.

## 8. ASP.NET Core y componentes

ASP.NET Core procesa peticiones mediante pipeline de middleware. Cada middleware puede ejecutar lógica antes/después de siguiente componente o terminar la respuesta. El orden importa: autenticación precede autorización, y el endpoint se ejecuta tras resolución y controles apropiados. El enrutamiento asocia solicitudes a endpoints; controladores MVC o Minimal APIs ejecutan lógica. Una aplicación MVC separa controladores, modelos y vistas Razor. Razor Pages organiza páginas con comportamiento servidor; Blazor permite UI de componentes con distintos modelos de renderizado y ejecución, incluso WebAssembly en cliente y servidor según modalidad.

```csharp
var builder = WebApplication.CreateBuilder(args);
var app = builder.Build();
app.MapGet("/estado", () => Results.Ok(
    new { estado = "operativo" }));
app.Run();
```

Este ejemplo Minimal API devuelve JSON de estado HTTP 200 al solicitar /estado. No configura autenticación ni dependencias externas. En servicios reales se registran dependencias en builder.Services, se configuran autenticación/autorización y se definen contratos de entrada/salida. DI distingue Singleton (una instancia en contenedor), Scoped (normalmente por petición web) y Transient (nueva al solicitar). Inyectar servicio Scoped en Singleton es una dependencia de vida incompatible si captura la instancia y puede mezclar peticiones.

C# incluye propiedades, delegates, events, LINQ y async/await. Task representa operación asíncrona; await cede ejecución mientras espera resultado sin bloquear necesariamente un hilo. No equivale a lanzar un hilo por operación. LINQ permite composición de consultas sobre IEnumerable en memoria e IQueryable traducible por proveedor, por ejemplo EF Core a SQL. La ejecución puede diferirse hasta enumeración; ToList materializa. Invocar lógica no traducible en filtro puede resultar en error o ejecución fuera del proveedor según versión y operación.

## 9. Acceso a datos, seguridad e interfaces .NET

ADO.NET proporciona conexiones, comandos, parámetros, lectores y estructuras como DataSet. Un DataReader permite recorrido conectado, hacia delante en uso habitual; DataSet representa datos desconectados. DbConnection y DbCommand son abstracciones de proveedores. Entity Framework Core es ORM: DbContext representa sesión de trabajo y seguimiento, DbSet entidad consultable, migrations evolucionan esquema y SaveChanges persiste cambios en unidad transaccional según proveedor. DbContext no es seguro para uso simultáneo de múltiples hilos; normalmente se crea por ámbito de petición.

```csharp
var abiertos = await db.Tickets
    .Where(t => t.Estado == "abierto")
    .OrderBy(t => t.Id)
    .Select(t => new { t.Id, t.Estado })
    .ToListAsync();
```

La consulta LINQ proyecta solo campos necesarios y ordena. Requiere modelo EF y referencias correspondientes; ejemplo parcial, no proyecto autónomo. AsNoTracking es útil para consultas de solo lectura cuando no se requiere seguimiento. Include carga asociaciones; la carga diferida debe controlarse para evitar consultas N+1; proyección DTO reduce transferencia. Tokens de concurrencia permiten detectar conflictos; capturar DbUpdateConcurrencyException y decidir recarga o resolución explícita. Migrations se versionan, se ensayan y no se aplican sin control en despliegues concurrentes.

ASP.NET Core distingue autenticación de autorización. Authentication middleware construye principal; Authorization aplica roles y políticas, atributos [Authorize] o RequireAuthorization. Identity administra usuarios y credenciales en aplicaciones que lo requieren; OAuth 2.0 y OpenID Connect permiten integración con proveedor externo adecuado. No confiar solo en que un botón esté oculto. La protección de datos de ASP.NET Core protege ciertos valores como cookies y tokens antifalsificación mediante claves gestionadas; compartir claves de forma segura entre réplicas puede ser necesario. Secret Manager es útil para desarrollo local, no almacén de secretos de producción.

Interfaces: WinForms y WPF se orientan al escritorio Windows; WPF usa XAML y binding, con patrones MVVM frecuentes. .NET MAUI permite interfaces multiplataforma en plataformas soportadas; Blazor y ASP.NET Core permiten interfaz web. En Java, Swing y JavaFX son tecnologías de UI de escritorio (JavaFX se distribuye aparte de Java SE moderno); Jakarta Faces y Pages se enfocan a web servidor. JSF/Faces mantiene árbol de componentes y ciclo de procesamiento; Pages genera servlet desde plantilla. Para UI moderna cliente pueden utilizarse HTML/CSS/JS consumiendo API de ambos backends. Diseñar teclado, accesibilidad y respuesta asíncrona es responsabilidad de la solución, no garantía del framework.

## 10. Comparación y caso práctico

| Aspecto | Java/Jakarta EE | .NET |
|---|---|---|
| Runtime | JVM | CLR |
| Intermedio | Bytecode | CIL |
| Paquetes | JAR, WAR, EAR | Assembly, NuGet |
| DI | CDI | Contenedor DI |
| Web | Servlet, REST, Faces | ASP.NET Core |
| Persistencia | JDBC, Jakarta Persistence | ADO.NET, EF Core |
| Transacciones | Jakarta Transactions | DbTransaction, System.Transactions |
| Build | Maven o Gradle | MSBuild y dotnet |
| Interfaz escritorio | Swing / JavaFX | WPF / WinForms |

Una sede de tramitación requiere consultar expedientes y cambiar estado con autorización de unidad. En Jakarta se implementa recurso REST, servicio CDI transaccional, EntityManager y DTO; en .NET controlador/endpoint, servicio inyectado, EF Core y DTO. Ambos validan entrada, determinan identidad en servidor y verifican acceso por unidad. Ambos usan pool, transacciones, control optimista y logs. El frontend no recibe entidades completas. Se prueba el servicio con dependencias simuladas y se hacen pruebas de integración con motor real. La elección se basa en experiencia, compatibilidad, soporte, operación y mantenimiento, no en asumir que un runtime es automáticamente más seguro o rápido.

## 11. Autoevaluación razonada

- ¿Jakarta Persistence es Hibernate? No, una especificación y una implementación.
- ¿JVM y CLR ejecutan código intermedio? Sí, con mecanismos de ejecución distintos.
- ¿El cambio javax a jakarta afecta a JDBC? No a los paquetes de JDBC de Java SE.
- ¿Qué significa Scoped en ASP.NET Core? Una instancia por ámbito, normalmente petición.
- ¿SaveChanges o flush equivalen siempre a commit exterior? No; dependen de la transacción que los contiene.
- ¿Un servlet compartido debe guardar el usuario actual en un campo? No, puede atender solicitudes simultáneas.
- ¿Tomcat solo implementa toda Jakarta EE? No, es un contenedor que implementa determinadas especificaciones web.
- ¿Qué es N+1? Una consulta inicial seguida de consultas adicionales por cada elemento al cargar relaciones.

## Laboratorio. Desarrollo paralelo de una API en ambos ecosistemas

### Contrato y organización

Se necesita servicio de consulta que exponga GET /tickets/{id} y devuelva id y estado al técnico autorizado, 404 si no existe o no es visible según política, y 400 si parámetro mal formado. Se introduce una capa servicio que recibe identidad y no permite consultar cualquier id. Se debe distinguir entidad persistente con campos internos y DTO público; devolver objeto ORM directamente puede provocar serialización de relaciones lazy, recursión y exposición. El endpoint no abre conexiones manualmente si dispone de gestor/pool; el contenedor define ciclo de vida.

En Jakarta, un recurso REST recibe @PathParam, llama a un bean CDI e incorpora SecurityContext o mecanismo de identidad. Las excepciones de dominio se traducen con ExceptionMapper u otro mecanismo centralizado. El DTO se serializa con JSON Binding o proveedor configurado. Bean Validation comprueba entradas simples; autorización verifica pertenencia a unidad y rol. Una consulta con cláusula WHERE id=:id AND unidad_id=:unidad limita en datos según contexto autorizado. La identidad no procede de unidad indicada en body/URL sin comprobación.

En .NET, un endpoint Minimal API o controller recibe parámetro tipado, ClaimsPrincipal y servicio inyectado. Un policy handler puede verificar requisito de acceso al recurso o el servicio utilizar dominio/autorización de objeto. DbContext se registra por ámbito; consulta asíncrona con proyección DTO y cancelación conforme a entorno. Devolver Results.NotFound() o IActionResult según estilo. No compartir DbContext entre tareas paralelas.

```csharp
public record TicketDto(long Id, string Estado);

public sealed class ConsultaTickets {
    private readonly AppDbContext db;
    public ConsultaTickets(AppDbContext db) {
        this.db = db;
    }
    public Task<TicketDto?> Uno(long id, int unidad) {
        return db.Tickets.AsNoTracking()
            .Where(x => x.Id == id && x.UnidadId == unidad)
            .Select(x => new TicketDto(x.Id, x.Estado))
            .SingleOrDefaultAsync();
    }
}
```

Es un fragmento conceptual que requiere modelo, paquetes/imports EF Core, configuración y servicio de identidad. La unidad debe obtenerse de autorización validada, no tomarse del usuario sin control. SingleOrDefaultAsync exige cero o una fila; si aparecen varias por incoherencia, señala problema. Una PK única evita duplicación en tabla. La proyección reduce exposición y AsNoTracking evita seguimiento innecesario.

### Transacciones y concurrencia

Dos técnicos leen ticket abierto con versión 5 y ambos intentan reasignarlo. Una actualización de control optimista incluye WHERE id=... AND version=5 y aumenta versión. Primera modifica una fila y versión 6; segunda, cero. Jakarta Persistence con @Version y EF Core con concurrency token implementan esta idea según configuración. La aplicación decide si devuelve conflicto al usuario, recarga o reintenta operación si conserva intención. Ignorar conflicto y sobrescribir elimina beneficio. Un bloqueo pesimista reserva filas hasta final de transacción; útil en situaciones de alta contención si se controla duración y orden de bloqueo.

Un servicio que realiza cambios en dos tablas debe delimitar transacción. En Jakarta, @Transactional con semántica de excepción según especificación/configuración; en EF Core SaveChanges agrupa cambios de una llamada si proveedor soporta transacción, o BeginTransaction explícita si hay varias operaciones. Si después de commit se envía correo y el SMTP falla, no se puede deshacer automáticamente mediante rollback de transacción ya confirmada. Outbox o tarea registrada permite reintento sin perder intención. El diseño no debe sujetar transacción SQL a una larga comunicación externa salvo requisitos y garantías específicos.

### Vista, navegación e interfaces

Jakarta Faces usa componentes declarativos, binding y ciclo de vida. De forma simplificada, restaura vista, aplica valores de petición, realiza validaciones/conversiones, actualiza modelo, invoca aplicación y renderiza respuesta, con variaciones según contexto/configuración. Si falla validación, se evita invocar acción de negocio según flujo. JSP/Pages genera contenido servidor, expresiones EL acceden a modelo y bibliotecas de etiquetas permiten iterar sin scriptlets. Facelets usa plantillas XHTML para Faces. No introducir SQL en una vista; separar presentación.

ASP.NET Core MVC utiliza modelos/controladores y Razor; el model binding obtiene datos de ruta/query/form/body según reglas, model validation aplica atributos y reglas. Las Razor Pages organizan comportamiento por página y handlers. Una interfaz WPF suele usar binding desde View a ViewModel, comandos y notificación de cambio (INotifyPropertyChanged), mientras JavaFX emplea propiedades observables, eventos y FXML como opción. El acceso a UI de escritorio debe realizarse en hilo gráfico según toolkit; tareas lentas en background y publicación segura de resultado al hilo apropiado. Un evento de botón que ejecuta consulta de 10 segundos en hilo UI congela ventana aunque backend sea funcionalmente correcto.

### Despliegue, configuración y diagnóstico

El WAR incluye recursos web, clases y dependencias apropiadas; EAR puede agrupar módulos empresariales según servidor. El servidor proporciona APIs de plataforma, por lo que empaquetar implementaciones incompatibles provoca conflictos de classloader. En Maven se usa scope provided para dependencias aportadas por contenedor cuando corresponde. Un JAR ejecutable de framework con servidor embebido tiene modelo diferente. En .NET, el SDK produce ensamblados y dependencias, configuración puede provenir de appsettings, variables de entorno y proveedores externos. La precedencia se comprueba; no grabar secretos de producción en appsettings.json.

Ejemplos de diagnóstico: ClassNotFoundException tras migración Jakarta por dependencia antigua con paquete javax empresarial; solucionar alineando versión de API/runtime, no añadiendo todas las librerías indiscriminadamente. LazyInitializationException de Hibernate indica acceso a asociación diferida fuera de contexto adecuado; ajustar consulta DTO y límites transaccionales, no abrir sesiones infinitas. En EF Core, mensaje de segunda operación iniciada en mismo DbContext antes de completar anterior revela uso simultáneo no soportado: esperar llamadas o usar contextos por operación. En ASP.NET Core, servicio Scoped capturado por Singleton genera riesgo de datos de una petición en otra; cambiar ciclo de vida y diseño.

La aplicación debe publicar métricas de latencia, tasa de errores, uso de pool, memoria y CPU, registrar correlaciones sin PII y ofrecer health check con criterio adecuado. La portabilidad del runtime no asegura que rutas de archivos, fuentes, zona horaria, dependencias nativas o permisos coincidan entre Windows y Linux. Probar despliegue en plataforma destino, no solo en IDE.


## Profundización. Comparación de APIs y responsabilidades empresariales

### Mensajería e integración empresarial

Jakarta Messaging ofrece abstracciones para enviar y recibir mensajes mediante proveedor compatible. Una cola se utiliza típicamente para consumo punto a punto y un topic para publicación/suscripción. El productor entrega mensaje al destino y el consumidor recibe según reglas de sesión, confirmación y suscripción. Un message-driven bean recibe de forma asíncrona bajo gestión de contenedor. Los mensajes pueden representar texto, bytes u otras formas soportadas; evitar serialización de objetos no confiables. La transacción puede coordinar mensaje y BD si recursos y gestor lo soportan. No prometer entrega exactamente una vez a cualquier sistema externo sin idempotencia.

En .NET se integran clientes de mensajería apropiados (por ejemplo AMQP, Kafka o servicios de cola) y workers mediante BackgroundService/IHostedService cuando procede. Un servicio en background tiene ciclo de vida independiente de petición; no se debe capturar DbContext Scoped de una solicitud al encolar trabajo. Crear ámbito por tarea cuando resulte necesario, controlar cancelación y mensajes duplicados, liberar recursos en cierre. A diferencia de una petición, un worker puede seguir trabajando después de desconexión de cliente; la UI consulta estado persistente. JAX-WS/Jakarta XML Web Services y WCF histórico han servido integraciones SOAP en ecosistemas distintos; verificar qué APIs incluye versión objetivo (Jakarta EE y .NET modernos han cambiado componentes y soporte). No considerar toda tecnología histórica parte obligatoria del runtime actual.

### Sistemas de tipos y excepciones

Java distingue tipos primitivos y referencias; int no es Integer, autoboxing convierte cuando procede y un Integer null convertido a int puede fallar. .NET distingue tipos de valor y referencia; una struct se copia por valor en asignación ordinaria, aunque campos que son referencias siguen apuntando a mismos objetos. Boxing convierte valor a representación de objeto; unboxing requiere tipo compatible. C# nullable value types como int? permiten ausencia; nullable reference types añaden análisis estático y anotaciones, no una garantía de que jamás se reciba null. Java no tiene operador nullable equivalente integrado, se usan convenciones/anotaciones y Optional según contrato.

En Java una excepción checked debe capturarse o declararse cuando corresponda; RuntimeException y Error tienen reglas distintas. C# no exige declaración checked. No capturar toda Exception para devolver siempre null: se pierde causa y se confunde ausencia con fallo. Un servicio traduce error de concurrencia a conflicto y un error de validación a 400/422 según contrato. Un error no previsto se registra y retorna respuesta genérica. Se conserva causa en logs protegidos, no se revela base de datos. Una función async de C# que retorna Task puede propagar excepciones al await; un método async void generalmente se reserva a cierto manejo de eventos porque no ofrece Task al llamador. Java CompletableFuture permite composición asíncrona; excepciones se tratan mediante mecanismos de futuro, y el pool de ejecución se controla. No iniciar tareas ilimitadas.

### Ejercicio de inyección de dependencias

Supongamos un servicio de fecha que genera justificante con hora actual. Si invoca directamente reloj de sistema en lógica, probar fecha límite requiere manipular entorno. Definir contrato Reloj. En Java pasar Clock por constructor y usar Instant.now(clock); en .NET moderno puede usarse TimeProvider o abstracción propia. Un test inyecta reloj fijo, produce resultado reproducible. Una dependencia de ámbito aplicación que solo utiliza reloj inmutable puede ser segura como singleton; un servicio que guarda usuario actual en campo no. El ejemplo ilustra por qué scopes deben elegirse por vida de datos y seguridad, no por deseo de reutilizar todo.

### Autorización y almacenamiento

En ambos entornos un principal autenticado puede tener claims de identidad, rol y unidad. Un claim se obtiene de credencial validada y proveedor confiable, pero ciertos datos de autorización pueden quedar desactualizados. Decidir si se consulta autorización por objeto en BD, caché de permisos con expiración/revocación o servicio central. Un JWT firmado ofrece integridad y autenticidad bajo validación de firma, issuer, audience, tiempos y demás reglas, no cifrado por defecto. No colocar expedientes ni secretos en payload. En cookie de sesión se priorizan HttpOnly, Secure y protección CSRF; en bearer token se atiende robo y exposición. Roles y políticas se documentan mediante matriz, y endpoints se prueban directamente.

El acceso ADO.NET/JDBC de bajo nivel da control sobre SQL y resultados, útil para consultas complejas; un ORM facilita unidad de trabajo y mapeo, pero puede introducir consultas inesperadas. Una consulta sobre entidad más 50 entidades hijas con carga diferida puede producir 51 consultas: 1+50. Una proyección agregada puede reducir a una consulta, aunque join de varias colecciones puede multiplicar filas. Medir número de round trips y datos transferidos. Si la pantalla solo muestra conteo, no recuperar 50 listas. Usar migraciones con esquema versionado, probar motor y dialecto reales: EF Core/InMemory y repositorios falsos no reproducen constraints y transacciones del SGBD. En Jakarta un entorno de prueba de proveedor real valida JPQL y mapeo.


**Fuentes:** [Jakarta EE: especificaciones](https://jakarta.ee/specifications/); [tutorial Jakarta EE](https://jakarta.ee/learn/); [Microsoft Learn: .NET](https://learn.microsoft.com/dotnet/); [ASP.NET Core](https://learn.microsoft.com/aspnet/core/); [EF Core](https://learn.microsoft.com/ef/core/); [ECMA-335](https://ecma-international.org/publications-and-standards/standards/ecma-335/). Ejemplos y explicación originales.
