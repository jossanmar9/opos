# Preguntas desarrollo

[Practica online con 402 preguntas abiertas](../entrenament/index.html)[PDF](../descargues.md).

Redacta la respuesta antes de consultar los criterios orientativos. Amplíalos con la teoría.

## Tema 1. Componentes básicos de un ordenador personal

[Teoría](../temes/01.md)

### 1. Explica la jerarquía de memoria.

??? success "Respuesta orientativa"
    Registros, caché, RAM y almacenamiento persistente: diferencias de velocidad, capacidad y volatilidad.

### 2. ¿Cómo seleccionarías componentes compatibles?

??? success "Respuesta orientativa"
    Comprobar socket, chipset, RAM, interfaces, alimentación, refrigeración y necesidades del servicio.


## Tema 2. Sistemas operativos Windows

[Teoría](../temes/02.md)

### 3. Explica la gestión de cuentas y permisos.

??? success "Respuesta orientativa"
    Distinguir cuentas locales y dominio, grupos, autenticación, autorización, UAC y permisos NTFS/SMB.

### 4. Diagnostica una carpeta inaccesible.

??? success "Respuesta orientativa"
    Verificar conectividad, ruta, identidad, grupos y permisos efectivos de compartición y NTFS.


## Tema 3. Redes informáticas básicas

[Teoría](../temes/03.md)

### 5. Describe el diagnóstico de conectividad.

??? success "Respuesta orientativa"
    Comprobar enlace, IP, máscara, puerta de enlace, DNS y servicio
    delimitar el alcance.

### 6. Compara TCP y UDP.

??? success "Respuesta orientativa"
    TCP ofrece transporte fiable i ordenado
    UDP no garantiza entrega ni orden y tiene menos sobrecarga.


## Tema 4. Instalación y mantenimiento de equipos

[Teoría](../temes/04.md)

### 7. Describe la instalación de un equipo.

??? success "Respuesta orientativa"
    Inventario, compatibilidad, copia, montaje seguro, firme software, instalación, diverso, actualizaciones y validación.

### 8. Diagnostica reinicios bajo carga.

??? success "Respuesta orientativa"
    Revisar temperaturas, refrigeración, alimentación, memoria y registros
    probar cambios controlados.


## Tema 5. Ofimática y herramientas de productividad

[Teoría](../temes/05.md)

### 9. Explica referencias de hoja de cálculo.

??? success "Respuesta orientativa"
    Relativas cambian al copiar, absolutas fijan fila y columna, mixtas fijan una de las dos.

### 10. Describe buenas prácticas de colaboración.

??? success "Respuesta orientativa"
    Permisos mínimos, versiones, revisión, compartición autorizada y protección de datos.


## Tema 6. Soporte técnico al usuario

[Teoría](../temes/06.md)

### 11. Describe el ciclo tique.

??? success "Respuesta orientativa"
    Recepción, registro, clasificación, prioridad, diagnóstico, resolución o escalado, validación y cierre.

### 12. ¿Cómo manejas una incidencia masiva?

??? success "Respuesta orientativa"
    Delimitar impacto, agrupar tickets, escalar, informar y documentar la recuperación.


## Tema 7. Copias de seguridad y recuperación de la información

[Teoría](../temes/07.md)

### 13. Compara completa, incremental y diferencial.

??? success "Respuesta orientativa"
    Explicar alcance, espacio, tiempo de copia y dependencias de restauración.

### 14. Diseña una estrategia de copias.

??? success "Respuesta orientativa"
    Definir RPO/RTO, alcance, regla 3-2-1, retención, protección y pruebas de restauración.


## Tema 8. Fundamentos de programación

[Teoría](../temes/08.md)

### 15. Explica las características de un algoritmo.

??? success "Respuesta orientativa"
    Pasos definidos, finitud, entradas, proceso, salidas y corrección.

### 16. Diseña un algoritmo para calcular espacio libre.

??? success "Respuesta orientativa"
    Leer capacidad y uso, validar valores, restar y calcular porcentaje si la capacidad es positiva.


## Tema 9. Estructuras de control

[Teoría](../temes/09.md)

### 17. Comparar for y while.

??? success "Respuesta orientativa"
    For recorre elementos o rangos
    while repite mientras una condición es cierta
    controlar terminación.

### 18. Describe un algoritmo que cuenta incidencias urgentes.

??? success "Respuesta orientativa"
    Inicializar contador, recorrer incidencias, incrementar si cumple condición y mostrar resultado.


## Tema 10. Programación orientada a objetos

[Teoría](../temes/10.md)

### 19. Explica los cuatro principios de POO.

??? success "Respuesta orientativa"
    Abstracción, encapsulación, herencia y polimorfismo con ejemplos.

### 20. Modela una incidencia.

??? success "Respuesta orientativa"
    Clase con identificador, estado y prioridad
    métodos para asignar, actualizar y cerrar.


## Tema 11. Bases de datos básicas

[Teoría](../temes/11.md)

### 21. Explica llaves y relaciones.

??? success "Respuesta orientativa"
    Primaria, candidata, foránea
    relaciones 1:1, 1:N y N:M con ejemplos.

### 22. Explica normalización.

??? success "Respuesta orientativa"
    Reducir redundancia y anomalías a través de dependencias y formas normales.


## Tema 12. Lenguaje SQL básico

[Teoría](../temes/12.md)

### 23. Explica las cuatro operaciones CRUD.

??? success "Respuesta orientativa"
    INSERT, SELECT, UPDATE y DELETE con ejemplos y precauciones.

### 24. ¿Cómo obtendrías un recuento por departamento?

??? success "Respuesta orientativa"
    SELECT departamento, COUNT(*) FROM equipos GROUP BY departamento
    adaptar campos al esquema.


## Tema 13. Lenguajes de marcas y desarrollo web básico

[Teoría](../temes/13.md)

### 25. Explica HTML y CSS.

??? success "Respuesta orientativa"
    Estructura semántica, elementos, atributos, selectores, cascada y modelo de caja.

### 26. Describe publicación web.

??? success "Respuesta orientativa"
    Preparar archivos, desarrollar en el servidor, comprobar rutas, HTTP, accesibilidad y seguridad.


## Tema 14. Desarrollo de aplicaciones sencillas

[Teoría](../temes/14.md)

### 27. Describe el ciclo de vida.

??? success "Respuesta orientativa"
    Requisitos, planificación, diseño, implementación, pruebas, despliegue y mantenimiento.

### 28. Diseña pruebas para un umbral del 90%.

??? success "Respuesta orientativa"
    Probar valores inferiores, iguales y superiores, entradas no válidas y resultado esperado.


## Tema 15. Principios básicos de seguridad de la información

[Teoría](../temes/15.md)

### 29. Explica la tríada CIA.

??? success "Respuesta orientativa"
    Confidencialidad, integridad y disponibilidad con controles y ejemplos.

### 30. Describe respuesta ante malware.

??? success "Respuesta orientativa"
    Comunicar, contener según procedimiento, preservar evidencias, recuperar y revisar.


## Tema 16. Protección de datos personales

[Teoría](../temes/16.md)

### 31. Explica principios y bases jurídicas.

??? success "Respuesta orientativa"
    Artículo 5 y seis bases del artículo 6
    destacar obligación legal y misión pública.

### 32. Describe gestión de una violación.

??? success "Respuesta orientativa"
    Comunicar internamente, documentar, valorar riesgo
    notificación a autoridad y afectados cuando proceda.


## Tema 17. Introducción al Esquema Nacional de Seguridad (ENS)

[Teoría](../temes/17.md)

### 33. Explica los siete principios ENS.

??? success "Respuesta orientativa"
    Proceso integral, riesgos, prevención/detección/responsta/conservación, líneas de defensa, vigilancia, reevaluación y responsabilidades.

### 34. Explica dimensiones y categorías.

??? success "Respuesta orientativa"
    D-A-I-C-T
    nivel máximo determina categoría
    medidas según anexo II .


## Tema 18. La Red SARA y la Administración electrónica

[Teoría](../temes/18.md)

### 35. Explica SARA e interoperabilidad.

??? success "Respuesta orientativa"
    Conectividad entre administraciones, dimensiones organizativa, semántica y técnica, autorización y seguridad.

### 36. Diferencia PID, SIR, DIR3, Cl@ve y @firma.

??? success "Respuesta orientativa"
    Intermediación de datos, registros, identificadores de unidades, identificación ciudadana y validación de firmas.


