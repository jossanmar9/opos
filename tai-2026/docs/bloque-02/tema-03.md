# Tema 3. Estructuras de datos, ficheros, algoritmos y formatos

**Programa:** tipos abstractos y estructuras de datos; organizaciones de ficheros; algoritmos y formatos de información y ficheros.

## 1. Tipos abstractos de datos (TAD)

Un tipo de dato especifica valores admisibles y operaciones. Un TAD describe comportamiento observable, sin imponer implementación. Una pila ofrece apilar, desapilar y consultar cima independientemente de si se implementa con vector o lista. La estructura de datos es organización concreta en memoria o almacenamiento que materializa operaciones. Encapsular implementación permite cambiar representación sin alterar interfaz.

Los tipos primitivos dependen de lenguaje: enteros de distintos tamaños, reales, booleanos y caracteres. Registros agrupan campos heterogéneos; vectores contienen elementos indexados de tipo o representación común; cadenas son secuencias de unidades/caracteres según lenguaje. Tipos compuestos pueden combinar estructuras y referencias. El coste de operar importa tanto como almacenar los datos.

## 2. Estructuras lineales

| Estructura | Operaciones y propiedades |
|---|---|
| Vector estático | Posiciones contiguas; acceso por índice O(1); capacidad fija |
| Vector dinámico | Crece reasignando capacidad; inserción al final amortizada O(1) en diseño habitual |
| Lista enlazada simple | Nodos con dato y siguiente; acceso por posición O(n) |
| Lista doble | Referencias anterior y siguiente; recorrido bidireccional |
| Pila | LIFO: último en entrar, primero en salir |
| Cola | FIFO: primero en entrar, primero en salir |
| Deque | Inserción y extracción por ambos extremos |
| Cola de prioridad | Extracción según prioridad, no necesariamente orden de llegada |

En un vector indexado desde cero, dirección de elemento i = base + i × tamaño del elemento, suponiendo tamaño fijo y organización contigua. Insertar en medio requiere desplazar elementos O(n); una lista puede insertar O(1) si conoce nodo precedente o posición enlazada, pero localizarlo puede costar O(n). Las listas tienen sobrecoste de referencias y peor localidad de caché. Los vectores dinámicos suelen crecer geométricamente; una expansión individual cuesta O(n), aunque coste amortizado de append puede ser O(1).

Una pila se usa para llamadas de funciones, deshacer operaciones y análisis de expresiones. Una cola sirve para trabajos de impresión y atención. Una cola circular con vector reutiliza posiciones mediante índices módulo capacidad; se distingue vacía y llena con contador o reservando una posición. La política FIFO se refiere a extracción, no a ejecución simultánea. Una cola de prioridad puede implementarse con heap, con inserción y extracción O(log n) y consulta de máximo/mínimo O(1) en heap binario.

Ejercicio: se insertan A, B y C, luego se extraen dos elementos. Una pila devuelve C y B; una cola devuelve A y B.

## 3. Mapas, conjuntos y tablas hash

Un mapa asocia claves a valores; un conjunto almacena elementos sin duplicados. Pueden implementarse mediante tablas hash o árboles. Una función hash transforma clave en valor útil para localizar cubeta. Colisión: claves distintas coinciden en posición. Encadenamiento guarda varios elementos por cubeta; direccionamiento abierto busca otra posición según estrategia (sondeo lineal, cuadrático o doble hashing).

Factor de carga = elementos/capacidad. Una tabla hash con buen diseño ofrece acceso esperado O(1), pero peor caso puede ser O(n); expansión cuesta tiempo. Un hash de tabla no tiene por qué ser criptográfico. Los diccionarios no garantizan orden universal: depende de implementación; un árbol equilibrado permite recorrido ordenado y búsquedas por rango eficientes.

Los conjuntos permiten unión, intersección, diferencia y pertenencia. Un conjunto de identificadores detecta duplicados; un mapa permite contar incidencias por centro. Ejemplo: procesar n tickets y acumular contador por categoría en un mapa hash tiene tiempo esperado O(n), si operaciones de mapa son esperadamente constantes.

## 4. Árboles y grafos

Un árbol es estructura jerárquica de nodos y enlaces. Raíz no tiene padre; hoja no tiene hijos; altura mide longitud máxima de raíz a hoja según convención; profundidad de nodo distancia desde raíz. Un árbol binario tiene hasta dos hijos por nodo, no necesariamente ordenados. En árbol binario de búsqueda, claves menores se sitúan a un lado y mayores al otro según regla; duplicados requieren política. Búsqueda cuesta O(h), con h altura; equilibrado da O(log n), degenerado O(n).

AVL y rojo-negro mantienen equilibrio mediante rotaciones y reglas. B y B+ son árboles de gran factor de ramificación adecuados a almacenamiento por bloques; B+ mantiene claves de datos normalmente en hojas enlazadas, útiles para rangos. Heap binario cumple propiedad de prioridad entre padre e hijos pero no orden total entre ramas. Un trie organiza claves por prefijos (búsqueda de cadenas).

| Recorrido binario | Orden |
|---|---|
| Preorden | Raíz, izquierda, derecha |
| Inorden | Izquierda, raíz, derecha |
| Postorden | Izquierda, derecha, raíz |
| Por niveles | Desde raíz por profundidad, mediante cola |

En un árbol de búsqueda, inorden produce claves ordenadas según su política. Un grafo G=(V,E) contiene vértices y aristas; puede ser dirigido/no dirigido, ponderado/no ponderado, conexo o no. Una red de equipos puede modelarse como grafo; una dependencia de tareas como grafo dirigido. Matriz de adyacencia ocupa O(V²) y consulta arista O(1); lista de adyacencia ocupa O(V+E), apropiada para grafos dispersos.

Búsqueda en anchura (BFS) usa cola y encuentra distancia mínima en número de aristas en grafos no ponderados. Búsqueda en profundidad (DFS) usa pila/recursividad y sirve para explorar componentes y detectar determinados ciclos. Con listas de adyacencia, ambos recorren O(V+E). Dijkstra obtiene caminos de coste mínimo con pesos no negativos; Bellman-Ford admite pesos negativos y detecta ciclos negativos alcanzables; no todos los grafos permiten solución de camino mínimo finita. Ordenación topológica se aplica a grafos dirigidos acíclicos.

## 5. Organizaciones de ficheros

Un fichero es colección de información persistente con nombre y metadatos. Registro agrupa campos; clave identifica o permite localizar registros. Organización lógica de registros se distingue de asignación física de bloques por sistema de archivos. Los registros pueden ser de longitud fija o variable; los primeros facilitan acceso por desplazamiento, los segundos requieren delimitadores, longitudes o índices.

| Organización | Característica | Uso |
|---|---|---|
| Secuencial | Registros recorridos en orden, normalmente físico o lógico | Procesos por lotes |
| Directa o relativa | Acceso por posición calculada o número relativo | Registros de tamaño fijo |
| Indexada | Estructura auxiliar relaciona claves con ubicaciones | Búsquedas por clave |
| Secuencial indexada | Índice con orden de clave y recorrido secuencial | Consultas por rango |
| Dispersa/hash | Hash localiza bloque/cubeta | Igualdad por clave |
| Heap/no ordenada | Inserciones al espacio disponible | Cargas rápidas, recorrido |

El acceso secuencial a n registros puede requerir O(n), incluso si el registro buscado es único. Un archivo de registros fijos de 128 bytes con cabecera de 512 bytes, índice cero, tiene registro i=20 en posición 512+20×128=3072 bytes. Con numeración desde uno, registro 20 está en 2944. El problema cambia si existen registros variables o borrados físicos.

Un índice denso contiene referencia para cada clave/registro en el modelo; disperso, referencias a bloques o grupos y requiere condiciones de orden. Los índices ocupan espacio y requieren mantenimiento cuando se modifica fichero. Un hash es buen candidato para igualdad, no para rangos ordenados. Sistemas VSAM/ISAM son ejemplos históricos de organizaciones indexadas, no sistemas de archivos genéricos.

La asignación física de archivos puede ser contigua (rápido acceso pero problema de crecimiento), enlazada (flexible pero recorrido), indexada (bloques de índices) o mediante extents (tramos contiguos). Los sistemas modernos combinan técnicas. Fragmentación interna es espacio desperdiciado dentro de unidad asignada; externa, huecos libres dispersos. Journaling registra ciertas operaciones para recuperación de consistencia, no necesariamente contenido completo ni versiones históricas.

## 6. Algoritmos y análisis de complejidad

Un algoritmo define pasos finitos, precisos y ejecutables que producen resultado para entradas del problema. Debe considerarse corrección, terminación, eficiencia y tratamiento de casos límite. Pseudocódigo describe lógica sin depender de un lenguaje; diagramas de flujo usan símbolos para inicio/fin, procesos, decisiones y entradas/salidas. Una implementación debe probarse con casos normales, límites y errores.

El análisis asintótico considera crecimiento con tamaño n. O(g(n)) es cota superior asintótica; Omega inferior y Theta ajustada. No representan segundos exactos. Mejor caso, peor y promedio son escenarios distintos. Memoria adicional mide espacio auxiliar, incluido stack de recursión cuando corresponda.

| Orden | Ejemplo |
|---|---|
| O(1) | Acceso indexado a vector |
| O(log n) | Búsqueda binaria |
| O(n) | Recorrido lineal |
| O(n log n) | Mergesort |
| O(n²) | Dos bucles completos anidados |
| O(2^n) | Enumerar subconjuntos |
| O(n!) | Enumerar permutaciones |

Dos bucles consecutivos de n pasos suman O(n); anidados de n pasos cada uno O(n²). Un bucle que duplica i desde 1 mientras i<n tiene O(log n). Un algoritmo O(n²) puede ser más rápido para n pequeño que otro con mejor orden y costosa constante; no se concluye rendimiento sin contexto.

La búsqueda lineal examina elementos hasta encontrar objetivo o terminar. Búsqueda binaria necesita datos ordenados y acceso adecuado al centro; descarta mitad por comparación. Con n=1024, se reduce a una posición tras diez particiones aproximadamente; el número de comparaciones de una implementación puede ser once en peor caso (floor(log2 n)+1). Una lista enlazada no facilita acceso central O(1).

Ejemplo de pseudocódigo de búsqueda binaria:

```
izq = 0
der = longitud(vector) - 1
mientras izq <= der:
    medio = izq + (der - izq) // 2
    si vector[medio] == objetivo: devolver medio
    si vector[medio] < objetivo: izq = medio + 1
    si no: der = medio - 1
devolver -1
```

La fórmula de medio evita desbordamiento de sumar extremos en enteros limitados. Si vector vacío, der=-1 y bucle no entra; duplicados pueden devolver cualquiera de las posiciones coincidentes.

### Ordenación

Un algoritmo estable conserva orden relativo de registros con claves iguales; in-place usa almacenamiento auxiliar restringido según definición. Ordenar por varios criterios puede hacerse de forma estable desde criterio secundario a principal. Comparaciones deben ser coherentes.

| Método | Tiempo típico/peor | Propiedades |
|---|---|---|
| Burbuja | O(n²), mejor O(n) con parada | Estable si intercambio estricto |
| Selección | O(n²) | Habitualmente no estable |
| Inserción | O(n²), mejor O(n) | Estable, útil casi ordenado |
| Mergesort | O(n log n) | Estable con mezcla adecuada; memoria auxiliar común |
| Quicksort | Medio O(n log n), peor O(n²) | Particionado; normalmente no estable |
| Heapsort | O(n log n) | Normalmente in-place, no estable |
| Counting sort | O(n+k) | Rango de claves acotado |
| Radix sort | Depende de dígitos y base | Requiere pasos estables en versión LSD |

Mergesort divide lista, ordena mitades y mezcla. Quicksort elige pivote, particiona y ordena subgrupos; pivote y distribución influyen. Heapsort construye heap y extrae elementos. Las ordenaciones por comparación tienen límite inferior general Omega(n log n) en peor caso; counting/radix aprovechan restricciones de claves.

## 7. Paradigmas algorítmicos

Divide y vencerás descompone en subproblemas y combina soluciones, como mergesort. Programación dinámica reutiliza resultados de subproblemas solapados mediante memoización o tabla; requiere estructura adecuada. Voraz elige mejor opción local y solo garantiza óptimo cuando se cumplen propiedades del problema. Backtracking explora alternativas, descarta ramas que violan restricciones; peor caso puede ser exponencial.

La recursividad resuelve sistema mediante llamadas a caso más pequeño, con caso base y avance. Sin base alcanzable puede desbordar pila. Factorial de n: f(0)=1, f(n)=n×f(n−1), tiempo O(n) y O(n) de stack en versión no optimizada. Fibonacci recursivo ingenuo repite subproblemas exponencialmente, mientras que iterativo usa O(n) tiempo y O(1) extra para valores recientes.

## 8. Formatos de información y ficheros

Formato define sintaxis y representación. Extensión ayuda a identificar pero no prueba contenido; MIME describe tipo de medio (application/json, text/csv, image/png). Cabeceras o firmas mágicas ayudan a detectar formato, pero no garantizan inocuidad. Un archivo binario no tiene por qué estar cifrado; texto puede estar comprimido o cifrado.

| Formato | Características |
|---|---|
| TXT | Texto; codificación y finales de línea importan |
| CSV/TSV | Tabular delimitado; escape comillas y delimitadores |
| JSON | Objetos, arrays, números, cadenas, booleanos, null |
| XML | Etiquetas anidadas, atributos, namespaces, esquemas |
| YAML | Serialización legible, indentación significativa |
| HTML | Estructura documentos web |
| PDF / PDF/A | Presentación fija / preservación documental |
| ODF / OOXML | Documentos ofimáticos, contenedores estructurados |
| ZIP / TAR / GZIP | Archivo y/o compresión según formato |
| Parquet | Formato columnar para análisis |

CSV según RFC 4180 permite campos entre comillas, comillas internas duplicadas y saltos de línea en campos citados; las variantes de delimitador y codificación deben documentarse. No dividir cada línea por coma sin parser. JSON estándar no admite comentarios o coma final; nombres de propiedades son cadenas. XML distingue mayúsculas/minúsculas, exige documento bien formado y puede validarse contra XSD; DTD y entidades externas deben tratarse con seguridad. YAML permite estructuras expresivas y debe cargarse con parser seguro, evitando deserialización de objetos arbitrarios no confiables. TAR agrupa archivos y normalmente no comprime por sí solo; gzip comprime un flujo, ZIP agrupa y puede comprimir miembros.

La compresión sin pérdida permite recuperar datos originales; la con pérdida sacrifica información para reducir tamaño. Cifrado protege confidencialidad, no es compresión. Una suma de comprobación verifica alteración accidental, un hash criptográfico permite comprobación con valor esperado confiable, y una firma protege integridad y autenticidad según validación. Serialización transforma estructura en representación transmisible; deserialización reconstruye, con validación y límites.

## 9. Implementación, análisis y resolución de problemas

### Almacenamiento y coste de las operaciones lineales

Un array asigna posiciones contiguas para elementos de longitud fija o referencias de longitud fija. Dada la dirección base b, tamaño de elemento s e índice i que empieza en cero, la dirección es b + i×s. Si b=1000, s=4 e i=7, dirección=1028. El acceso indexado tiene coste constante en el modelo RAM, pero buscar un valor no ordenado exige recorrer potencialmente todo el array. Insertar en posición intermedia exige desplazar elementos; borrar también, salvo que el orden pueda alterarse reemplazando elemento por el último. Un vector dinámico reserva capacidad mayor que su longitud y, cuando se agota, realoja. Con crecimiento geométrico, el coste amortizado de añadir al final puede ser O(1), aunque una inserción concreta implique copiar O(n).

Una lista simplemente enlazada almacena datos y referencia al nodo siguiente. Para eliminar el nodo que sigue a un nodo ya conocido se modifica su referencia. Encontrar dicho nodo puede costar O(n); por tanto no es correcto decir que toda eliminación en lista enlazada cuesta O(1). Una lista doble añade referencia al anterior, permite recorridos inversos y facilita extraer un nodo conocido. Una circular conecta último a primero y requiere condición de parada correcta; de otro modo un bucle que busque null nunca termina. Las referencias ocupan memoria y la dispersión de nodos puede perjudicar localidad de caché frente a un array.

Una cola FIFO admite inserción por final y extracción por comienzo. Si se implementa en array fijo, desplazar todo al extraer es costoso. Un buffer circular mantiene dos índices módulo capacidad y distingue lleno de vacío mediante contador o posición reservada. En buffer de tamaño 5, después de insertar A,B,C,D, retirar A,B e insertar E,F, la secuencia lógica es C,D,E,F aunque físicamente F ocupe posición anterior. En un productor-consumidor concurrente no basta con usar índices correctos; la actualización debe sincronizarse. Las colas de prioridad permiten extraer elemento con menor o mayor clave independientemente del orden de llegada. Un heap binario mínimo mantiene cada padre menor o igual a hijos. Para nodo i en array de base cero, hijos 2i+1, 2i+2 y padre floor((i−1)/2). Insertar sube elemento y extraer raíz baja reemplazo; ambas operaciones cuestan O(log n).

### Árboles, grafos y búsqueda

Un árbol binario no tiene por qué estar ordenado. En árbol binario de búsqueda, todas las claves del subárbol izquierdo cumplen una relación de orden con padre y las del derecho la contraria, con política explícita para duplicados. Para insertar 8,3,10,1,6,14,4,7,13, raíz 8; al buscar 7 se compara con 8, luego 3, 6 y 7. El recorrido inorden produce 1,3,4,6,7,8,10,13,14. Preorden visita raíz antes de subárboles; postorden después; por niveles usa una cola. Eliminar hoja es simple; eliminar nodo con un hijo enlaza ese hijo; con dos hijos puede sustituirse por sucesor inorden (mínimo del derecho), eliminándolo en su ubicación original. Si se insertan claves ya ordenadas en un árbol sin equilibrar, puede degenerar en lista. AVL mantiene diferencia de alturas limitada y realiza rotaciones; árboles rojo-negro mantienen reglas de color que acotan altura. Un B-tree reduce accesos a almacenamiento al agrupar claves en nodos de alta ramificación; B+ mantiene registros o sus referencias en hojas y favorece recorridos de rango.

En un grafo, matriz de adyacencia requiere O(V²) espacio y consultar si arista existe es O(1). Lista de adyacencia requiere O(V+E) y resulta adecuada para grafos dispersos. BFS visita por niveles y encuentra número mínimo de aristas entre origen y destino en grafo sin pesos; DFS explora ramas y usa pila explícita o recursión. Ambos cuestan O(V+E) con listas si se recorre todo el grafo. En grafo dirigido, un orden topológico sitúa cada vértice antes de sus dependientes y solo existe si no hay ciclos dirigidos. En planificación de tareas, un ciclo indica dependencias incompatibles. Dijkstra resuelve caminos mínimos con pesos no negativos; usarlo sin restricciones en grafo con peso negativo puede producir resultados erróneos. Bellman-Ford admite pesos negativos y puede detectar ciclos negativos alcanzables. Un árbol de expansión mínimo conecta todos vértices de grafo no dirigido conexo minimizando suma de pesos; no es necesariamente árbol de caminos mínimos desde una fuente.

Una tabla hash aplica función para convertir clave a índice o grupo. Dos claves distintas pueden colisionar; igualdad de hash no prueba igualdad de claves. Encadenamiento permite mantener varios elementos en cubeta; direccionamiento abierto busca otra posición. Búsqueda lineal, cuadrática y doble hash son formas de sondeo. En direccionamiento abierto, borrar como si la celda nunca hubiera estado ocupada puede interrumpir búsqueda de claves insertadas más adelante; se emplean marcas de borrado o reorganización apropiada. Factor de carga determina frecuencia de colisiones. Las tablas hash no suelen ofrecer orden por clave; para rangos y recorridos ordenados un árbol puede ser preferible.

### Ejercicio de análisis de algoritmos

Supongamos búsqueda binaria de 35 en [4,9,17,26,35,48,60,81]. Usando índices 0..7, punto medio 3 =26; se descartan posiciones 0..3. Nuevo intervalo 4..7, punto medio 5=48; se descartan 5..7. Nuevo intervalo 4..4: se encuentra 35. El invariante es que, si la clave existe, permanece dentro del intervalo vigente. Termina al encontrar o cuando límite inferior supera al superior. Con 1024 elementos se requieren como máximo aproximadamente 11 comparaciones en esta implementación. No aplicar búsqueda binaria sobre array no ordenado. En lista enlazada, acceder al centro no cuesta O(1), por lo que la ventaja habitual disminuye.

Considérese un doble bucle: i desde 0 hasta n−1; j desde 0 hasta i−1. Se realizan 0+1+...+(n−1)=n(n−1)/2 operaciones, Θ(n²), aunque no sean n² exactas. Si j se duplica desde 1 mientras j<n, ejecuta Θ(log n) iteraciones; anidarlo en bucle lineal da Θ(n log n). En división y conquista, mergesort divide en dos mitades y mezcla en tiempo lineal: T(n)=2T(n/2)+Θ(n), por tanto Θ(n log n). Quicksort particiona alrededor de pivote; con particiones muy desequilibradas puede llegar a Θ(n²), aunque selección aleatoria o estrategias de pivote mejoran comportamiento esperado. La estabilidad significa que registros con misma clave mantienen orden relativo; una ordenación por apellido estable después de ordenar por nombre mantiene nombres ordenados dentro de cada apellido. No confundir estabilidad con orden in situ o determinismo.

### Organización física de registros e intercambio

Un fichero puede usar registros de longitud fija, que permiten calcular directamente desplazamiento desde cabecera, o variable, que necesitan mecanismos para hallar límites y ubicación. Un registro variable puede usar separadores escapados, prefijos de longitud o tablas de desplazamiento. Un fichero secuencial ordenado facilita procesamiento por lotes y mezcla de dos listas, pero mantener orden tras inserciones puede requerir reorganización. Una organización indexada mantiene una estructura adicional que relaciona clave y ubicación; demanda espacio y actualizaciones, acelera búsquedas y rangos según índice. Acceso directo por hash favorece igualdad pero no rangos. Un índice denso tiene entrada para cada valor/registro según diseño; uno disperso indexa grupos y requiere condiciones de orden para localizar con búsqueda local. A nivel físico existen bloques y páginas: leer un byte puede requerir cargar bloque completo.

La serialización transforma estructuras en representación transmisible o persistente. El receptor debe conocer esquema o reglas de interpretación. CSV permite intercambio tabular, pero delimitador, comillas, saltos dentro de celdas, escape, formatos de fechas y codificación deben acordarse. XML estructura elementos y atributos, y puede validarse contra esquemas; JSON diferencia objetos, arrays, cadenas, números, booleanos y null, y no admite comentarios en el formato estándar. Un número de identificación como 00127 no debe serializarse como número si ceros iniciales son significativos. La validación sintáctica comprueba que se puede analizar; la semántica comprueba reglas (por ejemplo fecha final posterior a inicial), y la de negocio comprueba autorizaciones y condiciones del proceso.

En transformación de archivos, compresión sin pérdida permite recuperar exactamente original; con pérdida desecha información según criterios de calidad. ZIP puede empaquetar y comprimir archivos; tar empaqueta, y se combina con gzip u otros compresores. Una firma o hash de archivo suele dejar de coincidir tras transformación aunque datos aparente iguales. Para intercambio fiable se especifica versión, Unicode, campos obligatorios, unidades, tamaño máximo, control de errores y política de compatibilidad. Un lector no debe confiar en longitudes o rutas de archivos recibidos; valida antes de procesar y evita extracción que escriba fuera del destino autorizado.

### Recursión, corrección y casos límite

Un procedimiento recursivo necesita caso base y una transformación que acerque al caso base. Factorial de n se define para entero no negativo como n×factorial(n−1), con factorial(0)=1. Si no se valida que n sea no negativo, se puede provocar una recursión que no termina de forma útil. El número de llamadas es lineal en n y la pila puede requerir O(n) memoria. Un bucle equivalente puede mantener acumulador y usar espacio auxiliar constante. La recursión resulta natural cuando la estructura del problema es recursiva (árboles, exploración de subproblemas). La optimización de llamada en cola no está garantizada por todos los lenguajes y compiladores.

En programación dinámica se identifican estados, recurrencia, base y orden de cálculo. La secuencia de Fibonacci por recursión ingenua recalcula subproblemas; memoización guarda resultados ya calculados y tabulación construye desde casos base. Ambas reducen el crecimiento temporal a lineal para ese problema; almacenar solo dos valores previos reduce espacio auxiliar. Una estrategia voraz decide la mejor opción local y no es válida automáticamente: con monedas de 1, 3 y 4 unidades, para formar 6 elige 4+1+1 (tres monedas), mientras 3+3 usa dos. Una demostración de corrección debe justificar por qué elecciones locales conducen al óptimo global.

Las pruebas de algoritmos incluyen entradas vacías, un único elemento, duplicados, valores máximos y mínimos, entradas ya ordenadas o inversas, índices fuera de rango y tipos inesperados. La invariancia de un bucle describe propiedad que se mantiene antes y después de cada iteración; junto con inicialización y terminación ayuda a demostrar corrección. Para ordenar, no basta comprobar orden no decreciente: la salida también debe ser permutación de entrada, con todos los elementos y multiplicidades. Verificar rendimiento con tiempos medidos complementa análisis asintótico, pero no demuestra complejidad por sí solo ni corrección para todas las entradas.

## 10. Diseño de algoritmos y estructuras: trazas, complejidad y persistencia

### Especificación, invariantes y pseudocódigo

Un algoritmo parte de un problema definido mediante entradas válidas, resultado esperado y restricciones. Corrección parcial significa que si termina satisface postcondición; corrección total requiere además terminación. Un invariante de bucle formula propiedad verdadera al inicializar, preservada en cada iteración y útil al terminar. Para buscar máximo en array no vacío, iniciar max=A[0] y i=1. Invariante: antes de iteración i, max es máximo de posiciones 0 a i−1. Comparar max con A[i] y actualizar si mayor mantiene propiedad; al llegar i=n se ha procesado todo. El caso vacío exige contrato de error o valor especial; devolver 0 sería incorrecto si todos valores negativos. Complejidad temporal Θ(n), espacio adicional Θ(1), sin contar entrada. Si se necesita además índice de primer máximo, actualizar solo con estrictamente mayor; con mayor o igual conserva último. Una especificación clara evita fallos difíciles de detectar.

Ejemplo de ordenación por inserción, en pseudocódigo:

```
para i desde 1 hasta n-1:
    clave = A[i]
    j = i-1
    mientras j >= 0 y A[j] > clave:
        A[j+1] = A[j]
        j = j-1
    A[j+1] = clave
```

Para [7,3,5,3], primera iteración desplaza 7 y obtiene [3,7,5,3]; segunda desplaza 7 y deja [3,5,7,3]; tercera desplaza 7 y 5, no el 3 previo, dejando [3,3,5,7]. Es estable con condición estricta >. Mejor caso ya ordenado Θ(n), peor inverso Θ(n²), espacio adicional constante. Selección busca mínimo de sufijo y lo intercambia; hace Θ(n²) comparaciones incluso ordenado, y normalmente no es estable. Burbuja intercambia vecinos fuera de orden, puede detectar ausencia de cambios y terminar; sin salida temprana siempre cuadrática. Merge sort combina secuencias ordenadas mediante dos punteros; para arrays utiliza espacio auxiliar típico Θ(n) y ofrece Θ(n log n) en peor caso. Quicksort reorganiza alrededor de pivote, usa recursión y puede degenerar Θ(n²); elegir pivote aleatorio reduce probabilidad bajo supuestos. Heapsort construye heap y extrae extremos, peor Θ(n log n) y normalmente no estable. Ordenación externa usa generación de tramos ordenados en memoria, escritura y mezcla de tramos en disco; minimizar pasadas de E/S importa más que comparaciones de CPU en grandes ficheros.

### Coste amortizado y elección de estructuras

Para un array dinámico de capacidad inicial 1 que duplica cuando está lleno, insertar n elementos ocasiona copias en capacidades 1,2,4,8,... cuya suma es menor que 2n. Por tanto n inserciones requieren Θ(n) trabajo total y coste amortizado Θ(1) por inserción. Esto no es coste esperado probabilístico: se distribuye coste caro entre secuencia de operaciones. Una tabla hash con buen reparto y factor de carga controlado ofrece búsquedas esperadas cercanas a O(1), pero en peor caso todas claves colisionan y coste O(n) sin mecanismos adicionales. La función hash criptográfica y función de tabla tienen objetivos distintos: distribución y rapidez en tabla, resistencia a ataques en criptografía. En hash abierto con sondeo, si capacidad m=7 y hash(k)=k mod 7, claves 8,15,22 colisionan en posición 1 y sondeo lineal las ubica en 1,2,3. Buscar 22 empieza en 1 y continúa. Si se elimina 15 marcando celda 2 como nunca usada, búsqueda puede terminar prematuramente; marca de borrado conserva cadena. Evitar factor de carga alto y considerar rehash.

Árbol AVL mantiene factor de equilibrio entre −1 y 1 en cada nodo; inserciones pueden exigir rotaciones. Para insertar 30,20,10 se produce desbalance izquierda-izquierda y rotación a derecha sobre 30: raíz 20, hijos 10 y 30. Para 30,10,20 se requiere rotación izquierda sobre 10 y derecha sobre 30. Rotación conserva recorrido inorden y orden de claves. B-tree de almacenamiento agrupa claves y punteros en páginas; mayor branching factor reduce nivel y accesos. En B+ todas referencias a registros se concentran en hojas, habitualmente enlazadas; recorrer rango puede localizar primera hoja mediante árbol y avanzar. Un índice ordenado por clave compuesta aprovecha orden lexicográfico; buscar componente segundo sin fijar primero puede ser menos eficiente según motor. Trie almacena símbolos en caminos y facilita búsqueda de prefijos, como autocompletar rutas o palabras; coste asociado a longitud de clave, con coste de memoria por nodos. Una prioridad puede representarse con heap, pero buscar arbitrariamente elemento no es eficiente sin índice adicional. Una cola no es lista ordenada por valor; FIFO se basa en orden de llegada.

En grafos, BFS con cola registra visitados para evitar ciclos. Para grafo no dirigido con aristas A-B, A-C, B-D, C-E, D-E, iniciando A se visitan A, B y C, luego D y E (orden dentro de nivel depende de lista de vecinos). Distancia en número de saltos desde A a E =2. Si A-C tiene peso 20 y A-B, B-D, D-E pesan 1, B-D-E tiene coste 3 aunque más aristas, y BFS no garantiza mínimo ponderado. Dijkstra con pesos no negativos mantiene distancias tentativas y extrae mínimo; al relajar arista u-v, si dist[u]+w<dist[v], actualiza dist[v] y predecesor. Con heap y listas suele tener coste O((V+E)log V). DFS puede detectar ciclos con colores en grafos dirigidos (no visitado, en pila, finalizado); una arista hacia nodo en recorrido activo indica ciclo. Orden topológico sirve para dependencias de compilación o tareas; si hay ciclo no existe orden válido. Los algoritmos de caminos dependen de costes; árbol de expansión mínimo de Kruskal/Prim minimiza total de conexiones en grafo no dirigido, no latencia desde origen.

### Ficheros y representación portable

Un fichero binario tiene bytes según estructura definida: cabecera puede incluir identificador mágico, versión, número de registros, longitudes y offsets. Para registros fijos de 40 bytes tras cabecera de 128 B, registro índice 18 (base cero) comienza en 128+18×40=848. Si registro es variable, se necesita índice de desplazamiento o sumas de tamaños. El acceso a disco se realiza por bloques/páginas; leer un registro de 40 bytes no implica 40 bytes de E/S física. En archivos secuenciales ordenados, dos ficheros ordenados se pueden mezclar linealmente comparando claves. Un fichero indexado por clave permite buscar registro sin recorrer todo, pero índice debe actualizarse cuando se cambia clave o posición. Una organización hash distribuye claves entre cubetas y requiere gestión de colisiones/bloques de desbordamiento. En aplicaciones de grandes volúmenes, formatos columnares como Parquet almacenan columnas y metadatos que permiten seleccionar subconjuntos, frente a formatos orientados a filas, adecuados para intercambio de registros. No son bases de datos completas ni sustituyen transacciones.

JSON y XML intercambian estructuras, CSV presenta filas y delimitadores. Ejemplo CSV con campo de nombre que contiene coma: delimitar entre comillas conforme al dialecto elegido y escapar comillas según regla. Fecha "03/04/2026" es ambigua entre localidades; usar representación acordada, como ISO 8601, y zona horaria cuando proceda. Una clave "000123" debe mantener tipo cadena si ceros forman identidad. El esquema define tipos, campos requeridos y restricciones; la aplicación valida contenido, tamaño, profundidad de anidación, rangos y relaciones de negocio. En JSON no hay tipo de fecha nativo en formato base; se acuerda representación. XML permite espacios de nombres, XSD define tipos y estructuras y XPath localiza nodos; un documento bien formado cumple reglas sintácticas pero puede no satisfacer esquema. No confiar en extensión: verificar tipo y formato permitido, evitar expansión de entidades externas y rutas de extracción no autorizadas al procesar documentos recibidos. Una firma o checksum depende de bytes o transformación definida; convertir codificación, normalizar saltos de línea o reordenar JSON puede alterar huella. Para intercambio durable se versiona esquema y se planifican migraciones compatibles.

### Ejercicio de almacenamiento externo y análisis de tamaño

Una organización recibe dos archivos de incidencias ordenados por identificador, uno de 100.000 registros y otro de 150.000. Es posible combinarlos en una sola pasada usando dos punteros: comparar las claves actuales, emitir de menor y avanzar únicamente su puntero; cuando un archivo se agota, copiar resto del otro. Para n y m registros se realizan como máximo n+m−1 comparaciones durante mezcla y se escribe n+m veces si no hay deduplicación. El espacio auxiliar puede limitarse a buffers de lectura y escritura, sin cargar los 250.000 registros completos. Si la clave coincide, el requisito de negocio determina conservar ambos movimientos, quedarse con versión más nueva o fusionar campos; no borrar duplicados por igualdad de identificador sin conocer semántica. Si los archivos no están ordenados, primero se ordenan o se usa una estructura alternativa adecuada. Una mezcla externa aprovecha E/S secuencial; realizar búsqueda lineal de segundo archivo por cada registro del primero sería potencialmente Θ(nm), inviable a gran escala.

Si cada registro mide 256 B, 250.000 registros ocupan 64.000.000 B, unos 61,04 MiB, sin cabeceras. Un índice con entrada de 24 B por registro ocupa 6.000.000 B más estructuras, espacio y páginas adicionales. Crear índice acelera búsquedas futuras pero tiene coste de construcción, almacenamiento y actualizaciones. Si las búsquedas se realizan una sola vez, puede ser más barato recorrer datos; si son frecuentes por identificador, índice ordenado o hash según consulta compensa. Para distintos criterios, uno compuesto puede servir a ciertos filtros pero no sustituir todos índices. En práctica se miden tiempos y E/S con datos representativos, no solo complejidad asintótica. El archivo debe tener versión, longitudes y codificación conocidas; usar bloques de lectura y verificar registros incompletos, claves inválidas y errores de escritura. Para preservar integridad de origen, generar nuevo archivo temporal, validar cantidad/controles y sustituir destino mediante operación segura cuando proceda, con copia de seguridad y plan de recuperación. Si se transforman registros firmados, no asumir que la firma de origen sigue verificando sobre nuevos bytes.

## 11. Autoevaluación

1. ¿Acceder a elemento 500 de lista simple cuesta siempre O(1)? No, localizarlo generalmente O(n).
2. ¿Qué estructura usa BFS? Cola.
3. ¿Qué recorrido de BST produce claves ordenadas? Inorden.
4. ¿Qué diferencia hay entre pila y cola? LIFO y FIFO.
5. ¿Qué coste tiene recorrer matriz n×n? O(n²).
6. ¿Quicksort siempre tiene O(n log n)? No, peor caso O(n²).
7. ¿Qué índice favorece búsquedas por rango? B/B+ u otra estructura ordenada.
8. ¿La extensión .pdf garantiza formato y seguridad? No.
9. ¿Un CSV con comas dentro de campo necesita parser adecuado? Sí.
10. ¿Cómo se calcula dirección de registro fijo? Cabecera + índice base cero × tamaño, si la organización lo permite.

## Ampliación técnica y conceptual

Los siguientes apartados son una selección adaptada de material con autorización expresa de distribución (licencia MIT). Complementan el desarrollo anterior; no sustituyen las fuentes oficiales del tema.

**Fuente de los apartados siguientes:** [Gabrilov / tai, b2_3](https://github.com/gabrilov/tai/blob/main/md/b2_3.md), Copyright (c) 2026 Gabrilov, licencia MIT. Adaptación y selección para esta edición.

### Especificación de TAD: sintaxis y semántica

**Clasificación de las operaciones en la especificación**

Para estructurar correctamente la semántica, es fundamental clasificar las operaciones según su efecto sobre el TAD. Esta clasificación suele ser objeto de preguntas teóricas en el examen:

| Tipo de Operación | Descripción | Ejemplos (TAD Pila) |
| --- | --- | --- |
| **Constructoras (Generadoras)** | Crean nuevos ejemplares del tipo. Algunas son "primitivas" (crean desde cero) y otras añaden información. | `crearPila`, `apilar` |
| **Modificadoras (Transformadoras)** | Alteran el estado de un objeto existente. En enfoques puramente funcionales, devuelven una nueva instancia modificada. | `desapilar`, `limpiar` |
| **Observadoras (Analizadoras)** | Consultan el estado del objeto sin modificarlo. Devuelven valores de tipos básicos o auxiliares. | `cima`, `esVacía`, `altura` |
| **Destructoras** | Liberan los recursos asociados al objeto (típico en lenguajes como C++). | `destruir`, `liberar` |
| **Iteradores** | Permiten recorrer secuencialmente los elementos de una colección sin revelar su estructura interna. | `iniciarIterador`, `siguiente` |

### Algoritmos eficientes: KMP, Boyer-Moore y Rabin-Karp

**Algoritmo Boyer-Moore (BM)**

El algoritmo de Boyer-Moore es considerado uno de los más rápidos en la práctica y es el estándar en muchos sistemas. Introduce un cambio de paradigma: **compara el patrón con el texto de derecha a izquierda** (del final al principio del patrón).
- **Estrategias de Desplazamiento**:
    Utiliza dos heurísticas para maximizar el salto cuando ocurre un fallo:
    1.  **Regla del Carácter Incorrecto (Bad Character)**: Si se encuentra una discrepancia con un carácter del texto que **no existe** en el patrón, el patrón completo se puede deslizar más allá de esa posición, saltando m caracteres de golpe. Si el carácter existe, se alinea la ocurrencia más a la derecha del carácter en el patrón con el del texto.
    2.  **Regla del Sufijo Bueno**: Utiliza la estructura repetitiva dentro del patrón (similar a KMP pero aplicada desde el final).
- **Eficiencia**:
- **Mejor Caso**: Es **O(n/m)**. Cuanto más largo es el patrón, más rápido es el algoritmo porque los saltos son mayores.
- **Peor Caso**: Teóricamente puede ser O(n · m) si no se implementan ambas reglas, aunque en variantes optimizadas es lineal.
- **Variantes**:
- **Boyer-Moore-Horspool (BMH)**: Una simplificación popular que solo usa la regla del carácter incorrecto. Es muy rápida en la práctica y fácil de implementar.
- **Boyer-Moore-Sunday (BMS)**: Mira el carácter situado después de la posición actual del patrón para decidir el salto.

### Algoritmos de procesamiento de cadenas

**Autómatas finitos para reconocimiento de patrones**

Los autómatas finitos constituyen una abstracción matemática fundamental para el modelado y reconocimiento de lenguajes y patrones. En el contexto de la búsqueda de texto, un autómata funciona como una máquina que procesa una cadena de entrada (el texto) carácter por carácter, cambiando de estado según una función de transición predefinida. Si la máquina alcanza un estado designado como "final" o de "aceptación", se concluye que el patrón ha sido reconocido.

Esta técnica es la base tecnológica de las implementaciones de expresiones regulares en lenguajes de programación modernos y herramientas léxicas como `lex` o `flex`.

### Formatos de datos estructurados

**JSON: sintaxis, tipos de datos y casos de uso**

El formato **JSON** (JavaScript Object Notation) se ha consolidado como el estándar de facto para el intercambio de datos en la web moderna, desplazando a XML en la mayoría de las arquitecturas de servicios debido a su ligereza y simplicidad. Aunque deriva de la sintaxis de objetos de JavaScript, es un formato de texto independiente del lenguaje, soportado nativamente por la inmensa mayoría de los entornos de programación actuales.

Para el opositor, es fundamental dominar no solo su definición, sino las reglas estrictas de su sintaxis (frecuente objeto de preguntas de corrección de código) y sus limitaciones respecto a otros formatos como YAML o XML.

**Formatos binarios estructurados: Protocol Buffers y MessagePack**

En el contexto de los sistemas distribuidos y el intercambio de datos, los formatos de texto como JSON y XML han sido tradicionalmente dominantes por su legibilidad humana. Sin embargo, en escenarios de alto rendimiento, microservicios o ancho de banda limitado, su "verbosidad" (repetición de etiquetas, codificación de números como texto) introduce una sobrecarga inaceptable.

Aquí entran en juego los **formatos binarios estructurados**. Estos formatos representan la información aproximándose más a cómo se dispone en la memoria de un ordenador, eliminando la necesidad de costosos parsing de texto y reduciendo drásticamente el tamaño del mensaje.

Analizaremos los dos exponentes más relevantes para el examen: **Protocol Buffers** (enfoque basado en esquema) y **MessagePack** (enfoque autodescriptivo).

### JSON: sintaxis, tipos de datos y casos de uso

**Casos de uso principales**

El diseño de JSON prioriza la eficiencia en la transmisión y el análisis por máquina, lo que define sus usos principales:

1.  **APIs Web y Servicios REST**: Es el formato estándar para el cuerpo de las peticiones y respuestas en arquitecturas RESTful debido a su bajo peso (menor consumo de ancho de banda que XML) y fácil procesamiento.
2.  **Intercambio Cliente-Servidor**: Las aplicaciones web (especialmente las SPA y móviles) utilizan JSON para recibir datos del servidor y renderizarlos, aprovechando la función nativa `JSON.parse()` de JavaScript.
3.  **Bases de Datos NoSQL**: Sistemas como MongoDB o Amazon DocumentDB utilizan formatos derivados de JSON (como BSON) o almacenan documentos JSON directamente, permitiendo esquemas flexibles y semiestructurados.
4.  **Configuración de Sistemas**: Aunque YAML es más legible para humanos, muchas herramientas (como `package.json` en Node.js) utilizan JSON para archivos de configuración debido a su universalidad y falta de ambigüedad.

### YAML: características y aplicaciones

**Aplicaciones y Casos de Uso**

Debido a su legibilidad y soporte de estructuras complejas, YAML se ha convertido en el estándar de facto en varios dominios de la administración de sistemas y el desarrollo moderno:

1.  **Archivos de Configuración**:
- Es el uso más extendido debido a la facilidad para editar a mano y añadir comentarios explicativos.
- Ejemplos: Configuración de aplicaciones, linters, y herramientas de desarrollo.

2.  **Infraestructura como Código (IaC)**:
- **AWS CloudFormation**: Utiliza plantillas YAML (o JSON) para aprovisionar recursos en la nube de forma automatizada.
- **Ansible**: Sus playbooks para la automatización de tareas y gestión de configuración están escritos en YAML.
- **Kubernetes**: Los manifiestos para despliegue de pods, servicios y despliegues se definen en YAML.

3.  **Pipelines de CI/CD (Integración y Despliegue Continuo)**:
- Herramientas como GitLab CI/CD definen los pasos de construcción, testeo y despliegue mediante un archivo `.gitlab-ci.yml`.
- GitHub Actions y Azure DevOps pipelines también utilizan este formato.

4.  **Intercambio de datos y persistencia de objetos**:
- Se utiliza para serializar objetos y estados de aplicaciones debido a su capacidad para representar grafos de objetos mediante anclas y referencias.
- Uso en registros (logs) estructurados o auditoría de datos.

5.  **Metadatos y Cabeceras**:
- Muy común en generadores de sitios estáticos (como Jekyll o Hugo) para definir metadatos en la cabecera de archivos Markdown (conocido como Front Matter).
- Proyectos científicos como iSamples utilizan esquemas YAML para documentar muestras materiales de múltiples dominios.

### Algoritmos de compresión: Huffman, LZW y deflate

**LZW (Lempel-Ziv-Welch)**

El algoritmo LZW es un método **basado en diccionario** (dictionary-based), publicado por Terry Welch en 1984 como una mejora de los algoritmos LZ78 de Abraham Lempel y Jacob Ziv.
- **Funcionamiento:** A diferencia de Huffman, no analiza frecuencias estadísticas. En su lugar, construye dinámicamente un diccionario de cadenas de datos que aparecen repetidamente en el flujo de entrada. Reemplaza estas secuencias repetidas con un único código de referencia al diccionario.
- **Características:**
- No requiere almacenar el diccionario en el archivo comprimido; el descodificador puede reconstruirlo sobre la marcha mientras lee los datos.
- Es muy eficaz para datos con patrones repetitivos claros, como gráficos con áreas de color sólido o texto.
- **Uso:** Es el algoritmo central del formato de imagen **GIF** y se utiliza opcionalmente en formatos **TIFF** y **PDF**.

### Formatos de archivo comprimido: ZIP, RAR, TAR y 7z

**RAR (Roshal Archive)**

Es un formato propietario desarrollado por Eugene Roshal, conocido por su alta eficiencia en la compresión, especialmente en modo "sólido".
- **Identificación:**
- Versiones antiguas (RAR4): Comienzan con `R a r ! 1A 07 00`.
- Versiones modernas (RAR5): Comienzan con `R a r ! 1A 07 01 00`.
- **Características Técnicas:**
- **Compresión Sólida:** Trata múltiples archivos como un flujo de datos continuo. Esto mejora significativamente la tasa de compresión cuando se archivan muchos archivos pequeños o similares, ya que el diccionario de compresión se comparte entre ellos.
- **Soporte:** Herramientas de código abierto como 7-Zip soportan la descompresión de RAR, pero la creación de archivos RAR suele requerir software propietario debido a restricciones de licencia.

### Formatos ejecutables y de sistema

Este epígrafe marca la transición conceptual desde los ficheros que contienen datos (pasivos) hacia los ficheros que realizan acciones (activos). Un fichero ejecutable no es una simple secuencia de información, sino un contenedor complejo que alberga instrucciones de código máquina específicas para una arquitectura de CPU, junto con los mapas de memoria y recursos necesarios para que el Sistema Operativo pueda cargar el programa en la memoria RAM (proceso de loading) e iniciar su ejecución. El estudio de estos formatos es esencial para comprender la interoperabilidad (o la falta de ella) entre distintos sistemas operativos: un binario compilado para Windows no funciona nativamente en Linux no solo por las instrucciones del procesador, sino porque la estructura interna del fichero que le dice al sistema "cómo arrancar" es incompatible.

El bloque analiza la jerarquía del software en tres niveles de abstracción: el programa principal, las partes compartidas que utiliza y el envoltorio necesario para su distribución. La siguiente tabla sintetiza estos tres componentes que se desarrollarán en los subapartados:

| Componente de Software | Función en el Sistema | Estándar por Sistema Operativo |
| --- | --- | --- |
| **Fichero Ejecutable** (5.7.1) | **Punto de Entrada.** Contiene el código principal y define el punto de inicio (entry point) del proceso. Gestiona la memoria inicial del programa. | **Windows:** PE (Portable Executable, .exe) <br> **Linux/Unix:** ELF (Executable and Linkable Format) <br> **macOS:** Mach-O |
| **Biblioteca Dinámica** (5.7.2) | **Modularidad.** Código compilado que no se ejecuta por sí solo, sino que es invocado por un ejecutable. Permite compartir funciones comunes entre varios programas para ahorrar memoria RAM. | **Windows:** DLL (Dynamic Link Library) <br> **Linux:** .so (Shared Object) <br> **macOS:** .dylib |
| **Paquete de Distribución** (5.7.3) | **Despliegue.** Un archivo "contenedor" que agrupa executables, bibliotecas, configuración y metadatos de dependencias para facilitar la instalación y desinstalación limpia. | **Debian/Ubuntu:** DEB <br> **RedHat/Suse:** RPM <br><br> **Windows:** MSI / APPX |

A través de este apartado se profundizará en conceptos críticos de la ingeniería de sistemas, como el **enlazado dinámico** (dynamic linking), que permite actualizar una biblioteca sin recompilar el programa que la usa, y la gestión de dependencias, que resuelven los gestores de paquetes para evitar conflictos entre versiones de librerías.

### Bibliotecas dinámicas: DLL, SO y DYLIB

**macOS: DYLIB**

En el sistema operativo macOS (y derivados como iOS), las bibliotecas dinámicas utilizan el formato **Mach-O** y suelen tener la extensión `.dylib`.
- **Estructura:** Al igual que los ejecutables Mach-O, utilizan una cabecera seguida de comandos de carga.
- **Comandos de Carga:** Utilizan comandos específicos como `LC_LOAD_DYLIB` para indicar al cargador del kernel qué bibliotecas deben cargarse en memoria para satisfacer las dependencias del ejecutable.
- **Fat Binaries:** Las `.dylib` pueden ser "Fat Binaries" (o binarios universales), conteniendo código para múltiples arquitecturas (ej. Intel y Apple Silicon) en un solo archivo, facilitando la distribución.

### Formatos de paquetes: DEB, RPM e instaladores

**Instaladores y Archivos Autoextraíbles (SFX)**

Fuera de los gestores de paquetes nativos, el software puede distribuirse mediante ejecutables que contienen tanto el código del instalador como los datos comprimidos.
- **Módulos SFX (Self-Extracting):** Son archivos comprimidos (como ZIP o 7z) concatenados con un pequeño módulo ejecutable (stub). Al ejecutarse, el módulo descomprime el contenido automáticamente sin necesitar software adicional.
- Ejemplo: Un archivo 7z puede convertirse en un ejecutable (`.exe` en Windows o binario en Linux) añadiendo un módulo SFX (`7zS.sfx`) al principio del archivo.
- **Instaladores Scriptados:**
- **Windows:** Herramientas como **NSIS** (Nullsoft Scriptable Install System) generan un único `.exe` que gestiona la interfaz de instalación, el registro de Windows y la extracción de archivos.
- **Linux (Shell Scripts):** Es común distribuir software genérico (drivers, juegos) como un script de shell (`.sh` o `.run`) que lleva adherido un bloque de datos binarios comprimidos. El script extrae los datos y ejecuta el instalador.

### Extensiones de fichero y tipos MIME

**Tabla de Correspondencias Comunes**

Aunque no existe una relación biunívoca estricta, las extensiones suelen mapearse a tipos MIME específicos en la configuración de servidores web (como Apache o Nginx) y navegadores.

| Formato | Extensión Típica | Tipo MIME (IANA/Estándar) |
| --- | --- | --- |
| **Texto Plano** | `.txt` | `text/plain` |
| **HTML** | `.html`, `.htm` | `text/html` |
| **JPEG Imagen** | `.jpg`, `.jpeg` | `image/jpeg` |
| **Portable Document Format** | `.pdf` | `application/pdf` |
| **JSON** | `.json` | `application/json` |
| **Binario Genérico** | `.bin`, `.exe` | `application/octet-stream` |
| **Formulario Web (Upload)** | N/A | `multipart/form-data` |
| **Android Package** | `.apk` | `application/vnd.android.package-archive` |
| **OpenDocument Spreadsheet** | `.ods` | `application/vnd.oasis.opendocument.spreadsheet` |

**Fuentes:** [NIST, Dictionary of Algorithms and Data Structures](https://xlinux.nist.gov/dads/); [Python, estructuras de datos](https://docs.python.org/3/tutorial/datastructures.html); [IETF, JSON RFC 8259](https://www.rfc-editor.org/rfc/rfc8259); [IETF, CSV RFC 4180](https://www.rfc-editor.org/rfc/rfc4180); [W3C, XML](https://www.w3.org/TR/xml/).
