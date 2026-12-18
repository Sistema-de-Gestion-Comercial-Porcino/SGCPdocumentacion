# Observaciones de la defensa y Sprint 6

Qué nos observaron en la defensa, qué cambiamos en el sistema por cada observación y cómo responder las preguntas de teoría. Versiones: API v6.1.0 a v6.1.7, web v6.1.0 y v6.1.1 (17 dic 2026).

## 1. Observación → cambio

| Observación del tribunal | Qué hace ahora el sistema | Dónde |
|---|---|---|
| «Flujo simple, registrar rápido, flujo compacto» | **Venta rápida**: cliente, productos y cómo paga en una sola pantalla. El sistema arma la cotización con el precio vigente, la acepta, confirma el pedido, reserva el stock y registra pago, garantía y condición en una sola operación. Si algo falla no queda nada a medias | Web: *Venta rápida* (menú y ficha del cliente) · API `POST /ventas-rapidas` |
| En la demostración el pedido no se pudo reservar por falta de stock y producirlo tomó 10 minutos | **Reserva automática**: al confirmar se reserva solo lo que hay en cámara, del lote que vence primero. Lo que falta queda **«por producir»** y se reserva solo cuando entra a la cámara, del pedido más urgente al menos urgente. La ficha del pedido dice qué está reservado y qué falta. **Tolerancia de peso ±5 %** en productos por kg: dentro del margen se cobra el peso real | Web: *Por producir*, ficha del pedido · API `GET /disponibilidad`, `GET /por-producir` |
| (misma demostración) | Si el cliente acepta, **«Entregar solo lo reservado»** baja el pedido a lo que hay y se entrega sin esperar la producción. **Ajustar pedido** baja o quita líneas antes de preparar, con motivo | Web: ficha del pedido · API `POST /pedidos/{id}/ajustar`, `POST /pedidos/{id}/entregar-lo-reservado` |
| «Para cobrar a crédito se debe pagar una garantía» | El crédito solo se autoriza con garantías vigentes por **al menos el 30 %** (depósito, cheque, pagaré o prenda). Se devuelve al pagar todo; si el crédito vence sin pago, se **ejecuta** y su importe pasa a pago del pedido | Web: *Garantías* (desde el pedido y la condición de pago) · API `/garantias` |
| «Marketing de ventas: descuento a los clientes más antiguos» | **Descuento por fidelidad**: el cliente con la antigüedad y los pedidos que pide la regla (6 meses y 5 pedidos, 5 %, configurable) recibe el descuento **solo** al confirmar su pedido. Pantalla de *Clientes fidelizados* con aviso por WhatsApp | Web: *Clientes fidelizados* · API `/fidelidad`, `/clientes-fieles` |
| «¿Dónde quedó la automatización? ¿Qué hace tu sistema solo?» | Ver la sección 2 | — |
| «Despliegue en el servidor como requerimiento» | `docker compose up -d --build` levanta MySQL, aplica las migraciones, arranca la API (con chequeo de salud) y la web. Probado de punta a punta | `SGCPapi/docker-compose.yml`, README de la API · sección 6 |
| «Tienen muchos casos de uso, abarcaron mucho» | Los 15 casos de uso se agrupan en 8 procesos de negocio, con `<<include>>` y `<<extend>>` | Sección 4 |

## 2. Qué hace el sistema automáticamente

Esto es la «sistematización»: tareas que antes hacía una persona y ahora hace el sistema solo, siguiendo una regla.

| Cuándo | Qué hace solo | Antes |
|---|---|---|
| Se confirma un pedido | Reserva el stock de cámara, empezando por el lote que vence primero (FEFO), y deja el resto «por producir» | Almacén reservaba a mano, lote por lote |
| Entra producto a la cámara | Lo reserva para los pedidos que esperaban, del más urgente al menos urgente | Nadie se enteraba hasta revisar |
| El peso real difiere hasta 5 % | Da la línea por completa y cobra el peso real | Se bloqueaba la preparación |
| Se confirma el pedido de un cliente fidelizado | Calcula y aplica el descuento por fidelidad; lo recalcula si cambia el peso o el pedido | No existía |
| Se pide un crédito | Exige la garantía mínima y rechaza al cliente con crédito vencido sin pagar | Quedaba a criterio de la persona |
| El cliente recibe conforme (app del repartidor) o se resuelve la entrega | Emite la **nota de venta** con su número correlativo | Finanzas la emitía a mano |
| Un crédito vence o está por vencer | Lo lista en *Recordatorios de cobro* con el mensaje de WhatsApp ya escrito | Seguimiento manual |
| Venta rápida | Cotización, aceptación, pedido, reserva, pago, garantía y condición en una sola operación | Cinco pantallas |
| Se registra un pago o una seña | Le pone el número de recibo `REC-001`, `REC-002`… y reparte el importe entre lo que se debe, de lo más antiguo a lo más nuevo | Se escribía la referencia y el importe de cada cargo a mano |
| Se recibe un lote o se confirma una producción | Le pone el código `LOT-001`, `LOT-002`… | Se escribía el código a mano |

Ya existían: precio y costo históricos congelados al confirmar, cargos del pedido, margen estimado, saldos, alertas de temperatura de cámaras, auditoría de cada operación y sincronización de la app sin conexión.

## 3. Preguntas de teoría

**Caso de uso.** Lo que un actor hace con el sistema para conseguir un resultado que le sirve. Se nombra con verbo + objeto: «Registrar venta», «Cobrar crédito». No es una pantalla ni un botón: es un objetivo completo del usuario.

**Actor.** Un rol externo que interactúa con el sistema: una persona, otro sistema o un dispositivo. Es un rol, no una persona: Ana puede ser Ventas y Finanzas a la vez. El **actor principal** inicia el caso de uso (Ventas en «Registrar venta»); el **secundario** participa o recibe algo (el cliente que recibe el mensaje de WhatsApp, el servicio de WhatsApp).

**`<<include>>` y `<<extend>>`.**

| | `<<include>>` | `<<extend>>` |
|---|---|---|
| Cuándo pasa | **Siempre**: el caso base no está completo sin él | **A veces**: solo si se cumple una condición |
| Para qué | Reutilizar un paso común a varios casos | Agregar un comportamiento opcional sin tocar el caso base |
| Flecha | Del caso base al incluido | Del caso que extiende al caso base |
| Ejemplo SGCP | «Registrar venta» incluye «Reservar stock automáticamente» | «Registrar garantía» extiende «Registrar venta» cuando es a crédito |

Regla para no equivocarse: si se puede quitar y el caso base sigue teniendo sentido, es *extend*; si no, es *include*. (No existe «exclude» en UML.)

**RF y RNF.** El **requisito funcional** dice **qué** hace el sistema: un comportamiento que el usuario ve («El sistema emite la nota de venta al entregar el pedido»). El **no funcional** dice **cómo** o **con qué calidad** lo hace: rendimiento, seguridad, usabilidad, disponibilidad, portabilidad («La venta rápida se registra en una sola pantalla en menos de un minuto», «El sistema se despliega con un solo comando»). Prueba rápida: si se puede marcar como hecho o no hecho con un caso de prueba de entrada y salida, es RF; si se mide (tiempo, porcentaje, cantidad de pasos), es RNF.

**PESTEL** del SGCP (análisis del entorno del negocio, no del software):

| Factor | En nuestro contexto (Santa Cruz, Bolivia) | Cómo responde el sistema |
|---|---|---|
| Político | Controles sanitarios de SENASAG; políticas de exportación y precio de la carne | Lotes, sanidad, trazabilidad hasta la entrega |
| Económico | Escasez de dólares e inflación; ventas a crédito informales entre negocios | Garantía para el crédito, bloqueo por deuda vencida, márgenes y saldos |
| Social | Negocios familiares; el cliente compra por WhatsApp | Recordatorios y avisos por WhatsApp, descuento por fidelidad |
| Tecnológico | Todo el personal tiene un celular Android; la señal falla en los repartos | App del repartidor sin conexión que sincroniza al volver |
| Ecológico | Cadena de frío y merma de carne | Control de temperatura de cámaras, primero lo que vence antes (FEFO) |
| Legal | Facturación del SIN, Ley 453 del consumidor, protección de datos personales | Nota de venta y recibo; registro fiscal preparado; datos con acceso por rol |

**Ciclo de vida del software.** Las fases por las que pasa: **análisis** (qué se necesita: requisitos, casos de uso), **diseño** (cómo: base de datos, arquitectura API + web + móvil, pantallas), **implementación** (programar), **pruebas** (verificar que cumple), **implantación o despliegue** (ponerlo a funcionar donde se usa) y **mantenimiento** (corregir y mejorar). Usamos un ciclo **iterativo e incremental (Scrum)**: cada sprint recorre las seis fases sobre una parte del sistema. Sprint 1 cotización y pedido; 2 producción e inventario; 3 cobranza y entregas; 4 reportes; 5 documentos comerciales; 6 las observaciones de la defensa. Las pruebas son automáticas en cada cambio (verificador de la API con más de 690 comprobaciones, verificador de la web, recorridos en el navegador).

## 4. Casos de uso reagrupados

Los 15 casos de uso del catálogo siguen vigentes como detalle; para presentar el sistema se agrupan en 8 procesos de negocio. Lo que antes eran casos sueltos ahora son pasos `<<include>>` (siempre) o `<<extend>>` (si se cumple una condición).

| Proceso | Agrupa | Actor principal |
|---|---|---|
| P1 Gestionar acceso y usuarios | CU01, CU02, CU03, CU04 | Todos / Propietario |
| P2 Gestionar clientes | CU05 + fidelidad | Ventas |
| P3 Gestionar catálogo y precios | CU06, CU07 | Producción, Finanzas |
| P4 **Registrar venta** | CU08, CU09 + venta rápida | Ventas, Comprador |
| P5 Producir y almacenar | CU10, CU11 | Producción, Almacén |
| P6 Cobrar | CU12 | Finanzas, Ventas |
| P7 Entregar | CU13 | Responsable de entrega |
| P8 Consultar reportes y auditoría | CU14, CU15 | Todos según su rol |

```mermaid
flowchart LR
    Ventas([Ventas])
    Comprador([Comprador])
    Finanzas([Finanzas])
    Almacen([Almacén / Producción])
    Repartidor([Responsable de entrega])
    WhatsApp([WhatsApp])

    RV((Registrar venta))
    RS((Reservar stock automáticamente))
    DF((Aplicar descuento por fidelidad))
    RG((Registrar garantía))
    AP((Ajustar pedido))
    EL((Entregar solo lo reservado))
    PA((Producir y almacenar))
    RP((Reservar pedidos que esperan))
    CO((Cobrar))
    VD((Verificar deuda vencida))
    EG((Ejecutar garantía))
    RC((Enviar recordatorio de cobro))
    EN((Entregar))
    NV((Emitir nota de venta))

    Ventas --- RV
    Comprador --- RV
    RV -. include .-> RS
    RV -. include .-> DF
    RV -. include .-> VD
    RG -. extend: si es a crédito .-> RV
    AP -. extend: si el cliente cambia el pedido .-> RV
    EL -. extend: si falta producir y el cliente acepta .-> RV

    Almacen --- PA
    PA -. include .-> RP

    Finanzas --- CO
    CO -. include .-> VD
    EG -. extend: si el crédito venció con saldo .-> CO
    RC -. extend: si vence o venció .-> CO
    RC --- WhatsApp

    Repartidor --- EN
    EN -. include .-> NV
```

Cómo leerlo: «Registrar venta» **siempre** reserva el stock, aplica el descuento si corresponde y verifica la deuda vencida (include). **Solo a veces** pide garantía (crédito), se ajusta (el cliente cambia) o se entrega lo reservado (falta producir) (extend).

## 5. Requisitos nuevos

| Id | Tipo | Requisito | Prueba |
|---|---|---|---|
| RF22 | Funcional | Al confirmar un pedido, el sistema reserva el stock apto por orden de vencimiento; lo que falta queda «por producir» y se reserva al entrar a la cámara. Tolera ±5 % en el peso | Verificador de la API, S6 1–15 |
| RF23 | Funcional | El pedido confirmado se puede ajustar (bajar o quitar líneas) antes de preparar, o entregar solo lo reservado, sin bajar de lo pagado | S6 16–30 |
| RF24 | Funcional | Venta rápida: cliente, productos y pago en una operación, todo o nada | S6 57–65 |
| RF25 | Funcional | El crédito exige garantías por al menos el 30 %; se devuelven al pagar y se ejecutan si el crédito vence con saldo | S6 31–41, 45 |
| RF26 | Funcional | Descuento por fidelidad configurable, aplicado solo al confirmar y recalculado si cambia el pedido | S6 46–56 |
| RF27 | Funcional | La nota de venta se emite sola al entregar el pedido | Verificador: notas de venta y Sprints 2–4 |
| RF28 | Funcional | Un cliente con crédito vencido y saldo no recibe otro crédito | S6 42 |
| RF29 | Funcional | Recordatorios de cobro con el mensaje y el enlace de WhatsApp | S6 43–44 |
| RNF07 | Portabilidad | El sistema se despliega con un solo comando (Docker Compose) y la API informa su salud | Prueba de despliegue del 17 dic |
| RNF08 | Confiabilidad | Una venta rápida que falla no deja registros a medias (transacción serializable) | S6 59, 62 |
| RF30 | Funcional | El número del recibo (`REC-…`) y el del lote (`LOT-…`) los pone el sistema; el comprobante del banco es opcional y no se repite con el mismo medio | S6 66, 70–74 |
| RF31 | Funcional | Un pago sin reparto manual se aplica solo a la deuda más antigua (o a la del pedido) y no puede superar lo que se debe | S6 67–68 |
| RNF10 | Confiabilidad | Un doble envío del mismo formulario registra un solo pago; operaciones simultáneas no fallan por interbloqueo | S6 69, 76 |
| RNF11 | Rendimiento | Con 1.200 pedidos, ninguna pantalla de la web tarda más de 0,2 s en el servidor | Medición del 17 dic (sección 8) |
| RNF09 | Usabilidad | Una venta se registra en una sola pantalla, sin pasar por cotización y pedido por separado | Recorrido web S6 |
| RF32 | Funcional | La nota de venta guarda si la venta fue al contado o al crédito, lo pagado a cuenta, el saldo y el vencimiento al momento de entregar; la de crédito lleva el reconocimiento de deuda firmado | S6 77, 80–82 |
| RF33 | Funcional | Venta en mostrador: con «Se lo lleva ahora» el pedido queda entregado y la nota emitida en la misma operación; exige stock completo y, al contado, el pago total | S6 77–79 |
| RF34 | Funcional | Los tipos de cliente son un catálogo editable, con los clientes, pedidos y ventas de cada tipo en los últimos 12 meses | S6 84–86 |
| RF35 | Funcional | Un cliente registrado por el personal activa su cuenta del portal con su teléfono y un código de un solo uso | S6 87–91 |
| RNF12 | Seguridad | El código de activación vence a los 7 días, se anula tras 5 intentos fallidos, se guarda cifrado y un error no dice si falló el teléfono o el código | S6 88, 91 |

## 6. Despliegue

En el servidor (o una laptop) con Docker y los repositorios `SGCPapi` y `SGCPuiweb` clonados uno al lado del otro:

```bash
cd SGCPapi
cp .env.ejemplo .env            # cambiar todas las claves
docker compose up -d --build
docker compose ps               # mysql y api «healthy», migrar «exited (0)», web «running»
```

Web en `http://localhost:5080`, API en `http://localhost:5081/api/v1/salud`. Para actualizar: `git pull` en los dos repositorios y otra vez `docker compose up -d --build`. El detalle está en el README de la API, sección «Despliegue con Docker».

## 7. Guion de demostración (5 minutos)

Con el sistema levantado, cargar el escenario: `SGCP_CLAVE_ADMIN=<clave> python3 scripts/escenario-demostracion.py` (desde `SGCPapi`). Crea stock, cuatro clientes, ventas, una cuenta por rol (clave `Demo-Sgcp-2026!`) y un crédito que vence a los 2 minutos.

1. **Venta rápida** (1 min): *Venta rápida* → Restaurante Don Cerdo (marcado «fidelizado») → costilla 2 kg y chorizo 5 → Registrar. Mostrar: pedido confirmado, reservado y con 5 % de descuento, todo en un paso.
2. **Sin stock no se traba** (1 min): pedido de Carnicería Central → «Falta producir: pierna 10 kg» → *Por producir* → volver y «Entregar solo lo reservado».
3. **Crédito con garantía** (1 min): *Venta rápida* a crédito sin garantía → el sistema pide el 30 % → agregar un cheque → registrada.
4. **Cobranza automática** (1 min): *Recordatorios de cobro* → Snack El Paraíso vencido → «Enviar por WhatsApp». Intentar otra venta a crédito para Snack → rechazada por deuda vencida. *Garantías* → Ejecutar.
5. **Nota automática** (30 s): *Venta rápida* con «Se lo lleva ahora» → se abre la nota de venta para firmar. A crédito, la nota dice cuánto dejó a cuenta y cuánto debe.
6. **Despliegue** (30 s): `docker compose ps`.

Capturas de este recorrido: `Evidencias_Sprint6/` (ver su `LEEME.md`).

## 8. Numeración automática y velocidad (API v6.1.7, web v6.1.1)

**Qué era la «referencia» del pago.** Antes, al registrar un pago o una seña había que escribir una referencia única a mano. Mezclaba dos cosas: el número del recibo y el número que da el banco o el QR. Lo mismo pasaba con el código de cada lote. Ahora quedan separadas:

| Dato | Quién lo pone | Ejemplo | Obligatorio |
|---|---|---|---|
| Número del recibo (pago o seña) | El sistema, correlativo | `REC-014` | Sí, automático |
| Comprobante del banco, QR o cheque | La persona, si lo hay | `QR-558812` | No (en efectivo se deja vacío) |
| Código del lote (recepción externa o producción) | El sistema, si no se escribe uno | `LOT-007` | Sí, automático |

**Cobrar en un clic.** En la ficha del pedido, **Cobrar** abre el pago con lo que se debe ya puesto. Se elige el medio y se guarda: el sistema reparte el importe entre los cargos, de lo más antiguo a lo más nuevo, y no deja cobrar más de lo que se debe. Repartir a mano por cargo sigue disponible como opción.

**Sin pagos duplicados.** Cada formulario lleva una clave única. Si se aprieta dos veces «Registrar pago» o se pierde la conexión y se reenvía, se registra un solo pago y se muestra el mismo recibo. Un comprobante ya usado con el mismo medio se rechaza y el mensaje dice en qué recibo está.

**Velocidad.** Muchas pantallas descargaban el historial completo (todos los pedidos, lotes, rutas o entregas) solo para mostrar una página o buscar un registro. Ahora piden solo lo que muestran (filtros `id`, `ids`, `estado` y otros en la API) y hacen sus consultas a la vez. *Clientes fidelizados* y los saldos se calculan en la base sin listas enormes. Si dos ventas chocan en la base, el sistema reintenta solo.

Medición con 300 clientes y 1.200 pedidos (MySQL 8, tiempo de respuesta del servidor web; mediana de 300 páginas: 13 ms antes, 11 ms después):

| Pantalla | Antes | Después |
|---|---|---|
| Resumen (inicio) | 466 ms | 127 ms |
| Venta rápida | 382 ms | 107 ms |
| Pedidos por preparar (almacén) | 368 ms | 148 ms |
| Entregas | 180 ms | 17 ms |
| Clientes fidelizados | 160 ms | 33 ms |
| Papelera | 168 ms | 36 ms |
| Existencias | 146 ms | 34 ms |
| Incidencias | 124 ms | 20 ms |

Capturas: `Evidencias_Sprint6/s6-15` a `s6-19`.

## 9. Nota de venta real, clientes fidelizados, portal y tipos de cliente (API v6.1.9, web v6.1.3)

### 9.1 ¿Cuándo sale la nota de venta si el cliente compra a crédito?

En el comercio real la venta ocurre **cuando se entrega la mercadería**, no cuando se cobra. La Ley 843 (art. 4 a) lo dice para el IVA: el hecho imponible nace con la entrega de los bienes, «sean éstas al contado o a crédito». Por eso el SGCP emite la nota de venta **al entregar**, se haya pagado o no. Lo que falta cobrar no desaparece: queda como **cuenta por cobrar** del cliente.

| Momento | Qué documento | Qué dice |
|---|---|---|
| Entrega al contado | Nota de venta | «Venta: Al contado · pagado al entregar» y firma «Recibí conforme» |
| Entrega a crédito | Nota de venta | Total, **a cuenta** (lo que pagó al entregar), **saldo a crédito** y **vence**; el cliente firma «Recibí conforme y reconozco la deuda» bajo «Reconozco adeudar Bs X… que pagaré hasta el dd/mm/aaaa» |
| Cada pago posterior | Recibo `REC-…` | Cuánto pagó y a qué deuda se aplicó |

Así no hay una nota de Bs 100 «sin dinero»: hay una venta de Bs 100, un cobro de lo que dejó a cuenta y un saldo que el cliente reconoció por escrito. La nota guarda la condición, lo pagado, el saldo y el vencimiento **tal como estaban al entregar**, para que no cambie cuando lleguen los pagos; la pantalla muestra aparte los pagos al día. La nota sigue siendo un documento sin valor fiscal: en una empresa con NIT, la factura sale en el mismo momento y por el mismo importe.

### 9.2 Venta en mostrador: «Se lo lleva ahora»

En *Venta rápida* hay dos opciones:

- **Se lo lleva ahora**: el cliente está en el local. El pedido queda **entregado** (retiro en el local) y la nota de venta se abre al instante para imprimir y firmar. Solo se puede si todo está en cámara; si falta algo, el mensaje dice qué y cuánto, y no se registra nada. Al contado, **«Paga el total»** cobra el importe exacto (con el descuento por fidelización si le toca); si paga solo una parte, el sistema pide el pago completo o venderle a crédito; para entregar después, una seña basta.
- **Se entrega después**: como antes; la nota sale cuando el repartidor o el almacén registran la entrega.

La modalidad se elige sola según la **condición habitual** del cliente (contado o crédito acordado).

### 9.3 «Clientes fieles» ahora se llama **Clientes fidelizados**

*Cliente fidelizado* es el término de marketing para el cliente que la empresa retiene con un beneficio (un programa de fidelización): aquí, el descuento por antigüedad y número de pedidos. La pantalla sigue en el menú porque muestra datos que la lista de clientes no tiene: desde cuándo compra, cuántos pedidos hizo, cuánto compró y si ya le toca el descuento, con el aviso por WhatsApp. La regla del descuento se cambia ahí mismo. En el pedido y en la nota de venta el ajuste se llama «Descuento por fidelización».

### 9.4 Portal para clientes que registró el personal

Un cliente creado desde *Clientes* no tiene usuario. Para que vea sus pedidos sin crear una cuenta nueva (y sin duplicarse):

1. En la ficha del cliente, **Invitar al portal** genera un código como `ZRCH-H4FE` y el mensaje para enviarlo por WhatsApp.
2. El cliente entra a **¿Ya compras con nosotros? Activa tu cuenta** (desde el inicio de sesión o el registro), escribe **su teléfono** y **el código**, y elige usuario, correo y contraseña.
3. Queda como comprador de **su misma ficha**: ve sus pedidos, su saldo y sus notas de venta de siempre.

¿Por qué un código y no solo el CI o el teléfono? Porque el CI y el teléfono los conoce mucha gente: con eso solo, cualquiera podría ver las deudas de otra persona. El código lo da la chanchería a la persona correcta, vale **7 días**, sirve **una vez**, se anula tras **5 intentos fallidos** y se guarda cifrado. Si algo no coincide, el mensaje es siempre el mismo y no dice qué falló.

### 9.5 Tipos de cliente: ¿quién es nuestro cliente objetivo?

Los tipos ya no están fijos en el código: *Clientes → Tipos de cliente* permite agregar, renombrar (los clientes se actualizan) y desactivar tipos. Vienen cargados: Consumidor final, Restaurante, Pensión, Chicharronería, Snack, Carnicería, Revendedor y Eventos y catering.

Cada tipo muestra sus clientes activos, sus pedidos y lo vendido en los **últimos 12 meses** y su **participación** en las ventas. El de mayor participación es el **cliente objetivo** de la chanchería; en la base de demostración, restaurantes (27 %), pensiones (24 %) y carnicerías (23 %) suman tres cuartos de lo vendido (captura `s6-27`). Con eso se decide a quién ofrecer promociones o el crédito.

### 9.6 Campos del cliente: obligatorios y opcionales

| Campo | ¿Obligatorio? | Para qué sirve |
|---|---|---|
| Nombre o razón comercial | Sí | Identifica al cliente en pedidos, notas y recibos |
| Tipo de cliente | Sí | Segmento para saber quién compra más (9.5) |
| Teléfono | Sí | WhatsApp (avisos y cobranza) y activación del portal |
| Condición habitual | Sí (por defecto contado) | Elige sola la modalidad en la venta rápida; el crédito igual pide garantía y vencimiento |
| Correo electrónico | No | Contacto; si el cliente activa su cuenta, se completa con el que use |
| Tipo y número de documento (CI/NIT) | No | Sale en la nota de venta; sin él dice «S/N» |
| Dirección | No | Sale en la nota de venta; la dirección de cada entrega se anota en el pedido |
| Observaciones | No | Preferencias del cliente (cortes, horarios) |

En el formulario los opcionales dicen «(opcional)» y cada campo explica para qué se usa.

Capturas: `Evidencias_Sprint6/s6-20` a `s6-30`.

