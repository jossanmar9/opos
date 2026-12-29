# Redes y cálculo de subredes
## Capas y diagnóstico
| OSI | Responsabilidad |
|---|---|
| 7 Aplicación | HTTP, DNS y servicios |
| 6 Presentación | Representación y transformaciones |
| 5 Sesión | Gestión de diálogos |
| 4 Transporte | TCP/UDP y puertos |
| 3 Red | IP y encaminamiento |
| 2 Enlace | Tramas y MAC |
| 1 Física | Señales y medio |
En TCP/IP se agrupan habitualmente aplicación, transporte, Internet y acceso a red. La correspondencia no es exacta. Diagnostica enlace, configuración, rutas, resolución y aplicación por separado.
## Puertos habituales
| Servicio | Puerto y transporte habitual |
|---|---|
| SSH | TCP 22 |
| DNS | UDP/TCP 53 |
| DHCPv4 | UDP 67/68 |
| HTTP | TCP 80 |
| HTTPS | TCP 443; HTTP/3 también UDP 443 |
| NTP | UDP 123 |
| SMTP | TCP 25; envío autenticado 587 o 465 |
| IMAP | TCP 143/993 |
| SMB | TCP 445 |
| LDAP | TCP 389/636 |
| RDP | TCP/UDP 3389 |
| SNMP | UDP 161/162 |
No identifiques un protocolo solo por el puerto; existen configuraciones alternativas. Verifica el servicio real.
## IPv4 y CIDR
Una dirección tiene 32 bits. Con prefijo /p, quedan 32-p bits de host. El número de direcciones es 2 elevado a 32-p. En una subred convencional se reservan red y broadcast; /31 para enlaces punto a punto y /32 tienen un tratamiento especial. Para /24 a /30, calcula el tamaño del bloque en el último octeto, red como múltiplo inferior, broadcast como último y rango útil entre ambos.
| Prefijo | Máscara | Direcciones | Hosts convencionales |
|---|---|---|---|
| /24 | 255.255.255.0 | 256 | 254 |
| /25 | 255.255.255.128 | 128 | 126 |
| /26 | 255.255.255.192 | 64 | 62 |
| /27 | 255.255.255.224 | 32 | 30 |
| /28 | 255.255.255.240 | 16 | 14 |
| /29 | 255.255.255.248 | 8 | 6 |
| /30 | 255.255.255.252 | 4 | 2 |
### Ejemplo
192.168.10.77/27 tiene bloques de 32: 0,32,64,96. Red 192.168.10.64, broadcast 192.168.10.95, hosts 65-94. La máscara es 255.255.255.224. Para 50 hosts, se necesitan 6 bits de host (62 útiles), por tanto /26.
## Direccionamiento y servicios
DHCPv4: Discover, Offer, Request y Acknowledge. DNS resuelve nombres y otros registros; no asigna direcciones IP a clientes. ARP relaciona direcciones IPv4 con direcciones de enlace en una red local. IPv6 usa descubrimiento de vecinos (NDP), y no utiliza broadcast. Una VLAN delimita un dominio de difusión; el tráfico entre VLAN requiere encaminamiento. NAT modifica direcciones o puertos según su configuración; no sustituye un cortafuego.
## Ejercicios resueltos
