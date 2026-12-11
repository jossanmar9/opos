# Resums i esquemes dels 18 temes

Material de repàs del temari. Consulta la teoria completa per ampliar els conceptes i la normativa.

## Tema 1. Components de l'ordinador

[Teoria completa](../temes/01.md)

### Resum

El maquinari és la part física; el programari són les instruccions. La CPU executa instruccions mitjançant la unitat de control, la unitat aritmètica i lògica i els registres. La RAM és volàtil; la memòria cau accelera l'accés a dades. HDD i SSD són emmagatzematge persistent. La placa base connecta components; cal comprovar sòcol, RAM, interfícies, alimentació i refrigeració.

### Esquema de memorització

CPU → registres → cau → RAM → SSD/HDD (jerarquia de velocitat). Perifèrics: entrada, eixida i mixtos. Equips: sobretaula, portàtil, servidor i estació de treball.

### Punts clau per a l'examen

1 byte = 8 bits. 1 GiB = 1024 MiB. No confondre RAM amb capacitat de disc.

---

## Tema 2. Windows

[Teoria completa](../temes/02.md)

### Resum

El sistema operatiu gestiona processos, memòria, dispositius i fitxers. Els comptes poden ser locals o de domini. Active Directory centralitza identitats i les GPO apliquen configuracions. UAC controla l'elevació de privilegis. NTFS permet permisos detallats; SMB compartix recursos per xarxa.

### Esquema de memorització

Identitat → autenticació → grups → permisos. Diagnòstic: Administrador de tasques → Visor d'esdeveniments → Servicis → Administrador de dispositius.

### Punts clau per a l'examen

En accés remot intervenen permisos de compartició i NTFS. SFC comprova fitxers del sistema; DISM pot reparar la imatge.

---

## Tema 3. Xarxes

[Teoria completa](../temes/03.md)

### Resum

Una LAN connecta equips en un àmbit local. El switch commuta trames segons MAC; el router encaminà paquets entre xarxes. TCP proporciona transport fiable i UDP no garantix entrega. DHCP assigna configuració IP; DNS resol noms. La passarel·la permet accedir a altres xarxes.

### Esquema de memorització

OSI: física → enllaç → xarxa → transport → sessió → presentació → aplicació. Diagnòstic: enllaç → IP → passarel·la → DNS → servici.

### Punts clau per a l'examen

IPv4 /24: 256 adreces, habitualment 254 hosts. DNS 53, DHCP 67/68 UDP, HTTP 80, HTTPS 443, SMB 445, SSH 22. IP 169.254.x.x: possible fallada DHCP.

---

## Tema 4. Instal·lació i manteniment

[Teoria completa](../temes/04.md)

### Resum

El manteniment preventiu evita avaries; el correctiu les resol. Abans del muntatge cal verificar compatibilitat i protegir-se de descàrregues electroestàtiques. UEFI inicialitza el maquinari i facilita l'arrancada. Els controladors permeten al sistema comunicar-se amb dispositius.

### Esquema de memorització

Inventari → còpia → muntatge → POST → UEFI → instal·lació → drivers → actualitzacions → proves → documentació.

### Punts clau per a l'examen

No reinstal·lar abans de diagnosticar. Revisar SMART, temperatures, RAM, registres i alimentació. Preveure reversió de canvis.

---

## Tema 5. Ofimàtica

[Teoria completa](../temes/05.md)

### Resum

Els estils estructuren documents i permeten generar índexs. Els fulls de càlcul utilitzen fórmules, funcions, filtres i taules dinàmiques. SMTP envia correu; IMAP sincronitza missatges; POP3 els recupera. El treball col·laboratiu requerix permisos i control de versions.

### Esquema de memorització

Text: estils → índex → revisió → PDF. Càlcul: dades → fórmula → filtre → informe. Correu: Per a / CC / CCO.

### Punts clau per a l'examen

A1 relativa; $A$1 absoluta; $A1 i A$1 mixtes. CCO evita mostrar destinataris entre si. Sincronització no equival a còpia.

---

## Tema 6. Suport tècnic

[Teoria completa](../temes/06.md)

### Resum

Una incidència és una interrupció o degradació; una petició de servici és una sol·licitud habitual. La prioritat depén de l'impacte i la urgència. Els SLA definixen objectius de servici. Cal comunicar amb claredat, verificar identitats i documentar les actuacions.

### Esquema de memorització

Recepció → registre → classificació → priorització → diagnòstic → resolució/escalat → validació → tancament.

### Punts clau per a l'examen

Nivell 1: primera atenció; nivell 2: especialització; nivell 3: coneixement avançat. No demanar contrasenyes ni codis MFA.

---

## Tema 7. Còpies de seguretat

[Teoria completa](../temes/07.md)

### Resum

La còpia completa inclou totes les dades seleccionades; la incremental, els canvis des de l'anterior còpia pertinent; la diferencial, els canvis des de l'última completa. RPO mesura la pèrdua temporal admissible; RTO, el temps objectiu de recuperació.

### Esquema de memorització

Restauració: completa sola; completa + cadena incremental; completa + última diferencial. Planificació → execució → verificació → prova de restauració.

### Punts clau per a l'examen

3-2-1: tres còpies, dos suports o sistemes diferenciats, una externa. RAID i sincronització no substituïxen una còpia independent.

---

## Tema 8. Fonaments de programació

[Teoria completa](../temes/08.md)

### Resum

Un algorisme és una seqüència finita i definida de passos. Es representa amb pseudocodi o diagrames de flux. Variables emmagatzemen valors; constants representen valors que no haurien de variar. Tipus habituals: enter, real, booleà, cadena i col·leccions.

### Esquema de memorització

Entrada → procés → eixida. Diagrama: oval inici/fi; rectangle procés; rombe decisió; paral·lelogram entrada/eixida.

### Punts clau per a l'examen

Assignació no és comparació. En Python = assigna, == compara, % calcula residu. Validar conversions i entrades.

---

## Tema 9. Estructures de control

[Teoria completa](../temes/09.md)

### Resum

La seqüència executa instruccions en orde. Els condicionals seleccionen branques; els bucles repetixen operacions. For és útil per recórrer elements; while per repetir mentre es complix una condició. Comptadors i acumuladors permeten calcular estadístiques.

### Esquema de memorització

Seqüència → if/elif/else → for/while. Patrons: inicialització → condició → actualització → resultat.

### Punts clau per a l'examen

range(n) va de 0 a n-1. break ix del bucle; continue passa a la iteració següent. Provar límits i evitar bucles infinits.

---

## Tema 10. Orientació a objectes

[Teoria completa](../temes/10.md)

### Resum

Una classe definix estructura i comportament; un objecte és una instància. Els atributs representen estat i els mètodes operacions. L'abstracció simplifica; l'encapsulació controla l'accés; l'herència reutilitza especialitzacions; el polimorfisme permet comportaments diferents amb una interfície comuna.

### Esquema de memorització

Classe → instància → atributs + mètodes. Herència: és un. Composició: té un.

### Punts clau per a l'examen

En Python self referencia la instància; __init__ inicialitza. Evitar col·leccions mutables compartides accidentalment com a atributs de classe.

---

## Tema 11. Bases de dades

[Teoria completa](../temes/11.md)

### Resum

Una base de dades organitza informació; el SGBD gestiona accés i integritat. Una taula conté registres i camps. La clau primària identifica unívocament; la forana referencia una clau d'una altra taula o de la mateixa. La normalització reduïx redundància i anomalies.

### Esquema de memorització

1:1 → 1:N → N:M (taula intermèdia). 1FN: valors atòmics; 2FN: sense dependències parcials de claus candidates; 3FN: elimina dependències transitives problemàtiques.

### Punts clau per a l'examen

NULL no és zero ni cadena buida. ACID: atomicitat, consistència, aïllament i durabilitat. Els índexs acceleren consultes però tenen cost.

---

## Tema 12. SQL

[Teoria completa](../temes/12.md)

### Resum

SELECT consulta, INSERT inserix, UPDATE modifica i DELETE elimina registres. WHERE filtra files; GROUP BY agrupa; HAVING filtra grups; ORDER BY ordena. INNER JOIN retorna coincidències; LEFT JOIN conserva totes les files de l'esquerra.

### Esquema de memorització

Orde lògic simplificat: FROM/JOIN → WHERE → GROUP BY → HAVING → SELECT → ORDER BY. CRUD: INSERT, SELECT, UPDATE, DELETE.

### Punts clau per a l'examen

SELECT * FROM equips WHERE ram >= 16; UPDATE equips SET ram=32 WHERE id=1; NULL es comprova amb IS NULL. Verificar WHERE abans de modificar o eliminar.

---

## Tema 13. HTML i CSS

[Teoria completa](../temes/13.md)

### Resum

HTML descriu l'estructura i la semàntica; CSS controla la presentació. Un document conté head i body. Els enllaços utilitzen href i les imatges src i alt. CSS combina selectors, propietats i valors; la cascada resol conflictes segons diversos criteris.

### Esquema de memorització

Client → HTTP(S) → servidor → HTML/CSS. Caixa CSS: contingut → padding → border → margin.

### Punts clau per a l'examen

Selectors: element, .classe, #id. Rutes relatives depenen de la ubicació del document. HTTP 404: recurs no trobat; 403: accés rebutjat. Formularis amb labels.

---

## Tema 14. Desenrotllament d'aplicacions

[Teoria completa](../temes/14.md)

### Resum

El cicle de vida comprén requisits, planificació, disseny, implementació, proves, desplegament i manteniment. Els requisits funcionals descriuen què fa el sistema; els no funcionals, qualitats i restriccions. Les proves detecten defectes; la depuració investiga i corregix causes.

### Esquema de memorització

Requisits → disseny → codi → proves → desplegament → manteniment. Proves: unitàries → integració → sistema → acceptació.

### Punts clau per a l'examen

Provar casos normals, erronis i límits. Git registra versions. README explica instal·lació i ús; comentaris expliquen decisions no evidents.

---

## Tema 15. Seguretat de la informació

[Teoria completa](../temes/15.md)

### Resum

Confidencialitat limita l'accés; integritat protegix contra alteracions; disponibilitat garantix accés quan cal. Amenaça, vulnerabilitat i risc són conceptes diferents. Contrasenyes úniques, MFA i mínim privilegi reduïxen riscos. Malware inclou virus, cucs, troians i ransomware.

### Esquema de memorització

CIA → controls preventius/detectius/correctius. Phishing: detectar → no interactuar → verificar per canal independent → comunicar.

### Punts clau per a l'examen

MFA combina categories de factors. HTTPS no garantix legitimitat del lloc. Davant incidents, preservar evidències i seguir el procediment.

---

## Tema 16. Protecció de dades

[Teoria completa](../temes/16.md)

### Resum

RGPD (UE 2016/679) i LO 3/2018 regulen dades personals. El responsable determina finalitats i mitjans; l'encarregat tracta per compte seu. Principis: licitud, lleialtat, transparència, finalitat, minimització, exactitud, conservació, integritat/confidencialitat i responsabilitat proactiva.

### Esquema de memorització

Art. 4 definicions; 5 principis; 6 bases jurídiques; 9 categories especials; 15–22 drets; 25 disseny; 32 seguretat; 33–34 violacions; 37 DPD.

### Punts clau per a l'examen

Drets: accés, rectificació, supressió, limitació, portabilitat, oposició i protecció davant determinades decisions automatitzades. Resposta: un mes, prorrogable dos. Notificació de violació quan procedix: 72 h si és possible; afectats: alt risc. Confidencialitat fins i tot després del treball.

---

## Tema 17. ENS

[Teoria completa](../temes/17.md)

### Resum

RD 311/2022 regula l'ENS. S'aplica al sector públic i als proveïdors en els termes de la norma. Els principis inclouen seguretat integral, riscos, prevenció/detecció/resposta/conservació, línies de defensa, vigilància contínua, reavaluació i diferenciació de responsabilitats.

### Esquema de memorització

Dimensions D-A-I-C-T: disponibilitat, autenticitat, integritat, confidencialitat, traçabilitat. Annex I: categories; II: mesures org/op/mp; III: auditoria.

### Punts clau per a l'examen

Categoria segons el nivell màxim, no la mitjana. Responsables: informació, servici, seguretat i sistema. Auditoria ordinària mitjana/alta almenys cada dos anys; bàsica almenys autoavaluació.

---

## Tema 18. Xarxa SARA

[Teoria completa](../temes/18.md)

### Resum

SARA interconnecta administracions i facilita servicis comuns. No és una base de dades ni concedix permisos automàtics. L'ENI regula interoperabilitat organitzativa, semàntica i tècnica. Les lleis 39/2015 i 40/2015 i el RD 203/2021 emmarquen l'Administració electrònica.

### Esquema de memorització

Ciutadania → Internet → seu electrònica → sistema municipal → SARA → servicis autoritzats. PID: dades; SIR: registres; DIR3: unitats; Cl@ve: identitat; @firma: validació; DEHú: notificacions.

### Punts clau per a l'examen

Llei 39/2015: art. 14 obligació electrònica, 16 registre, 28 documents, 43 notificacions. Llei 40/2015: 38 seu, 155 transmissions, 156 ENS/ENI. Deu dies naturals sense accés a notificació obligatòria o triada: rebuig segons art. 43.2.
