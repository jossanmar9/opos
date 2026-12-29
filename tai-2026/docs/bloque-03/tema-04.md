# Tema 4. Programación orientada a objetos, patrones y UML

**Programa:** diseño orientado a objetos, objetos, clases, herencia, métodos, sobrecarga, ventajas y limitaciones, patrones de diseño y modelado UML.

## 1. Objetos, clases e identidad

El paradigma orientado a objetos estructura el software alrededor de unidades con identidad, estado y comportamiento. Un objeto es una instancia individual; una clase describe características comunes y operaciones disponibles para sus instancias. Un objeto Cuenta con saldo 120 y otro con saldo 120 pueden ser cuentas distintas: igualdad de estado no equivale a identidad. Esta separación permite referirse a un objeto aunque cambien sus atributos. No todos los lenguajes orientados a objetos requieren clases: JavaScript utiliza prototipos, aunque ofrece sintaxis de clase.

El atributo o campo representa estado. Una propiedad puede proporcionar acceso controlado mediante métodos get y set sin exponer almacenamiento. Un método implementa comportamiento asociado a la clase/objeto. En Java un método de instancia recibe implícitamente this; un método static pertenece a clase y no dispone de referencia this propia. En Python self se declara explícitamente. Un constructor establece estado inicial válido; la destrucción de recursos depende de lenguaje y entorno. Java y .NET usan recolector de objetos inaccesibles, pero ello no garantiza que conexiones, archivos o bloqueos se liberen de inmediato.

La abstracción selecciona propiedades relevantes y omite detalles. La encapsulación protege la representación interna y vincula operaciones a invariantes. Si un expediente conserva estado ABIERTO, EN_TRAMITE o CERRADO, no conviene exponer un setter que permita cualquier transición. Un método cerrar valida el estado, registra fecha y cambia ambos campos de manera coherente. La interfaz pública es un contrato; un cambio interno de una lista a un mapa no debería afectar a clientes que solo llaman a operaciones documentadas.

```java
final class Ticket {
    private final long id;
    private boolean cerrado;

    Ticket(long id) {
        if (id <= 0) throw new
            IllegalArgumentException("id");
        this.id = id;
    }
    public long getId() { return id; }
    public boolean estaCerrado() { return cerrado; }
    public void cerrar() {
        if (cerrado) throw new
            IllegalStateException("cerrado");
        cerrado = true;
    }
}
```

El constructor valida, la identidad no cambia y el estado privado se modifica mediante una operación que preserva la regla. Final en la clase impide extenderla; final en campo impide reasignarlo tras inicialización, no convierte un objeto referenciado en inmutable. Un objeto inmutable no permite cambiar estado públicamente después de construirse; ayuda a razonar sobre concurrencia y compartir valores, pero actualizarlo implica crear nueva versión. Un objeto mutable puede ser imprescindible para ciertas operaciones y debe controlar accesos.

## 2. Visibilidad, interfaces y relaciones

En Java public permite acceso general, private limita a la clase conforme a reglas de acceso, protected admite acceso del paquete y ciertos accesos desde subclases; sin modificador se aplica acceso de paquete. C# dispone además de internal, protected internal y private protected con semánticas propias. El símbolo # de UML significa protected, + public, - private, ~ paquete. El objetivo no es memorizar una equivalencia falsa para todos los lenguajes: proteger invariantes y minimizar superficie de cambio.

Una interfaz define un contrato y puede tener implementaciones por defecto según lenguaje. Una clase abstracta no se instancia directamente; puede incluir estado, métodos concretos y abstractos. En Java una clase extiende una sola clase, pero implementa varias interfaces. C++ admite herencia múltiple de clases y exige gestionar ambigüedades; C# permite una sola clase base y múltiples interfaces. Una interfaz para Notificador permite que el servicio de incidencias dependa de la operación enviar en lugar de decidir si hay correo o cola.

Una asociación vincula objetos; multiplicidad expresa cuántos. Agregación compartida representa relación todo-parte sin expresar necesariamente propiedad exclusiva; composición expresa propiedad fuerte de una parte por un todo. En UML la composición usa rombo negro en el extremo todo; la agregación rombo vacío. Una dependencia representa que un elemento utiliza otro (por ejemplo un método recibe un parámetro), no necesariamente una asociación persistente. Ejemplo: Expediente compone sus líneas si cada línea pertenece a un expediente y su ciclo de vida está ligado; Departamento se asocia a empleados, que pueden trasladarse sin destruirse.

## 3. Herencia, polimorfismo, sobrecarga y sobreescritura

Herencia permite definir un subtipo reutilizando y especializando comportamiento. La generalización expresa relación «es un». Una subclase debe poder sustituir a la base respetando sus contratos: un cuadrado modelado como rectángulo mutable con setters independientes puede romper la expectativa de cambiar anchura sin alterar altura. La herencia de implementación puede introducir acoplamiento al estado interno; la composición delega comportamiento a colaboradores y permite reemplazarlos sin proliferación de subclases.

Sobrecarga (overloading) es declarar operaciones de mismo nombre con firmas distintas dentro de las reglas del lenguaje. Suele resolverse en compilación según tipos estáticos y argumentos. Sobreescritura (overriding) redefine un método heredado con firma compatible, y el despacho dinámico selecciona la implementación según tipo real. Java no permite diferenciar una sobrecarga solo por retorno. Los métodos estáticos se ocultan, no se sobreescriben polimórficamente como los de instancia.

```java
interface Exportador {
    String exportar(String texto);
}
class Csv implements Exportador {
    public String exportar(String texto) {
        return "CSV:" + texto;
    }
}
class Json implements Exportador {
    public String exportar(String texto) {
        return "JSON:" + texto;
    }
}
class Servicio {
    private final Exportador salida;
    Servicio(Exportador salida) {
        this.salida = salida;
    }
    String ejecutar(String texto) {
        return salida.exportar(texto);
    }
}
```

El ejemplo solo ilustra despacho, no genera CSV/JSON válidos. Servicio puede recibir Csv o Json sin cambiar su lógica. El tipo estático del campo es Exportador y el objeto efectivo decide el método. Si se añade Pdf, no es necesario modificar Servicio mientras respete contrato. Un test puede suministrar exportador falso que devuelve texto controlado. Inyección por constructor asegura dependencia explícita y facilita prueba.

Polimorfismo paramétrico permite operar sobre tipos genéricos, como List<T> en Java y .NET; subtipo permite usar instancias distintas mediante interfaz base; ad hoc se manifiesta en sobrecarga. Genéricos dan comprobación de tipos y reutilización. En Java gran parte de tipos genéricos se implementa mediante borrado de tipos; en .NET conservan información de tipos en ejecución. No confundir genérico con tipo dinámico. Las reglas de varianza dependen del lenguaje: una lista mutable de Perro no puede tratarse sin limitaciones como lista mutable de Animal, pues permitiría insertar Gato.

## 4. Principios de diseño y calidad

La cohesión mide cuánto se relacionan responsabilidades internas de un módulo; el acoplamiento mide dependencia entre componentes. Alta cohesión y bajo acoplamiento suelen facilitar cambios, pero el objetivo no es minimizar dependencias a costa de duplicar código. Responsabilidad única se refiere a razones de cambio, no a límite de líneas. Abierto/cerrado propone extensión sin modificar continuamente código estable. Sustitución de Liskov exige preservar comportamiento contractual. Segregación de interfaces evita obligar clientes a depender de operaciones que no usan. Inversión de dependencias hace que políticas dependan de abstracciones y no detalles. Son principios SOLID, no reglas automáticas sin contexto.

Ejemplo: una clase IncidenciaDAO que consulta base de datos, genera PDF y envía correo mezcla tres razones de cambio. Se separan RepositorioIncidencias, GeneradorInforme y Notificador. El ServicioInforme coordina operaciones y las dependencias se inyectan. Si cambiar el formato de informe exige modificar SQL, hay acoplamiento innecesario. Un diseño exageradamente abstracto también dificulta comprensión: introducir diez interfaces para una operación trivial puede costar más que una refactorización posterior. Se evalúa evolución esperada y complejidad.

La orientación a objetos ayuda a encapsular reglas, modelar dominio, componer componentes, reutilizar contratos y probar por partes. Sus limitaciones incluyen jerarquías frágiles, costes de indirección, objetos excesivos, alias mutables, dificultad de paralelismo y desajuste objeto-relacional. El modelado de datos no siempre encaja bien en jerarquías. La programación funcional puede ser idónea para transformación de listas o cálculo; un sistema puede combinar ambos paradigmas.

## 5. Patrones de creación

Un patrón es una solución reutilizable a un problema recurrente en un contexto, descrita por intención, estructura y compromisos. No es biblioteca lista para copiar ni algoritmo con implementación única. Los patrones clásicos GoF se agrupan en creacionales, estructurales y de comportamiento.

Factory Method permite que una abstracción de creación decida la implementación concreta, frecuentemente mediante extensión de una clase; una fábrica simple es una función o clase que centraliza creación por argumento, no exactamente el patrón GoF. Abstract Factory crea familias de objetos relacionados, por ejemplo componentes UI coherentes para entorno gráfico concreto. Builder construye objetos complejos por pasos y puede validar resultado al final. Prototype duplica una instancia configurada; requiere decidir copia superficial o profunda. Singleton restringe una clase a una instancia accesible; introduce dependencia global y puede complicar pruebas y concurrencia. No garantiza una unidad única entre procesos, contenedores o nodos.

Caso: dos proveedores de firma con notificación y validación específicas. Abstract Factory puede construir pares compatibles de Firmador y Verificador, sin que la capa de negocio sepa cuál se seleccionó. Si solo se elige un exportador por formato, una fábrica simple basta. Si se añade singleton para un cliente de base de datos, hay que saber si representa un pool seguro de conexiones o una conexión que no debe compartirse arbitrariamente.

## 6. Patrones estructurales y de comportamiento

Adapter adapta interfaz incompatible sin modificar el componente original; Facade presenta interfaz simplificada a un subsistema múltiple; Decorator envuelve un objeto con misma interfaz para añadir comportamiento; Proxy controla acceso, carga diferida o comunicación remota; Composite representa árboles y permite tratar elementos y grupos de manera similar; Bridge separa abstracción e implementación para que varíen independientemente; Flyweight comparte estado intrínseco repetido para ahorrar memoria.

Strategy encapsula algoritmos intercambiables, como ordenación por fecha, prioridad o SLA. State representa comportamiento dependiente de estado y transiciones, evitando condicionales crecientes. Observer difunde notificaciones a suscriptores; Command convierte petición en objeto para cola, historial o deshacer; Template Method define esqueleto de algoritmo en clase base y permite especializar pasos; Iterator recorre elementos sin exponer implementación; Chain of Responsibility pasa peticiones por manejadores; Mediator centraliza coordinación; Memento conserva estado para restaurar; Visitor añade operaciones sobre una estructura estable; Interpreter representa reglas de gramática específica.

| Problema | Patrón | Matiz |
|---|---|---|
| Interfaz antigua no compatible | Adapter | Adapta contrato |
| Añadir medición sin cambiar servicio | Decorator | Mantiene interfaz |
| Proteger acceso a servicio remoto | Proxy | Controla el acceso |
| Cambiar política de prioridad | Strategy | Algoritmo seleccionable |
| Cambiar reacción al estado | State | Estado y transición |
| Notificar a varias vistas | Observer | Suscripción/desuscripción |
| Encapsular operación para cola | Command | Petición como objeto |

MVC (Model-View-Controller) es patrón arquitectónico: modelo contiene estado y reglas, vista lo presenta y controlador gestiona entradas y coordinación. MVC no equivale a tres capas físicas. Repository abstrae acceso a agregados de dominio; DAO encapsula operaciones de acceso a datos; DTO transporta datos sin exponer entidades completas. IoC invierte control tradicional mediante framework; DI es una técnica para suministrar dependencias. Los patrones pueden combinarse: una fachada usa repositorios y adaptadores internos; un proxy se genera por framework para transacciones.

## 7. UML: visión general y diagramas estructurales

UML (Unified Modeling Language) es lenguaje de modelado estandarizado por OMG, no metodología de desarrollo ni lenguaje de programación. Los diagramas son vistas parciales del sistema; no todos son necesarios. UML 2.x clasifica diagramas estructurales (clases, objetos, componentes, estructura compuesta, despliegue, paquetes y perfiles) y de comportamiento (casos de uso, actividad, máquina de estados e interacción; esta última agrupa secuencia, comunicación, tiempos y visión general de interacción).

Diagrama de clase: rectángulo con nombre, atributos y operaciones. Un atributo puede escribirse - estado: Estado; método + cerrar(): void. Generalización se dibuja como línea continua con triángulo hueco hacia superclase. Realización de interfaz usa línea discontinua con triángulo hueco hacia interfaz. Dependencia usa línea discontinua con flecha hacia proveedor. Una asociación tiene multiplicidades al extremo: 1, 0..1, *, 1..*, rangos. Composición y agregación se distinguen por rombo en todo, no por flecha de generalización. La navegabilidad depende de flechas y convenciones usadas.

```text
+-------------------+       +------------------+
| Expediente        |1    * | Documento        |
| - id: Long        |<----->| - nombre: String |
| + cerrar(): void  |       |                  |
+-------------------+       +------------------+
```

El esquema de texto indica asociación y multiplicidades de forma simplificada, no símbolos UML exactos. Si cada documento tiene identidad y retención propias aunque se transfiera, no imponer composición sin requisito. Un diagrama de objetos muestra instancias y valores concretos, como expediente17:Expediente. Sirve para comprobar que un modelo de clases admite ejemplos reales. Un diagrama de componentes modela dependencias entre módulos y contratos ofrecidos/requeridos. Despliegue muestra nodos físicos/virtuales y artefactos desplegados: servidor web, contenedor de aplicación, motor de datos. Paquetes agrupan elementos y muestran dependencias.

## 8. UML: comportamiento, secuencia y estados

Un caso de uso expresa un objetivo de actor externo al sistema, no una pantalla o método específico. Los actores pueden ser personas u otros sistemas. La relación include incorpora comportamiento reutilizado requerido; extend añade comportamiento condicionado en puntos de extensión; generalización especializa actores o casos. La dirección de include va del caso que incluye al incluido; extend del que extiende al extendido. El diagrama se complementa con escenario principal, alternativas, precondiciones y postcondiciones.

Caso «Cerrar incidencia»: actor técnico, precondición autenticado y autorizado; flujo consulta, presenta estado, confirma cierre, valida transición, persiste y confirma. Alternativas: incidencia inexistente, sin permiso, cambio concurrente, error de persistencia. Postcondición de éxito: estado cerrado y auditoría asociada. No debe mostrar éxito antes de confirmar transacción. En un diagrama de actividad se representan acciones, inicio, final, decisiones con guardas, merge, fork/join para concurrencia y carriles para responsabilidades. Decision selecciona flujo; fork activa varios flujos y join sincroniza, no son equivalentes.

En el diagrama de secuencia, participantes tienen líneas de vida; mensajes avanzan temporalmente hacia abajo. Mensajes síncronos esperan respuesta, asíncronos no necesariamente. Fragmentos alt modelan alternativas, opt opcional y loop repetición. Activaciones representan periodos de ejecución. El flujo de cierre puede representarse:

```text
Tecnico -> Vista: cerrar(id)
Vista -> Controlador: solicitud
Controlador -> Servicio: cerrar(id, usuario)
Servicio -> Repositorio: buscar y bloquear
Servicio -> Ticket: cerrar()
Servicio -> Repositorio: guardar
Servicio --> Controlador: resultado tras commit
Controlador --> Vista: confirmar
```

Una máquina de estados representa estados, eventos, guardas y acciones. En UML una transición puede escribirse evento [guarda] / efecto. Un evento cambiarResponsable no implica necesariamente cambio de estado; puede ser transición interna. Una incidencia podría pasar NUEVA → ASIGNADA → RESUELTA → CERRADA, con reapertura permitida desde RESUELTA y reglas de autorización. Un estado compuesto contiene subestados y regiones ortogonales pueden representar comportamiento concurrente. La actividad modela flujo de trabajo; la máquina de estados, ciclo de vida de un elemento.

## 9. Caso de refactorización y prueba

Una aplicación de expedientes tiene un método generar que recibe un código de formato, realiza consulta, convierte datos, guarda fichero y notifica. Cada nueva salida modifica una cadena de if y amenaza formatos existentes. Separar Repositorio (datos), Exportador (estrategia), Almacen (persistencia del artefacto) y Notificador. El servicio recibe estas abstracciones. Un resultado no debe exponer entidades que contengan DNI u otros datos innecesarios: crear DTO según finalidad. Si el almacenamiento falla, no notificar éxito; si la notificación falla después de persistir, decidir reintento con idempotencia.

Pruebas: suministrar un repositorio falso con tres expedientes; exportador falso que registra DTO; almacenamiento que informa fallo; verificar que no se llama al notificador en ese camino. Otra prueba usa notificador que falla temporalmente y comprueba creación de tarea de reintento. Esto muestra que DI no es solo una técnica estética: permite aislar comportamiento observable. Los diagramas deben actualizarse con el código o regenerarse cuando sea útil, pero revisión humana conserva significado que una ingeniería inversa automática no conoce.

## 10. Autoevaluación razonada

- ¿Clase y objeto? La clase define características; objeto es instancia.
- ¿Sobrecarga y sobreescritura? Firma distinta frente a redefinir comportamiento heredado compatible.
- ¿Polimorfismo de subtipo? Usar objetos diferentes bajo un contrato y seleccionar comportamiento dinámico.
- ¿Rombo negro UML? Composición en extremo todo.
- ¿Strategy frente a State? Intercambio de algoritmo frente a comportamiento según estado.
- ¿Facade frente a Adapter? Simplificación de subsistema frente a compatibilidad de interfaz.
- ¿UML obliga a utilizar cascada? No, es lenguaje de modelado independiente de metodología.
- ¿Cuándo un método static usa this? No dispone de referencia de instancia implícita.
- ¿Por qué preferir composición si no hay relación de sustitución? Reduce dependencia de jerarquías y preserva contratos.

## Laboratorio. Diseño orientado a objetos desde requisitos

Una aplicación tramita documentos de entrada. Todo documento posee identificador, nombre, tamaño, formato y estado de validación. Puede estar asociado a uno o más expedientes y cada asociación tiene fecha de incorporación. El sistema admite estrategias de verificación para PDF y XML; debe registrar resultado sin confundir validación técnica (formato) con autorización de aportación. En vez de hacer PdfDocumento heredar de Archivo y XMLDocumento heredar de otro con dos métodos diferentes, se identifica contrato Verificador y se delega a implementación. El formato puede cambiar si se convierte el documento, por lo que fijarlo como tipo de clase podría limitar diseño.

### Modelo estático y dinámico

Clase Documento encapsula identidad y metadatos. Clase Expediente gestiona su propio estado. Incorporación vincula ambos con fecha y responsable; si un documento puede compartirse, el expediente no lo compone exclusivamente. Verificador expone verificar(documento): ResultadoVerificacion. RepositorioDocumentos recupera y guarda representación; ServicioIncorporacion organiza autorización, verificación y persistencia. ResultadoVerificacion es objeto de valor que contiene válido, código y avisos, no entidad con identidad propia. Distinguir entidad, DTO y objeto de valor evita guardar artificialmente todos los objetos del modelo en tablas independientes.

El diagrama de secuencia toma una solicitud y comienza con controlador. Este construye comando con identificador de documento y expediente y usuario autenticado; servicio consulta expediente, comprueba permiso, recupera documento, invoca verificador, incorpora si procede y persiste dentro de estrategia transaccional. En diagrama alt, rama «no autorizado» termina antes de recuperar contenido sensible; rama «formato no válido» no modifica expediente; rama correcta registra resultado. Un error de red hacia verificador remoto no se trata como documento necesariamente inválido: representa verificación no finalizada. El modelo debe distinguir estos estados.

### Estrategia, decorador y pruebas

```java
interface Verificador {
    boolean valido(byte[] datos);
}
class ServicioDocumento {
    private final Verificador verificador;
    ServicioDocumento(Verificador verificador) {
        this.verificador = verificador;
    }
    boolean aceptar(byte[] datos) {
        return datos != null && datos.length > 0
            && verificador.valido(datos);
    }
}
```

La función solo muestra el contrato técnico; no verifica formato real ni sustituye políticas de seguridad. Una prueba unitaria de aceptar con verificador que siempre retorna true debe verificar que datos vacíos se rechazan antes de invocar dependencia. Otra usa un verificador falso que devuelve false y espera rechazo. Una prueba de integración requiere archivos inocuos representativos y biblioteca real. Un decorador puede medir duración sin alterar contrato:

```java
class Medido implements Verificador {
    private final Verificador interno;
    Medido(Verificador interno) {
        this.interno = interno;
    }
    public boolean valido(byte[] datos) {
        long inicio = System.nanoTime();
        try {
            return interno.valido(datos);
        } finally {
            long duracion = System.nanoTime()-inicio;
            // registrar metrica, no contenido recibido
        }
    }
}
```

Decorator es apropiado si preserva interfaz y añade una responsabilidad. Proxy podría servir si verifica acceso antes de delegar; adapter si una biblioteca valida mediante método con firma incompatible. El mismo envoltorio sintáctico puede implementar patrones distintos según intención. Una fábrica elige implementación según formato declarado y comprobado; Strategy permite cambiar algoritmo por parámetro en servicio. No usar patrón por nombre sin describir problema que resuelve.

### Igualdad, mutabilidad y colecciones

Un objeto de valor como CodigoPostal puede considerar igualdad por código normalizado. Una entidad como Expediente puede tener igualdad por identidad estable según diseño. Si se sobrescribe equals en Java, hashCode debe ser coherente: objetos iguales deben tener mismo hash. Si dos expedientes tienen id idéntico deben cumplir contrato establecido; si id se asigna al persistir, decidir con cuidado igualdad durante estado transitorio. Usar campos mutables en hashCode de una clave introducida en HashMap puede impedir localizarla al modificarse. Un record de Java genera operaciones de comparación de componentes, pero una lista contenida puede seguir siendo mutable. En C#, record ofrece igualdad por valores según sus componentes, no convierte en inmutable profundo un array.

La copia superficial duplica contenedor con referencias a objetos, la profunda copia también partes según política. No siempre debe copiarse toda la red: una referencia a servicio singleton o una entidad compartida no es parte de estado duplicable. Prototype requiere decidir qué se comparte. El recolector no libera recursos determinísticamente; un repositorio con conexión debe usar gestión explícita, no esperar finalización de objeto.

### UML y casos de examen

Si una asociación Unidad 1 —— 0..* Técnico tiene 1 junto a Unidad y 0..* junto a Técnico, cada técnico pertenece a exactamente una unidad y cada unidad admite cero o más técnicos. Cambiar 1 a 0..1 permitiría técnico no asignado. Los números se leen en extremo contrario respecto al objeto de partida. En diagrama de casos de uso, «presentar documento» incluye «verificar firma» si siempre ocurre. «Solicitar subsanación» puede extender caso si surge bajo condición, aunque también puede ser flujo alternativo según objetivo. Un actor no es necesariamente una clase interna; «servicio de identidad» puede ser actor externo frente a sistema.

En máquina de estados, transición [sin_permiso] no debe llevar de BORRADOR a PRESENTADO. En secuencia se representa alt con respuesta prohibida; en casos de uso flujo alternativo; en clase un contrato de ServicioPresentacion; en pruebas se especifica estado sin cambios. Las vistas son complementarias, no duplican exactamente información. Un diagrama que contradice al código exige corregir diseño o implementación; la documentación generada refleja relaciones sintácticas pero no decisiones de negocio.


## Profundización. Contratos y notación en problemas de diseño

Una interfaz de repositorio que promete encontrar documento por id debe especificar qué ocurre si no existe (Optional, valor nullable o excepción de dominio) y qué información devuelve. Una implementación de memoria que retorna null cuando contrato promete Optional.empty rompe sustitución, aun cuando compila en ciertos lenguajes. Si contrato permite guardar documento con id positivo, un repositorio especializado no debería restringir arbitrariamente a id mayor que 1000 sin declarar una precondición diferente. Las subclases no deben reforzar precondiciones ni debilitar poscondiciones de modo que clientes de base fallen. Esta es una forma práctica de Liskov.

En un sistema con notificador Email y SMS, si ambos exponen enviar(destino,mensaje) pero SMS tiene límite de longitud distinto, el contrato debe incorporar capacidades o resultados de rechazo predecibles, no asumir que cualquier texto se envía por todos. La segregación de interfaces puede separar EnviaTexto y EnviaAdjuntos: un SMS no necesita método adjuntar que siempre lance UnsupportedOperationException. Si se usa un objeto Notificacion con canal, destino, payload y idempotencyKey, la política de envío puede seleccionar canal. No modelar herencia solo para compartir dos líneas de código si composición de formateador resuelve.

### Diagrama de clases y despliegue: lectura por niveles

| Elemento | En clase/estructura | En ejecución |
|---|---|---|
| Interfaz | Operaciones y tipos del contrato | Objeto concreto realiza contrato |
| Asociación | Relación entre classifiers | Enlace entre instancias |
| Multiplicidad | Cantidades válidas | Número de enlaces reales |
| Componente | Unidad modular con interfaces | Artefacto puede desplegarlo |
| Nodo | Recurso de cómputo o entorno | Aloja artefactos/procesos |

Una interfaz ofrecida puede representarse como círculo (lollipop), requerida como semicírculo (socket) y conector de ensamblaje une. Un artefacto es manifestación física de información (JAR, DLL, archivo); un componente es unidad modular conceptual. No confundir un archivo JAR con un nodo; nodo puede ser VM o execution environment. Un diagrama de despliegue documenta que web.jar corre en instancia JVM de aplicación y se comunica por TLS con servidor de datos; no contiene algoritmo de cierre de expediente.

Diagrama de comunicación representa interacción destacando enlaces y números de mensajes; secuencia destaca orden temporal mediante líneas de vida; visión general de interacción integra interacciones en flujo parecido a actividad; tiempos representa cambios de estado/valor respecto a tiempo y restricciones. Una actividad puede tener object nodes para transportar datos, no solo control; una decisión tiene guardas alternativas y merge reúne alternativas sin esperar todas. Un join sincroniza flujos concurrentes, por lo que usarlo para unir dos ramas mutuamente excluyentes puede bloquear diseño conceptual. Una máquina de estados permite actividad de entrada/do/salida; guarda evalúa condición y efecto se ejecuta en transición. Un estado no es una operación instantánea por sí mismo.

### Selección de patrón bajo restricciones

Caso 1: informar a tres componentes cada vez que cambia estado. Observer es adecuado para suscriptores en mismo proceso; si consumidores son procesos independientes, un broker pub/sub añade gestión de entrega y duplicados. No confundir Observer con garantía de durabilidad. Caso 2: sistema de provisión combina acciones crear cuenta, asignar grupo, enviar aviso. Command permite encapsular solicitudes y registrar estado; para deshacer tras fallo remoto quizá se necesita acción compensatoria, no deshacer memoria local. Caso 3: varios validadores sucesivos deciden si se acepta documento. Chain of Responsibility permite pasar al siguiente, pero una validación de seguridad obligatoria no debe omitirse por ruta alternativa no controlada. Definir orden y comportamiento de rechazo.

Caso 4: árbol de organizaciones, cada unidad calcula cantidad de personal sumando hijos y propios. Composite permite una interfaz NodoOrganizacion con total; la hoja devuelve propios y compuesto suma descendientes. Si la jerarquía admite relaciones múltiples o ciclos, ya no es árbol puro; se requiere tratamiento de grafo y evitar doble conteo. Caso 5: representar millones de iconos con misma geometría y diferentes posiciones. Flyweight comparte geometría intrínseca; posición/color específicos pueden ser extrínsecos dependiendo del diseño. No compartir objeto mutable sin control. Caso 6: pantalla que configura consulta con criterio, rango y formato; Builder valida coherencia al crear objeto inmutable. Si constructor de tres parámetros es suficiente, Builder puede ser sobreingeniería.

### Comportamiento concurrente y responsabilidad

Un objeto RepositorioCache tiene mapa mutable compartido por varios hilos. Encapsularlo no garantiza thread safety. Si check-then-act lee ausencia y luego crea objeto, otra llamada puede hacer lo mismo; usar sincronización o estructura concurrente con operación atómica apropiada. La inmutabilidad ayuda cuando el estado completo puede reemplazarse atómicamente, pero las operaciones sobre varios objetos requieren coordinación. Builder mutable normalmente no se comparte entre hilos; el resultado inmutable se puede compartir si se publica correctamente. Singleton en JVM puede implementarse con inicialización segura de clase, pero una aplicación desplegada en varios procesos tiene varias instancias. Para unicidad global se necesita restricción en sistema compartido, por ejemplo una clave única en base. No inferir garantía distribuida de patrón de proceso.

## Ampliación técnica y conceptual

Los siguientes apartados son una selección adaptada de material con autorización expresa de distribución (licencia MIT). Complementan el desarrollo anterior; no sustituyen las fuentes oficiales del tema.

**Fuente de los apartados siguientes:** [Gabrilov / tai, b3_4](https://github.com/gabrilov/tai/blob/main/md/b3_4.md), Copyright (c) 2026 Gabrilov, licencia MIT. Adaptación y selección para esta edición.

### Singleton

**Consecuencias: Ventajas e Inconvenientes**

El uso del Singleton conlleva compromisos de diseño que deben evaluarse cuidadosamente.

**Tabla de Ventajas y Desventajas del Singleton**

| Aspecto | Descripción |
| --- | --- |
| **Acceso controlado** | Al encapsular la instancia única, la clase tiene control total sobre cómo y cuándo se accede a ella. |
| **Espacio de nombres** | Evita la contaminación del espacio de nombres global, siendo una mejora frente a las variables globales tradicionales. |
| **Inicialización perezosa** | El objeto se inicializa solo cuando se solicita por primera vez, ahorrando recursos si nunca llega a utilizarse. |
| **Acoplamiento** | **Inconveniente:** Introduce un estado global en la aplicación, lo que puede ocultar dependencias y aumentar el acoplamiento entre clases. |
| **Principios SOLID** | **Violación:** Puede violar el Principio de Responsabilidad Única (SRP), ya que la clase controla su propia creación además de su lógica de negocio. |
| **Pruebas (Testing)** | **Dificultad:** Es difícil de probar unitariamente (Mocking) porque muchos frameworks de pruebas dependen de la herencia y la sobreescritura, lo cual es complicado con constructores privados y métodos estáticos. |
| **Concurrencia** | En entornos multihilo, requiere un manejo especial (bloqueos o locks) para evitar que múltiples hilos creen varias instancias simultáneamente. |

### Factory Method

**Propósito y Motivación**

El problema fundamental que resuelve este patrón es la rigidez provocada por el uso directo del operador `new` en el código cliente. Si una aplicación instancia directamente clases concretas (ej. `new Camion()`), el código queda acoplado a esa clase específica. Si en el futuro se requiere añadir un nuevo tipo de transporte (ej. `Barco`), sería necesario modificar todo el código base, violando el Principio de Abierto/Cerrado (OCP).

**Solución propuesta:**
El patrón sugiere sustituir las llamadas directas al constructor (`new`) por llamadas a un método fábrica especial. Aunque internamente se sigue usando `new`, este se encapsula dentro del método. Esto permite que las subclases sobrescriban dicho método para devolver diferentes tipos de objetos (Productos), siempre que compartan una interfaz común.

### Abstract Factory

**Propósito y Escenario de Uso**

La motivación principal de este patrón es la gestión de **familias de productos**. Un ejemplo clásico en la literatura es un sistema de interfaz de usuario (UI) que debe soportar múltiples "look-and-feel" (por ejemplo, Windows, Mac, Linux) o una tienda de muebles con variantes de estilo (Victoriano, Moderno, ArtDecó).
- **Problema:** Si una aplicación necesita utilizar un conjunto de productos (ej. `Silla` + `Sofá` + `Mesilla`) que deben combinar entre sí, instanciar directamente las clases concretas (`new SillaVictoriana()`) acopla el código a una implementación específica y corre el riesgo de mezclar estilos incompatibles (ej. una silla victoriana con una mesa moderna).
- **Solución:** Se define una interfaz de fábrica abstracta (`FabricaMuebles`) con métodos de creación para cada tipo de producto (`crearSilla`, `crearSofa`). Las fábricas concretas (`FabricaVictoriana`) implementan estos métodos para crear los productos de una familia específica. El cliente trabaja solo con las interfaces, garantizando que los productos creados sean compatibles entre sí.

**Ventajas y Desventajas**

| Aspecto | Descripción |
| --- | --- |
| **Consistencia** | **Ventaja:** Garantiza la coherencia entre productos. Asegura que una aplicación use objetos de una sola familia a la vez (no mezcla botones Mac con ventanas Windows). |
| **Desacoplamiento** | **Ventaja:** Aísla las clases concretas. El cliente solo manipula interfaces, facilitando el cambio de familias de productos en tiempo de ejecución. |
| **Extensibilidad (Familias)** | **Ventaja:** Cumple el principio OCP. Es fácil añadir **nuevas familias** de productos (ej. añadir estilo "Futurista") creando una nueva fábrica concreta. |
| **Extensibilidad (Productos)** | **Desventaja:** Es difícil añadir **nuevos tipos** de productos. Si se quiere añadir un nuevo producto (ej. "Lámpara") a la familia, se debe modificar la interfaz `AbstractFactory` y todas sus subclases, rompiendo el principio de cerrado a la modificación. |

### Builder

**Motivación y el "Constructor Telescópico"**

El problema clásico que resuelve el patrón Builder es el del **"Constructor Telescópico"**. Esto ocurre cuando una clase tiene múltiples atributos opcionales, obligando al programador a crear numerosos constructores con diferentes combinaciones de parámetros, o un único constructor monstruoso lleno de parámetros que a menudo se pasan como `null`.

**Ejemplo conceptual:**
Imaginemos una clase `Casa` que puede tener garaje, piscina, estatuas, jardín, etc..
- **Sin Builder:** Tendríamos `new Casa(ventanas, puertas, garaje, null, null, ...)`. Es difícil de leer y propenso a errores.
- **Con Builder:** Se extrae el código de construcción a una clase separada (el builder). El cliente invoca métodos específicos para cada característica: `builder.setGaraje()`, `builder.setPiscina()`.

### Prototype

**Concepto y Propósito**

La intención del patrón es especificar los tipos de objetos a crear por medio de una instancia prototípica, y crear nuevos objetos copiando dicho prototipo.
- **Fundamento:** Rompe la dependencia entre el creador y la clase concreta del producto. El cliente solo conoce la interfaz general del objeto y le solicita una copia, sin importar la complejidad de la clase subyacente.
- **Analogía Biológica:** Se suele comparar con la división mitótica de una célula: tras la división, se obtiene un par de células idénticas a la original.
- **Gestión del estado:** Es ideal cuando la inicialización de un objeto es costosa (por ejemplo, requiere consultas a base de datos o configuraciones complejas). Clonar un objeto ya configurado es más eficiente que crear uno nuevo y configurarlo desde cero.

### Patrones estructurales

Los patrones estructurales se ocupan de cómo las clases y objetos se componen para formar estructuras más grandes y complejas, manteniendo al mismo tiempo la flexibilidad y eficiencia del diseño. Estos patrones facilitan el diseño identificando formas simples de realizar relaciones entre entidades, ayudando a garantizar que cuando una parte de la estructura del sistema cambia, toda la estructura no necesita hacerlo. Los patrones estructurales utilizan dos mecanismos fundamentales de composición: la herencia para componer interfaces o implementaciones a nivel de clases, y la composición de objetos para ensamblar objetos en estructuras más complejas en tiempo de ejecución. Mientras que los patrones de clase estructurales utilizan la herencia para componer clases y son estáticos (fijados en tiempo de compilación), los patrones de objeto estructurales describen formas de componer objetos para realizar nueva funcionalidad, proporcionando mayor flexibilidad mediante la capacidad de cambiar la composición en tiempo de ejecución.

La necesidad de patrones estructurales emerge cuando los sistemas crecen en complejidad y surge la necesidad de integrar componentes que no fueron diseñados originalmente para trabajar juntos, o cuando se requiere añadir funcionalidad sin modificar el código existente. En muchas ocasiones, las interfaces de diferentes clases resultan incompatibles entre sí, requiriendo mecanismos de adaptación que permitan su interoperación. Otras veces, es necesario añadir responsabilidades adicionales a objetos de manera dinámica y transparente, sin afectar a otros objetos de la misma clase. La complejidad de subsistemas puede hacer que su uso directo resulte difícil y propenso a errores, requiriendo interfaces simplificadas que oculten esta complejidad. Estructuras recursivas como árboles o jerarquías necesitan tratamiento uniforme de elementos individuales y compuestos. El acceso directo a ciertos objetos puede requerir control adicional por razones de seguridad, eficiencia o funcionalidad. Los patrones estructurales proporcionan soluciones probadas a estos problemas recurrentes de composición y estructuración.

Los siete patrones estructurales identificados por el Gang of Four abordan diferentes aspectos de la composición de objetos y clases. El patrón Adapter convierte la interfaz de una clase en otra interfaz que los clientes esperan, permitiendo que clases con interfaces incompatibles trabajen juntas; resulta esencial cuando se integran bibliotecas de terceros o componentes legacy con código nuevo que espera diferentes interfaces. El patrón Bridge separa la abstracción de su implementación de modo que ambas puedan variar independientemente, evitando la proliferación exponencial de subclases que resultaría de combinar diferentes abstracciones con diferentes implementaciones; es fundamental cuando tanto las abstracciones como sus realizaciones deben extenderse mediante subclases. El patrón Composite permite componer objetos en estructuras de árbol para representar jerarquías parte-todo, haciendo que los clientes traten de manera uniforme objetos individuales y composiciones de objetos; resulta indispensable para representar estructuras recursivas como sistemas de archivos, interfaces gráficas o documentos estructurados.

El patrón Decorator añade responsabilidades adicionales a un objeto dinámicamente, proporcionando una alternativa flexible a la herencia para extender funcionalidad; permite combinar comportamientos de manera flexible en tiempo de ejecución sin explotar combinatoriamente el número de subclases necesarias. El patrón Facade proporciona una interfaz unificada y simplificada a un conjunto de interfaces en un subsistema, haciendo que el subsistema sea más fácil de usar mediante la reducción de su complejidad aparente; actúa como punto de entrada que oculta la complejidad interna y las interdependencias entre componentes del subsistema. El patrón Flyweight permite soportar grandes cantidades de objetos de granularidad fina de manera eficiente mediante el compartimiento de estado común entre múltiples objetos, separando el estado intrínseco compartido del estado extrínseco específico de cada contexto; resulta crucial para optimizar memoria cuando se requieren miles o millones de objetos similares. El patrón Proxy proporciona un sustituto o representante de otro objeto para controlar el acceso a él, permitiendo realizar operaciones adicionales antes o después de acceder al objeto real; se utiliza para implementar carga diferida, control de acceso, referencias remotas o registros de auditoría.

La selección del patrón estructural apropiado depende del problema específico de composición que enfrenta el diseño. Si el problema es incompatibilidad de interfaces entre componentes existentes, Adapter es la solución natural. Si se necesita añadir funcionalidad de manera dinámica y combinable, Decorator proporciona la flexibilidad requerida. Si se trabaja con estructuras jerárquicas recursivas donde elementos individuales y compuestos deben tratarse uniformemente, Composite es el patrón apropiado. Si un subsistema complejo necesita una interfaz simplificada, Facade reduce la complejidad percibida. Si se requiere controlar o mediar el acceso a objetos, Proxy introduce la indirección necesaria. Si la independencia entre abstracciones e implementaciones es crítica, Bridge previene el acoplamiento. Si la eficiencia de memoria con grandes cantidades de objetos similares es importante, Flyweight proporciona la optimización necesaria. Cada patrón equilibra diferentes fuerzas de diseño: flexibilidad versus simplicidad, eficiencia versus transparencia, acoplamiento versus cohesión.

Los patrones estructurales frecuentemente se combinan en diseños sofisticados para abordar múltiples preocupaciones simultáneamente. Un Facade puede utilizar internamente Adapters para proporcionar una interfaz unificada sobre componentes heterogéneos. Un Composite puede contener Decorators que añaden funcionalidad específica a ciertos nodos del árbol. Un Proxy puede envolver un objeto creado por un Builder o Factory Method. Un Bridge puede implementarse utilizando Strategy para las diferentes implementaciones. Estas combinaciones demuestran que los patrones son principios de diseño flexibles y componibles, no plantillas rígidas que deben seguirse literalmente. La maestría en patrones estructurales requiere comprender no solo cada patrón individualmente, sino también reconocer cuándo combinarlos, cómo se relacionan con otros patrones, y cuándo la complejidad que introducen no está justificada por los beneficios que proporcionan.

| **Patrón** | **Problema que resuelve** | **Mecanismo principal** |
| --- | --- | --- |
| **Adapter** | Incompatibilidad de interfaces | Traducción de interfaz mediante wrapping |
| **Bridge** | Dependencia entre abstracción e implementación | Separación mediante composición |
| **Composite** | Tratamiento uniforme de objetos individuales y compuestos | Estructura recursiva de árbol |
| **Decorator** | Añadir responsabilidades dinámicamente | Wrapping con interfaz compatible |
| **Facade** | Simplificar subsistema complejo | Interfaz unificada de alto nivel |
| **Flyweight** | Optimizar memoria con objetos similares | Compartimiento de estado intrínseco |
| **Proxy** | Controlar acceso a objetos | Indirección mediante sustituto |

La aplicación efectiva de patrones estructurales requiere equilibrar cuidadosamente la flexibilidad y extensibilidad que proporcionan contra la complejidad adicional que introducen. Añadir capas de indirección mediante estos patrones incrementa el número de clases y las relaciones entre ellas, potencialmente haciendo el código más difícil de entender para desarrolladores no familiarizados con los patrones. Esta complejidad solo está justificada cuando existe un problema genuino de composición que resolver: incompatibilidad de interfaces, necesidad de extensión dinámica, control de acceso, o simplificación de complejidad. Aplicar patrones estructurales prematuramente o sin necesidad real constituye sobrediseño que perjudica la mantenibilidad. La decisión de utilizar un patrón estructural debe basarse en fuerzas de diseño concretas presentes en el sistema, no en el deseo de demostrar conocimiento técnico o seguir dogmáticamente principios de diseño sin considerar el contexto específico del problema.

### Adapter (Adaptador)

**Concepto y Motivación**

El problema típico que resuelve este patrón ocurre cuando se intenta integrar una biblioteca de terceros, un sistema legado (legacy) o una clase existente cuya interfaz no coincide con la que requiere nuestra aplicación.
- **Funcionamiento:** El adaptador actúa como un intermediario o "traductor". Envuelve al objeto incompatible (**Adaptee**) y expone la interfaz estándar (**Target**) que espera el cliente. Cuando el cliente realiza una llamada al adaptador, este traduce la solicitud y la redirige al objeto envuelto en un formato que este sí entiende.
- **Analogía del mundo real:** El ejemplo clásico es el de los enchufes eléctricos. Si viajas de Europa a EE.UU., el enchufe de tu portátil (Cliente) no encaja en la toma de pared (Servicio/Adaptee). Necesitas un adaptador físico que actúe de intermediario.
- **Alias:** En los exámenes es muy frecuente que se refieran a él por su alias: **Wrapper** (Envoltorio). Nota: Decorator también usa este alias, pero con un propósito diferente.

### Facade

**Ventajas e Inconvenientes**

El uso de este patrón implica un compromiso entre la simplicidad de uso y la flexibilidad de acceso a las funciones avanzadas.

| Característica | Descripción |
| --- | --- |
| **Aislamiento (Desacoplamiento)** | **Ventaja.** Aísla el código cliente de la complejidad de los componentes del subsistema. Si el subsistema cambia, solo se debe modificar la fachada, no el cliente. |
| **Simplicidad** | **Ventaja.** Proporciona una interfaz sencilla para las tareas más comunes, reduciendo la curva de aprendizaje de la librería o API. |
| **God Object (Objeto Todopoderoso)** | **Desventaja.** Existe el riesgo de que la fachada se convierta en un "God Class" o "Blob" acoplado a todas las clases de la aplicación, violando el principio de responsabilidad única. |
| **Limitación** | **Desventaja.** Puede ocultar funcionalidades avanzadas del subsistema que algunos clientes podrían necesitar (aunque un buen diseño permite saltarse la fachada si es necesario). |

### Proxy

**Tipología de Proxies**

En la literatura técnica y en los exámenes, se suelen distinguir cuatro tipos principales de Proxy según su función específica:

**Tabla de Variantes del Patrón Proxy**

| Tipo de Proxy | Función Principal | Escenario de Uso Típico |
| --- | --- | --- |
| **Proxy Remoto** (Remote Proxy) | Representa un objeto situado en un espacio de direcciones diferente (red). | Sistemas distribuidos, CORBA, Java RMI, Servicios Web. El proxy gestiona la comunicación de red. |
| **Proxy Virtual** (Virtual Proxy) | Crea objetos costosos bajo demanda (Lazy Initialization). | Carga de imágenes pesadas en un documento de texto (solo se cargan al hacer scroll y ser visibles). |
| **Proxy de Protección** (Protection Proxy) | Controla el acceso al objeto original basándose en permisos. | Sistemas de seguridad donde distintos usuarios tienen diferentes niveles de acceso (lectura/escritura). |
| **Referencia Inteligente** (Smart Reference) | Realiza acciones adicionales cuando se accede al objeto. | Contadores de referencias (para recolectores de basura), gestión de bloqueos (locks) en concurrencia, o carga en memoria persistente. |

### Observer

**Estructura y Participantes**

El patrón se articula mediante dos jerarquías: la del sujeto y la del observador.

**Tabla de Participantes del Patrón Observer**

| Participante | Rol y Responsabilidad |
| --- | --- |
| **Subject (Sujeto / Publisher)** | Conoce a sus observadores. Proporciona una interfaz para **añadir** (attach/subscribe) y **eliminar** (detach/unsubscribe) objetos observadores. Envía la notificación a la lista cuando cambia su estado. |
| **Observer (Observador / Subscriber)** | Define una interfaz de actualización para los objetos que deben ser notificados. Típicamente expone un método único: `update()` o `actualizar()`. |
| **ConcreteSubject** | Almacena el estado de interés para los observadores. Envía una notificación a sus observadores cuando su estado cambia. |
| **ConcreteObserver** | Mantiene una referencia a un objeto `ConcreteSubject`. Implementa la interfaz de actualización (`update`) para mantener su estado consistente con el del sujeto. |

**Modelos de Comunicación: Push vs. Pull**

Un aspecto técnico relevante para el examen es la cantidad de información que el sujeto envía al observador durante la notificación:

1.  **Modelo Push (Empujar):** El sujeto envía toda la información detallada sobre el cambio como parámetros en la llamada al método `update()`.
- Ventaja: El observador no necesita consultar nada más.
- Desventaja: Puede enviar información que el observador no necesita y aumenta el acoplamiento con los datos específicos.
2.  **Modelo Pull (Tirar):** El sujeto solo notifica que "algo ha cambiado" (o se pasa a sí mismo como referencia mínima). El observador es responsable de solicitar al sujeto (mediante métodos getter) los datos específicos que necesita.
- Ventaja: Más flexible y eficiente si el observador solo necesita una pequeña parte del estado.

### Command

**Características y Aplicabilidad**

El patrón Command es fundamental para implementar características avanzadas en aplicaciones interactivas y sistemas transaccionales.

1.  **Desacoplamiento GUI y Lógica:**
    Permite que los elementos de la interfaz (botones, menús) no dependan directamente de la lógica de negocio. Un botón "Guardar" simplemente ejecuta un comando genérico, sin saber si guarda en disco o en base de datos.

2.  **Operaciones "Deshacer" (Undo/Redo):**
    Es el patrón por excelencia para implementar la funcionalidad de deshacer. El comando puede guardar el estado previo del receptor (a menudo usando el patrón **Memento**) antes de ejecutar la acción, permitiendo revertir los cambios mediante un método `undo()`.

3.  **Colas y Macros:**
    Al ser objetos, los comandos pueden almacenarse en listas o colas. Esto permite:
- **Encolamiento:** Retrasar la ejecución de tareas o ejecutarlas en hilos separados (pool de hilos).
- **MacroComandos:** Crear comandos complejos que ejecutan una secuencia de otros comandos (patrón Composite).

### Iterator

**Implementación en Lenguajes Modernos**

Este patrón es tan fundamental que está integrado en las librerías estándar de la mayoría de los lenguajes de programación modernos.
- **Java:** Define las interfaces `java.util.Iterator` (con métodos `hasNext`, `next`, `remove`) y `java.lang.Iterable`. Las colecciones estándar (como `ArrayList`, `HashSet`) implementan `Iterable`, lo que permite su uso en bucles `for-each` (sentencia `for (Tipo item : coleccion)`).
- **C# (.NET):** Utiliza las interfaces `IEnumerator` (con `MoveNext`, `Current`, `Reset`) y `IEnumerable`. La instrucción `foreach` es azúcar sintáctico que utiliza este patrón internamente para recorrer colecciones.
- **C++:** La librería STL (Standard Template Library) utiliza iteradores extensivamente para separar los algoritmos de los contenedores.

### Diagrama de casos de uso

**Elementos y Notación Gráfica**

Los componentes básicos que conforman este diagrama describen quién interactúa con el sistema y qué funciones se ejecutan.

**Tabla de Elementos del Diagrama de Casos de Uso**

| Elemento | Descripción y Características | Notación Gráfica |
| --- | --- | --- |
| **Actor** | Representa un rol jugado por una persona, dispositivo hardware u otro sistema que interactúa con el sistema en desarrollo. Es una entidad **externa** al sistema. | Figura humana ("muñeco de palo" o stickman) con el nombre debajo. |
| **Caso de Uso** | Describe un conjunto de secuencias de acciones (incluyendo variantes) que el sistema ejecuta para producir un resultado de valor observable para un actor. Representa una unidad funcional coherente. | Elipse u óvalo con el nombre del caso de uso en su interior o debajo. |
| **Límite del Sistema** | Delimita el ámbito del sistema. Los casos de uso se sitúan dentro del recuadro y los actores fuera, indicando que no son parte del sistema. | Un rectángulo que engloba a los casos de uso. |

### Diagrama de secuencia

**Fragmentos Combinados (Estructuras de Control)**

Para modelar lógica compleja como bucles o condiciones, UML 2.0 introdujo los **marcos de interacción** o fragmentos combinados. Se representan como un rectángulo que engloba una parte de las líneas de vida con una etiqueta en la esquina superior izquierda:
- **`alt` (Alternative):** Modela una decisión tipo `if-else`. El marco se divide en secciones separadas por una línea punteada horizontal; solo se ejecuta una sección según la condición.
- **`opt` (Option):** Modela una decisión tipo `if` simple (sin `else`). Se ejecuta solo si la condición es verdadera.
- **`loop` (Loop):** Modela un bucle repetitivo (`for`, `while`). Se suele indicar la condición de salida o el número de iteraciones entre corchetes `[ ]`.

**Esquema ASCII simplificado:**

```text
   Actor       Objeto A        Objeto B
     |            |               |
     |  Mensaje1  |               |
     |----------->|               |
     |            |===            |
     |            |  Mensaje2()   |
     |            |-------------->|
     |            |               |=== (Activación)
     |            |   Retorno     |
     |            |<--------------|
     |            |===            |
     |            |               |
```

### Asociación

**Notación y Elementos Gráficos**

Gráficamente, una asociación binaria estándar se representa mediante una **línea continua sólida** que conecta dos clases.

Sobre esta línea pueden aparecer diversos elementos decorativos que precisan la semántica de la relación:

1.  **Nombre de la Asociación:** Suele ser un verbo o frase verbal que describe la naturaleza de la relación (ej. "trabaja para", "posee"). Se coloca sobre o bajo la línea.
2.  **Dirección de lectura:** Un pequeño triángulo sólido junto al nombre puede indicar en qué sentido debe leerse la frase (ej. Persona \blacktriangleright Conduce \blacktriangleright Coche).
3.  **Roles:** Se ubican en los extremos de la línea, junto a la clase. Describen el papel que juega esa clase en la relación (ej. en una relación entre `Persona` y `Empresa`, los roles podrían ser `empleado` y `empleador`).
4.  **Navegabilidad:** Se indica mediante una **flecha abierta** (con forma de punta de lanza, no triángulo relleno) en uno de los extremos.
- Si hay flecha, la asociación es **unidireccional**: el objeto origen conoce al destino, pero no a la inversa.
- Si no hay flechas (o hay en ambos lados), la asociación es **bidireccional**: ambos objetos se conocen y pueden enviarse mensajes mutuamente.

**Fuentes:** [OMG: UML](https://www.omg.org/spec/UML/); [Java Language Specification](https://docs.oracle.com/javase/specs/); [Microsoft: programación orientada a objetos en C#](https://learn.microsoft.com/dotnet/csharp/fundamentals/object-oriented/); [Microsoft: patrones de diseño en Azure](https://learn.microsoft.com/azure/architecture/patterns/). Ejemplos y explicación originales.
