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


**Fuentes:** [OMG: UML](https://www.omg.org/spec/UML/); [Java Language Specification](https://docs.oracle.com/javase/specs/); [Microsoft: programación orientada a objetos en C#](https://learn.microsoft.com/dotnet/csharp/fundamentals/object-oriented/); [Microsoft: patrones de diseño en Azure](https://learn.microsoft.com/azure/architecture/patterns/). Ejemplos y explicación originales.
