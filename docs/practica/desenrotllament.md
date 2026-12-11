# Preguntes de desenrotllament

Redacta la resposta abans de consultar els criteris orientatius. Amplia'ls amb la teoria.

## Tema 1. Maquinari

[Teoria](../temes/01.md)

### 1. Explica la jerarquia de memòria.

??? success "Resposta orientativa"
    Registres, cau, RAM i emmagatzematge persistent: diferències de velocitat, capacitat i volatilitat.

### 2. Com seleccionaries components compatibles?

??? success "Resposta orientativa"
    Comprovar sòcol, chipset, RAM, interfícies, alimentació, refrigeració i necessitats del servici.


## Tema 2. Windows

[Teoria](../temes/02.md)

### 3. Explica la gestió de comptes i permisos.

??? success "Resposta orientativa"
    Distingir comptes locals i de domini, grups, autenticació, autorització, UAC i permisos NTFS/SMB.

### 4. Diagnostica una carpeta inaccessible.

??? success "Resposta orientativa"
    Verificar connectivitat, ruta, identitat, grups i permisos efectius de compartició i NTFS.


## Tema 3. Xarxes

[Teoria](../temes/03.md)

### 5. Descriu el diagnòstic de connectivitat.

??? success "Resposta orientativa"
    Comprovar enllaç, IP, màscara, passarel·la, DNS i servici

### 6.  delimitar l'abast.

??? success "Resposta orientativa"
    undefined

### 7. Compara TCP i UDP.

??? success "Resposta orientativa"
    TCP oferix transport fiable i ordenat

### 8.  UDP no garantix entrega ni orde i té menys sobrecàrrega.

??? success "Resposta orientativa"
    undefined


## Tema 4. Manteniment

[Teoria](../temes/04.md)

### 9. Descriu la instal·lació d'un equip.

??? success "Resposta orientativa"
    Inventari, compatibilitat, còpia, muntatge segur, firmware, instal·lació, drivers, actualitzacions i validació.

### 10. Diagnostica reinicis sota càrrega.

??? success "Resposta orientativa"
    Revisar temperatures, refrigeració, alimentació, memòria i registres

### 11.  provar canvis controlats.

??? success "Resposta orientativa"
    undefined


## Tema 5. Ofimàtica

[Teoria](../temes/05.md)

### 12. Explica referències de full de càlcul.

??? success "Resposta orientativa"
    Relatives canvien en copiar, absolutes fixen fila i columna, mixtes fixen una de les dues.

### 13. Descriu bones pràctiques de col·laboració.

??? success "Resposta orientativa"
    Permisos mínims, versions, revisió, compartició autoritzada i protecció de dades.


## Tema 6. Suport

[Teoria](../temes/06.md)

### 14. Descriu el cicle del tiquet.

??? success "Resposta orientativa"
    Recepció, registre, classificació, prioritat, diagnòstic, resolució o escalat, validació i tancament.

### 15. Com gestiones una incidència massiva?

??? success "Resposta orientativa"
    Delimitar impacte, agrupar tiquets, escalar, informar i documentar la recuperació.


## Tema 7. Còpies

[Teoria](../temes/07.md)

### 16. Compara completa, incremental i diferencial.

??? success "Resposta orientativa"
    Explicar abast, espai, temps de còpia i dependències de restauració.

### 17. Dissenya una estratègia de còpies.

??? success "Resposta orientativa"
    Definir RPO/RTO, abast, regla 3-2-1, retenció, protecció i proves de restauració.


## Tema 8. Algorismes

[Teoria](../temes/08.md)

### 18. Explica les característiques d'un algorisme.

??? success "Resposta orientativa"
    Passos definits, finitud, entrades, procés, eixides i correcció.

### 19. Dissenya un algorisme per calcular espai lliure.

??? success "Resposta orientativa"
    Llegir capacitat i ús, validar valors, restar i calcular percentatge si la capacitat és positiva.


## Tema 9. Control

[Teoria](../temes/09.md)

### 20. Compara for i while.

??? success "Resposta orientativa"
    For recorre elements o rangs

### 21.  while repetix mentre una condició és certa

??? success "Resposta orientativa"
    undefined

### 22.  controlar terminació.

??? success "Resposta orientativa"
    undefined

### 23. Descriu un algorisme que compte incidències urgents.

??? success "Resposta orientativa"
    Inicialitzar comptador, recórrer incidències, incrementar si complix condició i mostrar resultat.


## Tema 10. POO

[Teoria](../temes/10.md)

### 24. Explica els quatre principis de POO.

??? success "Resposta orientativa"
    Abstracció, encapsulació, herència i polimorfisme amb exemples.

### 25. Modela una incidència.

??? success "Resposta orientativa"
    Classe amb identificador, estat i prioritat

### 26.  mètodes per assignar, actualitzar i tancar.

??? success "Resposta orientativa"
    undefined


## Tema 11. Bases de dades

[Teoria](../temes/11.md)

### 27. Explica claus i relacions.

??? success "Resposta orientativa"
    Primària, candidata, forana

### 28.  relacions 1:1, 1:N i N:M amb exemples.

??? success "Resposta orientativa"
    undefined

### 29. Explica normalització.

??? success "Resposta orientativa"
    Reduir redundància i anomalies mitjançant dependències i formes normals.


## Tema 12. SQL

[Teoria](../temes/12.md)

### 30. Explica les quatre operacions CRUD.

??? success "Resposta orientativa"
    INSERT, SELECT, UPDATE i DELETE amb exemples i precaucions.

### 31. Com obtindries un recompte per departament?

??? success "Resposta orientativa"
    SELECT departament, COUNT(*) FROM equips GROUP BY departament

### 32.  adaptar camps a l'esquema.

??? success "Resposta orientativa"
    undefined


## Tema 13. Web

[Teoria](../temes/13.md)

### 33. Explica HTML i CSS.

??? success "Resposta orientativa"
    Estructura semàntica, elements, atributs, selectors, cascada i model de caixa.

### 34. Descriu publicació web.

??? success "Resposta orientativa"
    Preparar fitxers, desplegar al servidor, comprovar rutes, HTTP, accessibilitat i seguretat.


## Tema 14. Aplicacions

[Teoria](../temes/14.md)

### 35. Descriu el cicle de vida.

??? success "Resposta orientativa"
    Requisits, planificació, disseny, implementació, proves, desplegament i manteniment.

### 36. Dissenya proves per a un llindar del 90%.

??? success "Resposta orientativa"
    Provar valors inferiors, iguals i superiors, entrades invàlides i resultat esperat.


## Tema 15. Seguretat

[Teoria](../temes/15.md)

### 37. Explica la tríada CIA.

??? success "Resposta orientativa"
    Confidencialitat, integritat i disponibilitat amb controls i exemples.

### 38. Descriu resposta davant malware.

??? success "Resposta orientativa"
    Comunicar, contindre segons procediment, preservar evidències, recuperar i revisar.


## Tema 16. RGPD

[Teoria](../temes/16.md)

### 39. Explica principis i bases jurídiques.

??? success "Resposta orientativa"
    Article 5 i sis bases de l'article 6

### 40.  destacar obligació legal i missió pública.

??? success "Resposta orientativa"
    undefined

### 41. Descriu gestió d'una violació.

??? success "Resposta orientativa"
    Comunicar internament, documentar, valorar risc

### 42.  notificació a autoritat i afectats quan procedisca.

??? success "Resposta orientativa"
    undefined


## Tema 17. ENS

[Teoria](../temes/17.md)

### 43. Explica els set principis ENS.

??? success "Resposta orientativa"
    Procés integral, riscos, prevenció/detecció/resposta/conservació, línies de defensa, vigilància, reavaluació i responsabilitats.

### 44. Explica dimensions i categories.

??? success "Resposta orientativa"
    D-A-I-C-T

### 45.  nivell màxim determina categoria

??? success "Resposta orientativa"
    undefined

### 46.  mesures segons annex II.

??? success "Resposta orientativa"
    undefined


## Tema 18. SARA

[Teoria](../temes/18.md)

### 47. Explica SARA i interoperabilitat.

??? success "Resposta orientativa"
    Connectivitat entre administracions, dimensions organitzativa, semàntica i tècnica, autorització i seguretat.

### 48. Diferencia PID, SIR, DIR3, Cl@ve i @firma.

??? success "Resposta orientativa"
    Intermediació de dades, registres, identificadors d'unitats, identificació ciutadana i validació de firmes.

