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

## Ampliación técnica y conceptual

Los siguientes apartados son una selección adaptada de material con autorización expresa de distribución (licencia MIT). Complementan el desarrollo anterior; no sustituyen las fuentes oficiales del tema.

**Fuente de los apartados siguientes:** [Gabrilov / tai, b3_5](https://github.com/gabrilov/tai/blob/main/md/b3_5.md), Copyright (c) 2026 Gabrilov, licencia MIT. Adaptación y selección para esta edición.

### Servlets: base del procesamiento web

**Configuración y mapeo (Anotaciones vs XML)**

La especificación permite configurar los Servlets de dos formas, siendo las anotaciones el método preferente desde Java EE 6.

1.  **Anotación `@WebServlet`**:
- Se coloca directamente en la clase Java.
- Atributos clave:
- `urlPatterns` o `value`: Define los patrones de URL que invocan al Servlet (ej. `/login`, `/api/*`).
- `name`: Nombre lógico del Servlet.
- `initParams`: Define parámetros de inicialización específicos mediante `@WebInitParam`
- `asyncSupported`: Booleano que habilita el procesamiento asíncrono.

    **Ejemplo de código:**
    ```java
    @WebServlet(name = "MiServlet", urlPatterns = {"/proceso"}, asyncSupported = true)
    public class MiServlet extends HttpServlet { ... }
    ```

2.  **Descriptor de despliegue (`web.xml`)**:
- Método tradicional y obligatorio en versiones antiguas (J2EE).
- Útil para configurar servlets de terceros o sobrescribir configuraciones sin recompilar.
- Requiere definir `<servlet>` (clase) y `<servlet-mapping>` (URL)

### JAX-RS: servicios web RESTful

**Inyección y Extracción de Parámetros**

Una de las características más potentes de JAX-RS es la capacidad de inyectar información de la solicitud HTTP directamente en los argumentos de los métodos Java mediante anotaciones específicas. Esto evita tener que parsear manualmente la `HttpServletRequest`.

1.  **`@PathParam`**: Extrae valores de la plantilla de la URI definida en `@Path`.
- Ejemplo: Para `@Path("/users/{username}")`, el método `getUser(@PathParam("username") String user)` capturará el valor de `{username}`.
2.  **`@QueryParam`**: Extrae parámetros de la cadena de consulta (query string) de la URL (después del `?`).
- Ejemplo: Para `/users?role=admin`, se usa `getUsers(@QueryParam("role") String role)`.
3.  **`@FormParam`**: Extrae datos enviados en el cuerpo de una petición POST con tipo `application/x-www-form-urlencoded` (formularios HTML).
4.  **`@HeaderParam`** y **`@CookieParam`**: Permiten acceder a valores de cabeceras HTTP específicas y cookies respectivamente.
5.  **`@Context`**: Inyecta objetos de contexto del entorno JAX-RS, como `UriInfo` (información completa de la URI), `HttpHeaders`, `SecurityContext` o incluso `HttpServletRequest`.

### JDBC y gestión de Datasources

**Arquitectura JDBC y Componentes Principales**

La API JDBC se divide en dos partes fundamentales: una interfaz a nivel de aplicación (utilizada por los desarrolladores) y una interfaz de proveedor de servicios (SPI) que implementan los fabricantes de bases de datos a través de **controladores (drivers)**. Esto garantiza la independencia de la base de datos: el mismo código Java puede funcionar con Oracle, PostgreSQL o MySQL simplemente cambiando el driver.

Los componentes esenciales del paquete `java.sql` incluyen:
- **`DriverManager`**: Clase tradicional para gestionar una lista de drivers de base de datos. Actúa como una factoría de conexiones en aplicaciones standalone (fuera de un servidor de aplicaciones).
- **`Connection`**: Representa una sesión física con la base de datos.
- **`Statement` / `PreparedStatement`**: Objetos utilizados para enviar sentencias SQL al servidor. `PreparedStatement` es precompilado y ofrece mayor seguridad (contra inyección SQL) y rendimiento.
- **`ResultSet`**: Representa el conjunto de resultados de una consulta, actuando como un cursor o iterador sobre los datos.

### Componentes de lógica y negocio

**gRPC services**

**gRPC** (Google Remote Procedure Call) es un marco de trabajo moderno de alto rendimiento y código abierto que puede ejecutarse en cualquier entorno. Permite conectar servicios de manera eficiente dentro y entre centros de datos, con soporte para balanceo de carga, rastreo, verificación de estado y autenticación. En el ecosistema .NET (especialmente desde .NET Core 3.0 y consolidado en .NET 5/6/7/8), gRPC se ha convertido en el estándar de facto para la comunicación síncrona entre microservicios, reemplazando a WCF y compitiendo con REST en escenarios de alto rendimiento.

### Web API: servicios REST

**Arquitectura: Controladores vs Minimal APIs**

En las versiones modernas de .NET (.NET 6/7/8), existen dos enfoques principales para construir servicios REST:

1.  **Controladores (Enfoque Clásico y Estructurado):**
- Se basa en clases que heredan de **`ControllerBase`**. Es fundamental para el examen distinguir que **NO** deben heredar de `Controller` (usado en MVC con vistas), ya que `Controller` añade la sobrecarga de soporte para Vistas (Razor), innecesaria en una API pura.
- Se decoran con el atributo **`[ApiController]`**, que habilita características opinadas como la validación automática del modelo (Devuelve 400 Bad Request si el modelo es inválido) y la inferencia de orígenes de enlace (Binding).

2.  **Minimal APIs (Enfoque Moderno y Ligero):**
- Introducidas en .NET 6, permiten definir endpoints directamente en el archivo `Program.cs` usando métodos de extensión sobre `WebApplication` (`app`).
- Reducen drásticamente el código repetitivo (boilerplate), eliminando la necesidad de clases controladoras para microservicios sencillos.
- Ejemplo de sintaxis:
        ```csharp
        app.MapGet("/api/saludo", () => "Hola Mundo");
        ```

**Enrutamiento y Verbos HTTP**

El enrutamiento en Web API determina qué método de la clase controladora o qué delegado (en Minimal API) debe ejecutarse para una petición específica.
- **Attribute Routing (Enrutamiento por Atributos):** Es el estándar en Web API. Se define mediante el atributo `[Route(...)]` a nivel de controlador o acción.
- Ejemplo: `[Route("api/[controller]")]`. El token `[controller]` se sustituye automáticamente por el nombre de la clase (menos el sufijo "Controller").
- **Mapeo de Verbos HTTP:** Los métodos se decoran con atributos que corresponden a los verbos del protocolo HTTP, implementando la semántica REST:

| Atributo | Verbo HTTP | Semántica REST (CRUD) | Idempotente |
| --- | --- | --- | --- |
| `[HttpGet]` | GET | **Read**: Recuperar recursos. No debe tener efectos secundarios. | Sí |
| `[HttpPost]` | POST | **Create**: Crear un nuevo recurso. | No |
| `[HttpPut]` | PUT | **Update**: Actualizar/Reemplazar un recurso completo. | Sí |
| `[HttpPatch]` | PATCH | **Update**: Modificación parcial de un recurso. | No (generalmente) |
| `[HttpDelete]` | DELETE | **Delete**: Eliminar un recurso. | Sí |

### gRPC services

**Arquitectura y Fundamentos Técnicos**

La arquitectura de gRPC se diferencia radicalmente de los servicios REST tradicionales y se asienta sobre dos tecnologías clave que le confieren su velocidad y eficiencia:

1.  **Protocolo de Transporte HTTP/2:** gRPC requiere obligatoriamente **HTTP/2**. Esto permite características avanzadas no disponibles en HTTP/1.1, como:
- **Multiplexación:** Varias solicitudes pueden enviarse simultáneamente sobre una única conexión TCP.
- **Streaming bidireccional:** Cliente y servidor pueden enviar flujos de mensajes simultáneamente.
- **Compresión de cabeceras:** Uso del algoritmo HPACK para reducir el tamaño de los metadatos.
- **Formato binario:** El transporte es inherentemente binario, no de texto.

2.  **Protocol Buffers (Protobuf):** Es el mecanismo de serialización y Lenguaje de Definición de Interfaz (IDL) predeterminado.
- **Serialización Binaria:** A diferencia de JSON o XML (texto), Protobuf serializa los datos estructurados en un formato binario extremadamente compacto. Esto reduce el ancho de banda y la carga de CPU necesaria para la serialización/deserialización.
- **Tipado Fuerte:** Los mensajes y servicios se definen con tipos de datos estrictos, eliminando la ambigüedad en la estructura de los datos.

### ADO.NET: acceso a datos de nivel bajo

**Modos de Operación: Conectado vs. Desconectado**

Esta distinción es crítica para el examen y define cómo se comporta la aplicación respecto a los recursos del servidor.

| Característica | Modo Conectado | Modo Desconectado |
| --- | --- | --- |
| **Componente Clave** | `DataReader` | `DataSet` / `DataTable` |
| **Gestión de Conexión** | La conexión debe estar **abierta** mientras se leen los datos. | La conexión se abre solo para traer los datos (`Fill`) y se cierra inmediatamente. Se reabre brevemente para guardar cambios (`Update`). |
| **Uso de Memoria** | **Bajo**. Solo almacena una fila a la vez en el buffer. | **Alto**. Carga todos los datos consultados en la memoria del cliente/servidor. |
| **Funcionalidad** | Lectura rápida, secuencial (adelante). No permite editar. | Navegación flexible, edición, ordenación y filtrado en memoria. |
| **Escenario Ideal** | Listados rápidos, exportaciones, alto rendimiento. | Aplicaciones que requieren trabajar con datos offline o pasar datos entre capas. |

### Entity Framework Core

**Estrategias de Carga: Lazy, Eager y Explicit Loading**

La gestión de cómo y cuándo se cargan los datos relacionados (relaciones entre tablas) es crítica para el rendimiento.

1.  **Eager Loading (Carga Ansiosa):**
- Se cargan los datos relacionados junto con la consulta principal en un solo viaje a la base de datos (o pocos viajes optimizados).
- **Implementación**: Se utiliza el método **`.Include()`** y `.ThenInclude()`.
- Comportamiento: Es el método recomendado para evitar problemas de rendimiento N+1. Estudios experimentales muestran que EF Core es muy eficiente en operaciones de lectura complejas usando esta estrategia, aunque puede consumir más memoria si se traen grafos de objetos muy grandes innecesariamente.

2.  **Lazy Loading (Carga Perezosa):**
- Los datos relacionados se cargan de forma transparente bajo demanda cuando se accede a la propiedad de navegación.
- **Implementación**: Requiere marcar las propiedades de navegación como `virtual` e instalar el paquete `Microsoft.EntityFrameworkCore.Proxies`.
- Consideración: **No está habilitado por defecto** en EF Core (a diferencia de EF6) para prevenir problemas de rendimiento ocultos. Puede generar el problema "N+1 selects" si no se usa con cuidado.

3.  **Explicit Loading (Carga Explícita):**
- Los datos relacionados se cargan manualmente en un momento posterior utilizando la API del `DbContext`.
- **Implementación**: Uso de `Entry(entidad).Collection(x => x.Items).Load()`.
- Uso: Útil cuando se necesita aplicar filtros a los datos relacionados antes de cargarlos.

### Alternativas: Dapper y micro-ORMs

**Concepto y arquitectura de Dapper**

Dapper se define como un "mapeador de objetos simple" para .NET. Técnicamente, se implementa como un conjunto de **métodos de extensión** sobre la interfaz `IDbConnection` de ADO.NET.

**Características fundamentales:**
1.  **Ligereza y Rendimiento:** Se centra exclusivamente en mapear resultados de consultas SQL a objetos .NET (POCOs) de la forma más rápida posible, minimizando el "overhead" de traducción.
2.  **Uso de SQL Crudo (Raw SQL):** A diferencia de EF Core, donde se usa LINQ, en Dapper el desarrollador escribe manualmente las sentencias SQL. Esto otorga un control total sobre el plan de ejecución de la consulta.
3.  **Ausencia de Estado (Stateless):** Dapper no implementa Change Tracking (seguimiento de cambios) ni mantiene un contexto de persistencia (Unit of Work). Si se modifica un objeto recuperado, Dapper no lo sabe; el desarrollador debe lanzar explícitamente la sentencia `UPDATE`.
4.  **Extensibilidad:** Aunque el núcleo es mínimo, existen extensiones (como `Dapper.Contrib` o `Dapper.SimpleCRUD`) que añaden funcionalidades tipo CRUD básico sin escribir SQL.

**Arquitecturas Híbridas y Patrón CQRS**

Dada la complementariedad de ambas tecnologías, es común encontrar arquitecturas híbridas en aplicaciones empresariales modernas .NET. Este enfoque se alinea con el principio de separación de responsabilidades, a menudo implementando una variación del patrón **CQRS (Command Query Responsibility Segregation)**:

1.  **Pila de Comandos (Escritura):** Se utiliza **EF Core** para aprovechar el Change Tracking, la validación de integridad y la facilidad para persistir grafos de objetos complejos garantizando la consistencia transaccional.
2.  **Pila de Consultas (Lectura):** Se utiliza **Dapper** para ejecutar consultas de lectura optimizadas ("vistas", reportes, listados rápidos) donde la velocidad de respuesta es crítica y no se requiere gestión de estado.

### Jakarta EE: JSP y JavaServer Faces (JSF)

**PrimeFaces y componentes UI**

JSF define un estándar para componentes, pero permite bibliotecas de terceros que enriquecen la interfaz. **PrimeFaces** se ha consolidado como la biblioteca de componentes más extendida en el ecosistema, superando a alternativas históricas como RichFaces o ICEfaces.

**Características de los Componentes UI en Jakarta Faces:**
- **Abstracción**: Los componentes (`UIInput`, `UICommand`, `UIData`) encapsulan comportamiento y estado, separando la lógica de la representación visual (Renderers)
- **PrimeFaces**: Ofrece más de 100 componentes ricos listos para usar, incluyendo tablas de datos dinámicas (`<p:dataTable>`), árboles, gráficos y editores de texto, con soporte nativo para **AJAX** y temas visuales
- **AJAX Nativo (`<f:ajax>`)**: JSF permite renderizado parcial. Un componente puede actualizarse sin recargar toda la página utilizando la etiqueta `<f:ajax execute="@this" render="panelResultado"/>`

### .NET: Razor Pages y ASP.NET Core MVC Views

**El Motor de Vistas Razor**

Razor es un lenguaje de marcado ligero que combina código HTML estándar con código C# (o VB.NET). Su característica distintiva es la **sintaxis fluida** que minimiza la "fricción" al cambiar entre el marcado y el código de programación.
- **Sintaxis base**: Utiliza el carácter **`@`** para transicionar de HTML a C#. No requiere etiquetas de cierre explícitas para los bloques de código en la mayoría de los casos, ya que el parser es capaz de inferirlo inteligentemente
- **Archivos**: Las vistas y páginas Razor se guardan habitualmente con la extensión **`.cshtml`** (C# HTML).
- **Compilación**: A diferencia de tecnologías interpretadas antiguas (como el ASP clásico), las vistas Razor se compilan en clases C# (generalmente en tiempo de compilación o ejecución), lo que proporciona un alto rendimiento y tipado fuerte.

**Razor Pages**

Introducido como una alternativa más simplificada en ASP.NET Core, **Razor Pages** adopta un modelo **basado en páginas** (Page-Centric), similar conceptualmente al antiguo Web Forms o a archivos PHP, pero con una arquitectura moderna y estructurada.
- **Estructura**: En lugar de separar la lógica en un Controlador y la UI en una Vista distante, Razor Pages agrupa la vista (`.cshtml`) y su lógica de manejo (`.cshtml.cs` o bloque `@code`) en una sola unidad cohesiva.
- **PageModel**: La lógica se reside en una clase que hereda de `PageModel` (el "Code-Behind"). Aquí se definen los manejadores para los verbos HTTP (ej. `OnGet`, `OnPost`), eliminando la necesidad de un controlador mediador para lógicas simples.
- **Directiva `@page`**: Es el elemento distintivo. Un archivo `.cshtml` debe comenzar con la directiva `@page` para ser tratado como una Razor Page y ser enrutable automáticamente basándose en su ubicación en el sistema de archivos (convención sobre configuración)
- **Uso recomendado**: Aplicaciones centradas en el contenido, formularios sencillos y escenarios donde la fragmentación del patrón MVC añade complejidad innecesaria.

### Thymeleaf en Jakarta EE

**Concepto de "Plantillas Naturales" (Natural Templates)**

La característica técnica distintiva de Thymeleaf es su capacidad para funcionar como **plantillas naturales**.
- **Sintaxis no intrusiva:** A diferencia de JSP, que inserta etiquetas propietarias o scriptlets que rompen la estructura del documento, Thymeleaf utiliza **atributos HTML estándar** (habitualmente con el prefijo `th:`) para definir la lógica de presentación.
- **Prototipado directo:** Esta sintaxis permite que los archivos de plantilla (`.html`) se puedan abrir y visualizar correctamente en un navegador web sin necesidad de ejecutar el servidor de aplicaciones. El navegador simplemente ignora los atributos `th:*` desconocidos y muestra los datos de ejemplo estáticos definidos en la plantilla.

### JavaFX y Swing (Java)

**JavaFX**

**JavaFX** es la tecnología destinada a reemplazar a Swing como el estándar para el desarrollo de **Rich Client Applications (RIA)** y aplicaciones de escritorio modernas en Java. Su diseño se centra en el rendimiento gráfico (aceleración por hardware) y la productividad del desarrollador.
- **Separación de Diseño y Lógica (FXML):**
    A diferencia de Swing, donde la interfaz suele construirse mediante código Java imperativo, JavaFX introduce **FXML**, un lenguaje declarativo basado en XML. FXML se utiliza para definir la estructura estática de la interfaz de usuario, permitiendo una separación limpia entre la vista (diseño) y la lógica de control (clases Java/Kotlin).
- **Estilización con CSS:**
    JavaFX adopta estándares web para el diseño visual. Permite utilizar **CSS (Cascading Style Sheets)** para definir el estilo de los componentes (colores, fuentes, bordes), lo que facilita enormemente la personalización y permite que diseñadores gráficos trabajen en la interfaz sin tocar el código Java.
- **Capacidades Multimedia:**
    Ofrece soporte nativo y robusto para gráficos 2D y 3D, reproducción de audio/video y animaciones avanzadas, superando las capacidades limitadas de JFC/Swing en estos aspectos.

### WPF, WinForms y .NET MAUI (.NET)

**Windows Presentation Foundation (WPF)**

Introducido en .NET Framework 3.0, **WPF** representó un cambio de paradigma radical respecto a WinForms, separando completamente la definición de la interfaz de la lógica de negocio,
- **XAML (eXtensible Application Markup Language):**
    Es el núcleo de WPF. Se trata de un lenguaje declarativo basado en XML que permite definir la interfaz de usuario, los enlaces de datos (bindings) y los recursos visuales sin escribir código compilado. Esto permite que diseñadores y programadores trabajen en paralelo,
- **Arquitectura:**
- **Independencia de Resolución:** Utiliza gráficos vectoriales renderizados mediante **DirectX**, aprovechando la aceleración por hardware de la GPU para gráficos 2D, 3D, animaciones y efectos, superando las limitaciones de GDI+,
- **Enlace de Datos (Data Binding):** Posee un motor de binding muy potente que facilita la implementación del patrón **MVVM (Model-View-ViewModel)**, favoreciendo la testabilidad y el desacoplamiento,
- **Sistema de Estilos:** Similar a CSS para la web, permite definir plantillas (Templates) y estilos globales para los controles, permitiendo una personalización visual completa ("Lookless controls")

### Dependency Injection en .NET Core: ciclo de vida de servicios

**Fundamentos del Contenedor**

El sistema se basa en dos abstracciones principales ubicadas en el espacio de nombres `Microsoft.Extensions.DependencyInjection`:

1.  **`IServiceCollection`**: Actúa como el registro de definiciones. Es la lista donde el desarrollador define qué servicios estarán disponibles y con qué ciclo de vida. Se configura típicamente en el arranque de la aplicación (anteriormente `Startup.cs`, ahora `Program.cs` en el modelo Minimal Hosting)
2.  **`IServiceProvider`**: Es el contenedor construido que se encarga de resolver las dependencias. Una vez construida la `IServiceCollection`, el `IServiceProvider` crea e inyecta las instancias solicitadas basándose en las definiciones registradas.

### .NET: appsettings.json, variables de entorno y opciones

**Ficheros de Configuración: appsettings.json**

El archivo `appsettings.json` es el mecanismo predeterminado y más común para definir la configuración estructural de la aplicación. Utiliza el formato **JSON**, lo que permite representar datos jerárquicos y complejos de forma más natural que el antiguo XML.
- **Estructura:** Se organiza en secciones y claves. Es común encontrar secciones para el registro de eventos (`Logging`), cadenas de conexión (`ConnectionStrings`) o configuraciones específicas de módulos (e.g., `Auth0`).
- **Transformación por Entorno:** .NET carga los archivos en un orden específico, permitiendo la sobreescritura de valores según el entorno de ejecución (`ASPNETCORE_ENVIRONMENT`).
    1.  `appsettings.json` (Configuración base global).
    2.  `appsettings.{Environment}.json` (e.g., `appsettings.Development.json`). Los valores aquí definidos **sobrescriben** a los del archivo base.

**Ejemplo de estructura típica:**
```json
{
  "Logging": {
    "LogLevel": {
      "Default": "Information",
      "Microsoft.AspNetCore": "Warning"
    }
  },
  "AllowedHosts": "*",
  "Auth0": {
    "Domain": "mi-dominio.auth0.com",
    "ClientId": "mi-client-id"
  }
}
```

**El Patrón de Opciones (Options Pattern)**

El acceso a los valores de configuración mediante cadenas de texto (ej. `configuration["Auth0:Domain"]`) es propenso a errores tipográficos y difícil de mantener. Para solucionar esto, .NET implementa el **Patrón de Opciones** mediante la interfaz `IOptions<T>`.

Este patrón permite mapear una sección de la configuración a una **clase C# fuertemente tipada** (POCO - Plain Old CLR Object).

**Ventajas principales:**
1.  **Seguridad de Tipos:** Se trabaja con propiedades de clase (`options.Domain`) en lugar de cadenas mágicas.
2.  **Validación:** Permite validar los datos de configuración al inicio de la aplicación (ej. asegurar que una URL no esté vacía).
3.  **Separación de Responsabilidades:** Las clases solo dependen de la configuración que necesitan, cumpliendo el Principio de Segregación de Interfaces (ISP).

**Implementación:**

1.  **Definición de la clase:**
    ```csharp
    public class Auth0Options
    {
        public string Domain { get; set; }
        public string ClientId { get; set; }
    }
    ```
2.  **Registro y Vinculación (Binding) en `Program.cs`:**
    ```csharp
    // Vincula la sección "Auth0" del JSON a la clase Auth0Options
    builder.Services.Configure<Auth0Options>(builder.Configuration.GetSection("Auth0"));
    
    // O mediante enlace manual en tiempo de ejecución
    builder.Services.AddAuthentication().AddJwtBearer(options => {
        // Lectura directa (menos recomendada que IOptions)
        options.Authority = builder.Configuration["Auth0:Domain"]; 
    });
    ```

**Fuentes:** [Jakarta EE: especificaciones](https://jakarta.ee/specifications/); [tutorial Jakarta EE](https://jakarta.ee/learn/); [Microsoft Learn: .NET](https://learn.microsoft.com/dotnet/); [ASP.NET Core](https://learn.microsoft.com/aspnet/core/); [EF Core](https://learn.microsoft.com/ef/core/); [ECMA-335](https://ecma-international.org/publications-and-standards/standards/ecma-335/). Ejemplos y explicación originales.
