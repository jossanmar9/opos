# Tema 2. Lenguajes de programación y estructura de programas

**Programa:** lenguajes y tipos de datos, operadores, decisión, iteración, recursividad, procedimientos, funciones y parámetros, vectores, registros y estructura de programas.

## 1. Lenguajes y paradigmas

Un programa describe una transformación de datos o un comportamiento esperado mediante instrucciones expresadas en un lenguaje formal. Su sintaxis determina qué construcciones están permitidas; la semántica su significado; las reglas pragmáticas orientan su utilización en soluciones reales. El código fuente es texto elaborado por programadores. El código máquina es una codificación específica de la arquitectura. Ensamblador emplea mnemónicos cercanos a las instrucciones de CPU. Los lenguajes de alto nivel abstraen memoria, flujo, datos y operaciones, lo que facilita portabilidad, aunque no elimina diferencias de rendimiento ni de entorno.

Un compilador traduce unidades de código antes de ejecutar, pudiendo generar código máquina u otro formato intermedio. Un intérprete ejecuta una representación del programa en un entorno de ejecución. La distinción no siempre es binaria: CPython compila a bytecode interpretado; Java y .NET compilan a código intermedio que puede convertirse en código máquina mediante JIT (just in time) o AOT (ahead of time). El enlazador resuelve símbolos de unidades compiladas y bibliotecas. El cargador del sistema operativo prepara el proceso. Una biblioteca aporta funciones reutilizables; un framework proporciona estructuras y controla parte del ciclo de ejecución.

El paradigma imperativo describe pasos que cambian estado. El procedural organiza en subprogramas. La orientación a objetos encapsula estado y comportamiento. El declarativo expresa qué resultado se desea (SQL); la programación funcional favorece funciones y transformación de valores, evitando efectos laterales innecesarios. La programación lógica usa hechos y reglas de inferencia. Los lenguajes pueden admitir múltiples paradigmas. Un script automatiza tareas mediante un entorno, no se define por ser siempre interpretado ni por tamaño.

| Lenguaje | Rasgos característicos |
|---|---|
| C | Compilación nativa, tipos estáticos, gestión explícita de memoria mediante punteros y bibliotecas |
| Java | Tipado estático, bytecode y JVM, orientación a objetos, recolector |
| C# | Tipado estático, .NET y CIL, genéricos, LINQ y asincronía |
| Python | Tipado dinámico, objetos y funciones, indentación significativa |
| JavaScript | Tipado dinámico, prototipos, ejecución en navegador o servidor |
| SQL | Declarativo, orientado a operaciones sobre conjuntos de datos |

El tipado estático comprueba tipos principalmente antes de ejecución, mientras que el dinámico asocia tipos a valores en ejecución. La inferencia de tipos no convierte un lenguaje en dinámico: el compilador puede deducir el tipo. Los adjetivos fuerte y débil no tienen definición universal; conviene analizar conversiones implícitas y garantías. En Python sumar un entero a una cadena da TypeError, mientras JavaScript puede convertir implícitamente y concatenar. Un lenguaje estático no impide todos los errores lógicos.

## 2. Representación de tipos y variables

Una variable identifica un almacenamiento o una referencia a un valor según el lenguaje. Declaración introduce un identificador; inicialización establece su primer valor; asignación cambia la asociación o el contenido. Constante impide o limita cambios, pero una referencia constante a un objeto mutable no convierte sus propiedades en inmutables. Ámbito determina dónde es visible el nombre; duración determina cuándo existe el almacenamiento. Una variable local normalmente existe durante ejecución de su bloque o llamada, aunque una clausura puede mantenerla viva.

Los enteros con signo de n bits en complemento a dos representan desde -2^(n-1) hasta 2^(n-1)-1. Sin signo de n bits abarcan 0 a 2^n-1. En un entero de 8 bits con signo el máximo es 127; sumar 1 puede provocar desbordamiento, dependiendo del lenguaje y tipo. En Java los enteros primitivos de 32 bits desbordan con semántica modular; Python admite enteros de precisión arbitraria limitada por memoria. En C el desbordamiento de enteros con signo tiene comportamiento indefinido, mientras los sin signo siguen aritmética modular. No asumir resultados comunes.

Los reales de coma flotante (IEEE 754) representan una aproximación en binario mediante signo, exponente y significando. En binary32 hay 1 bit de signo, 8 de exponente y 23 de fracción; en binary64, 1, 11 y 52. Los números normales usan un bit inicial implícito. Existen ceros con signo, subnormales, infinitos y NaN. En general 0.1 no se representa exactamente en binario. Comparar resultados aproximados requiere tolerancia basada en escala. Para importes monetarios se prefiere decimal exacto o unidades mínimas enteras y reglas de redondeo explícitas.

Booleano representa verdadero/falso. Un carácter representa una unidad del esquema del lenguaje, no necesariamente un carácter Unicode perceptible. Una cadena es una secuencia de unidades; Unicode distingue punto de código y grafema; UTF-8 usa entre uno y cuatro bytes por punto de código válido. Un carácter acentuado puede representarse como letra más marca combinante, por lo que longitud visual y longitud de almacenamiento difieren. Tipos enumerados limitan un conjunto de símbolos, como Estados.PENDIENTE y Estados.RESUELTO. Tipos opcionales expresan posible ausencia; no se confunden con cero o cadena vacía.

Los tipos compuestos agrupan valores. Arrays, listas, registros, tuplas, conjuntos, mapas y objetos difieren en acceso, orden, mutabilidad y heterogeneidad. En C una estructura agrupa campos y el compilador puede añadir relleno de alineación; en Python una dataclass genera operaciones sobre atributos; Java ofrece records adecuados para portadores de información. En todos los casos, el tipo modela invariantes: una fecha debe ser válida, una cantidad no negativa.

## 3. Operadores, evaluación y conversiones

Los aritméticos incluyen suma, resta, multiplicación, división, resto y potenciación según lenguaje. La división de enteros puede truncar hacia cero o aplicar suelo. En Python 7//3 da 2, -7//3 da -3, -7%3 da 2; en C/Java la división entera de -7 entre 3 trunca hacia cero y el resto es -1. La identidad a=b*q+r debe preservarse según convención. El resto de una división por cero no está definido como valor normal. El operador + puede sobrecargarse para otros tipos, por lo que 1+2 y concatenación de cadenas no representan la misma semántica.

Una asignación no es comparación. En C, Java y Python == compara igualdad según el tipo; en Python is compara identidad de objeto; en Java == para referencias compara identidad, mientras equals puede establecer igualdad lógica. JavaScript === evita las conversiones de ==, sin que eso convierta todas las comparaciones de objetos en comparación de contenido. Los operadores relacionales producen booleanos. Precedencia y asociatividad definen agrupación: 2+3*4 equivale a 14; los paréntesis facilitan lectura. La evaluación de operandos no siempre sigue el mismo orden en todos los lenguajes.

Lógica proposicional: NOT invierte; AND es verdadera si ambos operandos son verdaderos; OR si al menos uno lo es; XOR si exactamente uno es verdadero. Las leyes de De Morgan transforman NOT(A AND B) en NOT A OR NOT B, y NOT(A OR B) en NOT A AND NOT B. El cortocircuito evita evaluar un operando si el resultado ya está determinado, lo que permite comprobar ausencia antes de acceder: en Java, obj != null && obj.valido(). En Python and/or devuelven un operando, no forzosamente un booleano. No confundir operadores lógicos con los bit a bit, que operan sobre posiciones binarias.

Ejemplo binario de máscaras: 0b1010 AND 0b1100 da 0b1000; OR da 0b1110; XOR da 0b0110. Una máscara con un bit activo permite comprobar un permiso con AND y establecerlo con OR. Para eliminar el bit se aplica AND con el complemento de la máscara dentro del ancho previsto. Un desplazamiento lógico a la derecha introduce ceros; el aritmético puede extender signo. Desplazar fuera del rango o sobre negativos se rige por cada lenguaje.

Conversiones implícitas y explícitas cambian representación. Convertir entero grande a flotante puede perder exactitud; convertir decimal a entero puede truncar o requerir redondeo. Convertir entrada de texto a número necesita control de formato y rango. Las validaciones se hacen antes de confiar en resultados. Ejemplo: «12.50» es cantidad decimal; tratarla como entero de euros elimina céntimos.

## 4. Secuencia y estructuras de decisión

Un programa estructurado puede expresarse combinando secuencia, selección e iteración. La secuencia ejecuta instrucciones en orden. Una condición decide qué bloque ejecutar. if/else elige entre dos alternativas; if/elif/else elige la primera condición verdadera; varios if independientes pueden ejecutar varias ramas. Una selección múltiple switch o match selecciona casos según reglas del lenguaje. Algunos switch clásicos permiten continuar al caso siguiente si no se usa break; otros lenguajes no.

```python
def nivel_prioridad(urgente, impacto):
    if impacto < 1:
        raise ValueError("Impacto incorrecto")
    if urgente and impacto >= 5:
        return "critica"
    elif urgente or impacto >= 5:
        return "alta"
    return "normal"
```

La función primero verifica el dominio. Para urgente=True, impacto=5 devuelve crítica; para False y 6 devuelve alta; para False y 4 normal. Un orden incorrecto, comprobando primero la condición amplia urgente or impacto >= 5, haría inalcanzable la rama crítica. Al diseñar intervalos, se debe garantizar cobertura y ausencia de solapamiento no deseado. En pruebas, valores frontera (4,5,6 y 0) detectan operadores equivocados.

Un fallo común es encadenar comparaciones pensando que todos los lenguajes tienen la semántica matemática. En Python 0 < x < 10 comprueba ambas comparaciones evaluando x una vez. En C y JavaScript, 0 < x < 10 puede convertirse en comparación con el resultado booleano de la primera operación; debe expresarse explícitamente con AND lógico. El diseño no depende de usar la sintaxis más breve sino de transmitir la condición correcta.

## 5. Iteración, invariantes y control

El bucle while evalúa antes de entrar, por lo que puede ejecutar cero iteraciones. do-while evalúa después, al menos una vez. Un for clásico agrupa inicialización, condición e incremento; un foreach recorre los elementos de una colección; un for de Python itera sobre un iterable. range(0,n) produce valores de 0 hasta n-1. Si se necesita incluir n hay que usar range(n+1). break termina el bucle más interno; continue salta a la siguiente iteración. return termina la función, incluso si está dentro de un bucle. Se debe distinguir terminación por condición de terminación excepcional.

```python
def contar_mayores(valores, limite):
    total = 0
    for v in valores:
        if v > limite:
            total += 1
    return total
```

Con [3,8,2,8,5] y límite 5, total empieza 0; sigue 0 (3), 1 (8), 1 (2), 2 (8) y 2 (5). Invariante: tras procesar k elementos, total coincide con número de los primeros k que superan límite. La inicialización verifica k=0, cada paso preserva la propiedad y cuando k=n el resultado es correcto. El coste temporal es O(n) y espacio adicional O(1).

Para búsqueda lineal se retorna al hallar coincidencia; si no, se usa un marcador inequívoco (None o -1 si son imposibles como resultado). La búsqueda binaria requiere datos ordenados y reduce a la mitad el intervalo. Un diseño basado en intervalo semiabierto [izq,der) evita errores de índice:

```python
def posicion(a, x):
    izq, der = 0, len(a)
    while izq < der:
        m = izq + (der - izq) // 2
        if a[m] < x:
            izq = m + 1
        else:
            der = m
    if izq < len(a) and a[izq] == x:
        return izq
    return -1
```

Para [2,4,4,8,10] y x=4, intervalo [0,5) visita m=2 (4), der=2; m=1 (4), der=1; m=0 (2), izq=1. Devuelve índice 1, primera ocurrencia. El acceso a a[izq] está protegido si la lista está vacía o x es mayor que todos. La variante der-izq decrece y no puede ser negativa. Coste O(log n), espacio O(1). El cálculo de punto medio evita posible overflow en lenguajes de entero fijo.

Bucles anidados no implican siempre O(n²). Dos bucles sucesivos de n pasos cuestan O(n). Dos anidados que recorren todos los pares cuestan O(n²); un bucle interno que duplica contador hasta n cuesta O(log n) por paso exterior, y si hay n exteriores O(n log n). Si se modifica la colección mientras se itera, puede saltarse un elemento, producir excepción o invalidar iteradores; construir otra colección o usar el mecanismo seguro del lenguaje.

## 6. Recursividad

Un subprograma recursivo se llama a sí mismo directa o indirectamente. Necesita caso base y una transformación que acerque al caso base. Cada llamada conserva contexto, argumentos y dirección de retorno normalmente en una pila de llamadas. La profundidad puede provocar desbordamiento. La recursion de cola puede optimizarse en algunos lenguajes, pero no es garantía universal.

```python
def factorial(n):
    if n < 0:
        raise ValueError("n debe ser no negativo")
    if n <= 1:
        return 1
    return n * factorial(n - 1)
```

Para 4 se apilan factorial(4), (3), (2), (1); al devolver 1 se calcula 2, después 6, después 24. Tiempo lineal en número de llamadas si se considera constante cada multiplicación (el coste real aumenta con tamaño del entero), espacio O(n) en pila. Una versión iterativa conserva acumulador y utiliza O(1) referencias adicionales. En Fibonacci ingenuo las llamadas a F(n-1) y F(n-2) repiten subproblemas: tiempo exponencial, profundidad lineal. Memorización guarda resultados por n; versión iterativa utiliza dos acumuladores.

La recursión es natural en árboles. Recorrer un directorio con hijos exige distinguir archivos y directorios y evitar seguir enlaces cíclicos sin control. Un recorrido en profundidad emplea pila implícita o explícita; uno en anchura emplea cola. En un árbol binario, preorden procesa raíz-izquierda-derecha, inorden izquierda-raíz-derecha y postorden izquierda-derecha-raíz. En un árbol de búsqueda, inorden emite valores en orden según comparador. Para grafos hay que marcar visitados; el árbol ideal, al no tener ciclos, no requiere ese control.

## 7. Subprogramas, funciones y parámetros

Una función devuelve un resultado según su contrato; un procedimiento realiza una operación y puede no devolver valor significativo. La distinción formal depende del lenguaje. La firma incluye nombre, parámetros y elementos exigidos por el lenguaje; en Java no se sobrecarga solo por retorno. Parámetros formales aparecen en definición, argumentos efectivos en llamada. Posicionales se asignan por posición; nombrados por nombre; valores por defecto cubren argumentos omitidos; varargs acepta cantidad variable según reglas del lenguaje.

Paso por valor copia un valor. Si el valor es una referencia, se copia esa referencia, y ambas pueden apuntar al mismo objeto. En Java el paso es por valor, incluidas referencias; en Python se habla de paso por asignación o compartición de objetos. Reasignar un parámetro no cambia el nombre exterior, pero mutar un objeto compartido sí puede cambiarlo. C permite pasar direcciones mediante punteros, que se pasan por valor. C++ admite referencias; C# distingue ref, out e in entre modalidades explícitas.

```python
def cambia(x):
    x.append(7)
    x = [9]

a = [1, 2]
cambia(a)
print(a)   # [1, 2, 7]
```

El primer cambio modifica la lista compartida. Después x se vincula a una lista nueva y no altera la variable a del llamador. Argumentos por defecto mutables en Python se evalúan al definir la función, no en cada llamada. Para evitar compartir inadvertidamente una lista, usar None como valor por defecto y crear una nueva dentro.

Una función pura devuelve resultado determinado por argumentos y no modifica estado observable. Favorece pruebas y razonamiento. Una función con efectos laterales puede escribir archivo, actualizar base o imprimir. Escribir código modular separa cálculo de entrada/salida. Las precondiciones delimitan entradas válidas, poscondiciones expresan garantías e invariantes deben conservarse. La documentación no sustituye validación de entradas externas. Las excepciones ofrecen un canal distinto al resultado normal y deben capturarse donde se pueda recuperar o traducir el fallo, no silenciarse de forma indiscriminada.

## 8. Vectores, matrices y registros

Un vector es una secuencia indexada. Un array clásico de n elementos de tamaño s comienza en dirección base; si los índices empiezan en cero y el almacenamiento es contiguo, dirección de i = base+i*s. Acceso por índice O(1), recorrido O(n), inserción en medio O(n) si hay que desplazar elementos. Un array dinámico aumenta capacidad cuando se llena, habitualmente con crecimiento geométrico: append tiene coste amortizado O(1) aunque una ampliación aislada O(n). Una lista enlazada permite insertar tras nodo conocido O(1), pero localizar posición suele ser O(n). En lenguaje de alto nivel una lista no necesariamente es enlazada.

En matrices de m filas y n columnas almacenadas por filas, posición (i,j) se calcula i*n+j, y por columnas j*m+i. Para matriz 3x4 de enteros de 4 bytes, base 1000, elemento [2,1] en orden por filas se sitúa en 1000+(2*4+1)*4=1036. En orden por columnas, 1000+(1*3+2)*4=1020. El orden de recorrido afecta localidad de caché. Los vectores irregulares (arrays de arrays) pueden tener filas de distintas longitudes.

Un registro reúne campos identificados por nombre, posiblemente de tipos diferentes. Una lista de registros es adecuada para representar filas. En Python se usa dict, namedtuple o dataclass; en C struct; en Java record. La siguiente definición usa dataclass inmutable de manera superficial:

```python
from dataclasses import dataclass

@dataclass(frozen=True)
class Incidencia:
    codigo: int
    prioridad: int
    titulo: str

def seleccionar(datos, minimo):
    return [i for i in datos
            if i.prioridad >= minimo]
```

Una colección asociativa mapa vincula claves a valores; un conjunto almacena pertenencia. Un mapa hash permite acceso esperado constante bajo condiciones normales; colisiones y redimensionamientos influyen. Los contratos de hash e igualdad son relevantes: una clave cuyo hash cambia después de insertarse puede quedar inaccesible. Los registros pueden persistirse como JSON, CSV o formatos binarios: serializar no significa que se conserve identidad de objeto ni métodos.

## 9. Estructura, módulos y ejecución

Un programa organizado separa entrada, validación, lógica de dominio, acceso a recursos y salida. En Python se pueden definir funciones en módulos e importar; el bloque if __name__ == "__main__" permite ejecutar una entrada sin lanzarla al importar. En C/Java/C# se define un punto de entrada según el tipo de programa. Una aplicación web usa un framework que invoca controladores ante peticiones. El módulo ofrece interfaz pública y detalles privados por convención o controles del lenguaje.

Errores de sintaxis impiden interpretar o compilar; errores de tipo pueden detectarse estáticamente o al ejecutar; errores de ejecución incluyen excepción y agotamiento de recursos; errores lógicos producen resultado incorrecto sin fallo visible. Depuración usa puntos de interrupción, inspección de estado y pila, trazas y pruebas. Los mensajes de error deben ser comprensibles sin revelar datos sensibles. Se recomienda registrar contexto suficiente, no contraseñas ni tokens.

Una entrada numérica debe validar formato y rango. Para procesar un CSV, tratar archivos con un gestor de contexto cierra el recurso aun cuando hay excepción. Separar lectura de transformación permite ensayar la segunda sin depender del fichero. Gestionar recursos no se reduce a memoria: conexiones, descriptores, bloqueos y transacciones requieren liberación.

## 10. Ejercicio integrado

Diseñar un programa que calcule las horas pendientes de incidencias abiertas por técnico. Se recibe una lista de registros, cada uno con técnico, estado y minutos estimados. Se rechazan minutos negativos. No se usa un acumulador global para evitar resultados dependientes de ejecuciones previas. La función devuelve un mapa; la presentación es otra función.

```python
def pendientes(incidencias):
    totales = {}
    for i in incidencias:
        minutos = i["minutos"]
        if not isinstance(minutos, int) or minutos < 0:
            raise ValueError("Minutos incorrectos")
        if i["estado"] != "cerrada":
            clave = i["tecnico"]
            totales[clave] = totales.get(clave, 0) + minutos
    return totales

def mostrar(totales):
    for nombre in sorted(totales):
        h, m = divmod(totales[nombre], 60)
        print(f"{nombre}: {h}h {m}min")
```

Para A abierta 70, B cerrada 90, A pendiente 50 y C abierta 15, el mapa evoluciona {A:70}, {A:70}, {A:120}, {A:120,C:15}. La salida A:2h 0min; C:0h 15min. Si se requiere mostrar B con cero, debe inicializarse el conjunto de técnicos o incluir todos los registros antes de filtrar. Ese cambio es de requisito. Ordenar nombres cuesta O(k log k) para k técnicos, el recorrido O(n); memoria O(k). En aplicaciones reales, bool es subtipo de int en Python, así que para prohibir True como minutos se usa type(minutos) is int u otra validación explícita. Los campos ausentes y estados desconocidos también deben verificarse según contrato.

## 11. Autoevaluación razonada

- ¿Cuántas iteraciones hace un while con condición falsa inicialmente? Ninguna.
- ¿Qué significa cortocircuito? Se omite evaluación cuando el resultado lógico ya se conoce.
- ¿Qué ocurre si una función recursiva no se acerca a caso base? Puede no terminar o agotar pila.
- ¿Por qué un índice 5 de vector de longitud 5 suele ser inválido? Índices base cero: 0 a 4.
- ¿Qué copia Java al pasar un objeto? El valor de su referencia, no una copia del objeto.
- ¿Diferencia entre sintaxis y semántica? Forma válida y significado de esa forma.
- ¿Por qué validar un valor antes de convertirlo? Para controlar formato/rango y evitar errores o pérdidas.
- ¿Es una lista de Python lo mismo que una lista enlazada? No; CPython implementa una estructura de array dinámico.
- ¿Cómo distinguir coste de dos bucles consecutivos y anidados? Se suman los primeros; se multiplican los recorridos completos de los segundos.

## Laboratorio. Trazado, registros y contratos de programa

### Ejecución paso a paso de un algoritmo

Sea el objetivo hallar la fecha de incidencia más antigua que todavía está abierta y, si hay empate, menor id. Usar mínimo inicial None, no una fecha fija artificial. En el recorrido, descartar cerradas, comparar fecha y después id. Es importante devolver ausencia cuando la colección está vacía o no contiene casos abiertos.

```python
def primera_abierta(datos):
    elegido = None
    for d in datos:
        if d["estado"] != "abierto":
            continue
        clave = (d["fecha"], d["id"])
        if elegido is None:
            elegido = d
        elif clave < (elegido["fecha"], elegido["id"]):
            elegido = d
    return elegido
```

Las fechas deben estar normalizadas a fechas reales o ISO con formato fijo; comparar textos de fecha DD/MM/AAAA no preserva orden cronológico. Para [cerrada 01/11 id 10, abierta 08/11 id 8, abierta 04/11 id 7, abierta 04/11 id 5], la primera se omite; elegido id8; después id7 por fecha; finalmente id5 por desempate. El invariante indica que elegido es el mínimo de candidatos ya procesados. Tiempo O(n), almacenamiento adicional O(1). Ordenar todos y seleccionar primero cuesta O(n log n) típicamente y puede reservar memoria adicional; resulta innecesario si solo interesa un mínimo.

### Matrices y cálculo por filas

Un conjunto de tres técnicos registra tickets resueltos por cuatro semanas: matriz [[4,7,3,6],[1,8,7,2],[5,4,0,9]]. Las sumas por filas son 20,18,18; por columnas 10,19,10,17; total 56. El algoritmo recorre m*n elementos. El índice exterior representa técnico y el interior semana. Un error típico inicializa acumulador de columna dentro del bucle de fila y pierde totales previos.

```python
def resumen(matriz):
    if not matriz:
        return [], [], 0
    n = len(matriz[0])
    columnas = [0] * n
    filas = []
    for fila in matriz:
        if len(fila) != n:
            raise ValueError("Matriz irregular")
        suma = 0
        for j, valor in enumerate(fila):
            if valor < 0:
                raise ValueError("Valor negativo")
            suma += valor
            columnas[j] += valor
        filas.append(suma)
    return filas, columnas, sum(filas)
```

La validación de rectangularidad se hace antes de acceder por índice. El vector columnas no se recrea en cada fila. Complejidad O(mn) temporal, O(m+n) espacio adicional. Un array 2D creado en Python mediante [[0]*n]*m repite referencias a la misma lista, por lo que modificar un elemento puede afectar varias filas. Usar [[0]*n for _ in range(m)] para crear listas distintas. La copia superficial de lista de listas también comparte las internas. Si una función promete no modificar entrada, no basta copiar referencia exterior y mutar fila interna.

### Pila, llamadas y búsqueda

Una función G(n) calcula suma desde n hasta 0 mediante G(n)=n+G(n-1), G(0)=0. Con n=3, pila contiene 3,2,1,0 y se liberan devolviendo 0,1,3,6. La versión iterativa agrega valores 1 a n; fórmula n(n+1)/2 evita recorrido pero requiere controlar overflow y división. En un entero fijo de 32 bits, n=65535 produce suma 2147450880, que cabe en int con signo, pero n*(n+1)=4294901760 no cabe. Calcular en tipo ancho o dividir factor par antes de multiplicar. El resultado matemático correcto no implica que todos los valores intermedios sean representables.

Un programa de pila puede comprobar delimitadores equilibrados: al leer apertura la apila; al leer cierre exige cima correspondiente; al terminar pila vacía. Para ({[]}) se apilan (, {, [, se desapilan ], }, ); para ([)] al leer ) cima [ no coincide. Coste O(n), espacio máximo O(n). Si hay cadenas o comentarios, no tratar delimitadores dentro de ellos como código; esto requiere análisis léxico, no únicamente pila de caracteres. Distinguir problemas simples de gramática completa.

### Diseño de pruebas y manejo de excepciones

Una función que calcula tarifa con tramos 0..60 minutos, 61..180 y más de 180 debe definir qué pasa con negativos, fracciones, cero y valores extremos. No probar solo 30,90,200: comprobar 60/61 y 180/181. Si necesita trabajar en céntimos, usar entero y especificar redondeo. Si entrada viene de JSON, bool, string y null deben rechazarse o convertirse según contrato explícito, no de modo accidental.

Capturar excepciones en nivel que puede actuar: una función parsear puede emitir ValueError con detalle interno; controlador transforma a error de validación sin traza ni secretos. Un finally garantiza tarea de limpieza, pero no debe retornar un valor que suprima una excepción involuntariamente. Un recurso abierto mediante contexto with se cierra al salir; en Java try-with-resources y en C# using proporcionan mecanismos análogos. Las excepciones no se usan como flujo ordinario para ocultar condición frecuente sin razón; si búsqueda puede no hallar dato, retorno opcional puede ser más claro.

### Comparación de sintaxis en varios lenguajes

```java
static int suma(int[] valores) {
    int total = 0;
    for (int valor : valores) {
        total = Math.addExact(total, valor);
    }
    return total;
}
```

```csharp
static int Suma(int[] valores) {
    int total = 0;
    foreach (int valor in valores)
        total = checked(total + valor);
    return total;
}
```

```python
def suma(valores):
    total = 0
    for valor in valores:
        total += valor
    return total
```

Todos recorren una colección, pero las dos primeras versiones lanzan error por desbordamiento de int gracias a mecanismos explícitos, mientras la tercera admite enteros grandes. El propósito es distinguir contrato, tipo y sintaxis: trasladar un algoritmo entre lenguajes implica comprobar sus garantías, no sustituir palabras reservadas. En C# checked afecta operaciones integrales relevantes; Java Math.addExact lanza ArithmeticException si excede rango.


**Fuentes:** [Python: tutorial oficial](https://docs.python.org/3/tutorial/); [Java Language Specification](https://docs.oracle.com/javase/specs/); [C#: documentación del lenguaje](https://learn.microsoft.com/dotnet/csharp/); [MDN: JavaScript](https://developer.mozilla.org/docs/Web/JavaScript). Ejemplos originales.
