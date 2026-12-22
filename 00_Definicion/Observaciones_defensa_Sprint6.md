# Observaciones de la defensa y Sprint 6

Qué nos observaron en la defensa, qué cambiamos en el sistema por cada observación y cómo responder las preguntas de teoría. Versiones: API v6.1.0 a v6.1.7, web v6.1.0 y v6.1.1 (17 dic 2026).

## 1. Observación → cambio

| Observación del tribunal | Qué hace ahora el sistema | Dónde |
|---|---|---|
| «Flujo simple, registrar rápido, flujo compacto» | **Venta directa**: cliente, productos y cómo paga en una sola pantalla. El sistema arma la cotización con el precio vigente, la acepta, confirma el pedido, reserva el stock y registra pago, garantía y condición en una sola operación. Si algo falla no queda nada a medias | Web: *Venta directa* (menú y ficha del cliente) · API `POST /ventas-rapidas` |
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
| Venta directa | Cotización, aceptación, pedido, reserva, pago, garantía y condición en una sola operación | Cinco pantallas |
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

**RF y RNF.** El **requisito funcional** dice **qué** hace el sistema: un comportamiento que el usuario ve («El sistema emite la nota de venta al entregar el pedido»). El **no funcional** dice **cómo** o **con qué calidad** lo hace: rendimiento, seguridad, usabilidad, disponibilidad, portabilidad («La venta directa se registra en una sola pantalla en menos de un minuto», «El sistema se despliega con un solo comando»). Prueba rápida: si se puede marcar como hecho o no hecho con un caso de prueba de entrada y salida, es RF; si se mide (tiempo, porcentaje, cantidad de pasos), es RNF.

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
| P4 **Registrar venta** | CU08, CU09 + venta directa | Ventas, Comprador |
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
| RF24 | Funcional | Venta directa: cliente, productos y pago en una operación, todo o nada | S6 57–65 |
| RF25 | Funcional | El crédito exige garantías por al menos el 30 %; se devuelven al pagar y se ejecutan si el crédito vence con saldo | S6 31–41, 45 |
| RF26 | Funcional | Descuento por fidelidad configurable, aplicado solo al confirmar y recalculado si cambia el pedido | S6 46–56 |
| RF27 | Funcional | La nota de venta se emite sola al entregar el pedido | Verificador: notas de venta y Sprints 2–4 |
| RF28 | Funcional | Un cliente con crédito vencido y saldo no recibe otro crédito | S6 42 |
| RF29 | Funcional | Recordatorios de cobro con el mensaje y el enlace de WhatsApp | S6 43–44 |
| RNF07 | Portabilidad | El sistema se despliega con un solo comando (Docker Compose) y la API informa su salud | Prueba de despliegue del 17 dic |
| RNF08 | Confiabilidad | Una venta directa que falla no deja registros a medias (transacción serializable) | S6 59, 62 |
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
| RF36 | Funcional | Venta directa a un cliente nuevo: se registra con nombre, teléfono y tipo en la misma venta, sin registro previo; si la venta falla, el cliente tampoco queda; un teléfono ya registrado se avisa | S6 102–104 |
| RF37 | Funcional | Cada pedido tiene un código de seguimiento y una página pública con la barra de estado (confirmado, en preparación, listo o en camino, entregado) y la fecha de cada paso | S6 92–93, 95–97 |
| RNF14 | Usabilidad | El menú sigue el recorrido del pedido y cada perfil ve solo sus opciones (las mismas que antes de ordenarlo); al cambiar de sección el menú conserva su posición | Verificador web 88–90 y recorrido por los 7 perfiles |
| RF38 | Funcional | Al preparar, despachar o recibir una entrega, el sistema ofrece avisar al cliente por WhatsApp con el paso en que va su pedido; la nota de venta lleva el QR del seguimiento | S6 99–101, NV 15 y verificador web 81–83 |
| RNF13 | Seguridad | La página de seguimiento no pide sesión pero no muestra precios, teléfono ni dirección; el código es al azar (16 caracteres, 32¹⁶ combinaciones), único y no es el número correlativo del pedido | S6 92, 94, 96, 98 |
| RF39 | Funcional | Cada producto tiene su QR desde que se crea, con etiquetas para imprimir; quien lo escanea sin sesión ve nombre, precio y disponibilidad, y el personal llega a la ficha, donde cada perfil ve su parte | S6 105–106, 111; web 95 |
| RF40 | Funcional | La trazabilidad de un lote muestra de dónde vino (producto, orden, animal, insumos, procedencia, pesaje) y a dónde fue (cámara, pedidos, clientes, entregas, notas de venta, otros lotes) | S6 107–110; web 92 |
| RF41 | Funcional | Un buscador encuentra productos, lotes, pedidos (también por código de seguimiento), cotizaciones, clientes, notas, órdenes y animales; un código exacto abre su ficha | S6 112–114; web 91 |
| RNF15 | Usabilidad | Ninguna sección muestra botones encimados, códigos o importes cortados, ni desborde horizontal entre 768 y 1920 px de ancho, con los perfiles administrador, ventas, reparto y comprador | Auditoría automática del 20 dic (sección 13) |
| RNF16 | Seguridad | La página pública del producto no muestra costos ni existencias exactas; la trazabilidad y el buscador solo devuelven lo que cada perfil puede consultar | S6 105, 110, 113–114 |
| RF42 | Funcional | Cada producto tiene un stock mínimo; el sistema avisa cuando lo disponible baja de ese mínimo | S6 115–118 |
| RF43 | Funcional | La página de inicio muestra el catálogo sin sesión, con fotos (hasta 6 por producto), precio base y disponibilidad; el visitante arma «Mi selección» y la convierte en solicitud de cotización al entrar | S6 119–124; web 96–100 |
| RF44 | Funcional | Ofertas por producto entre dos fechas y cupones con tope de usos; un pedido lleva un solo descuento, el mayor entre fidelización, oferta y cupón | S6 125–131 |
| RF45 | Funcional | El comprador pide «Avísame cuando vuelva» y escribe consultas, pedidos grandes o reclamos; el personal los ve en «Lo que esperan» y «Atención a clientes» y responde | S6 132–137 |
| RF46 | Funcional | «Por avisar» junta a quién le falta un mensaje (cobro por vencer, pedido listo o en camino, producto que volvió, fidelización, ofertas) con el texto de la plantilla del negocio, editable, y registra lo enviado u omitido | S6 138–142 |
| RF47 | Funcional | «Cómo va tu negocio»: vendido y cobrado de 12 meses, por cobrar y vencido, lo más vendido, mejores clientes, productos sin movimiento y el resumen del mes para WhatsApp | S6 143–144 |
| RF48 | Funcional | «Mi cuenta»: sesiones abiertas con su dispositivo, cerrar una o las demás y cambiar la contraseña; el comprador activa o quita las ofertas, cancela una solicitud que todavía no es pedido y elimina su cuenta | S6 145–147; web 108–114 |
| RF49 | Funcional | Una sola app Android para todos los perfiles: cada cuenta ve las pestañas y secciones que le dan sus permisos, con inicio de lo urgente, buscador y el reparto sin señal | App: 11 pruebas de `PerfilesTest` y 6 recorridos de pantalla |
| RNF17 | Privacidad | El comprador elige si recibe ofertas (se guarda la fecha del consentimiento); al eliminar su cuenta, sin compras se borran sus datos y con compras solo queda la ficha como registro de venta | S6 146–147 |
| RNF18 | Usabilidad | En la app, cada pestaña guarda su historial, lo urgente está a un toque desde el inicio y todo número de pedido, cliente o producto lleva a su ficha | Recorrido de la app del 21 dic (sección 15.6) |
| RF50 | Funcional | La dueña crea productos y cambia datos, precio y fotos en la app sin señal; se suben solos al volver la red y un precio rige desde que llega al servidor | API: SIN SEÑAL 1–17; app: `CatalogoSinSenalTest` y emulador (sección 17) |
| RNF19 | Confiabilidad | Un cambio hecho sin señal nunca pisa el de otra persona ni se aplica dos veces: un choque se muestra con los tres valores y decide la dueña; lo que esperó más de 12 horas se confirma | API: SIN SEÑAL 1–17; app: `CatalogoSinSenalTest` |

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

1. **Venta directa** (1 min): *Venta directa* → Restaurante Don Cerdo (marcado «fidelizado») → costilla 2 kg y chorizo 5 → Registrar. Mostrar: pedido confirmado, reservado y con 5 % de descuento, todo en un paso.
2. **Sin stock no se traba** (1 min): pedido de Carnicería Central → «Falta producir: pierna 10 kg» → *Por producir* → volver y «Entregar solo lo reservado».
3. **Crédito con garantía** (1 min): *Venta directa* a crédito sin garantía → el sistema pide el 30 % → agregar un cheque → registrada.
4. **Cobranza automática** (1 min): *Recordatorios de cobro* → Snack El Paraíso vencido → «Enviar por WhatsApp». Intentar otra venta a crédito para Snack → rechazada por deuda vencida. *Garantías* → Ejecutar.
5. **Nota automática** (30 s): *Venta directa* con «Se lo lleva ahora» → se abre la nota de venta para firmar. A crédito, la nota dice cuánto dejó a cuenta y cuánto debe.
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
| Venta directa | 382 ms | 107 ms |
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

En *Venta directa* hay dos opciones:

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
| Condición habitual | Sí (por defecto contado) | Elige sola la modalidad en la venta directa; el crédito igual pide garantía y vencimiento |
| Correo electrónico | No | Contacto; si el cliente activa su cuenta, se completa con el que use |
| Tipo y número de documento (CI/NIT) | No | Sale en la nota de venta; sin él dice «S/N» |
| Dirección | No | Sale en la nota de venta; la dirección de cada entrega se anota en el pedido |
| Observaciones | No | Preferencias del cliente (cortes, horarios) |

En el formulario los opcionales dicen «(opcional)» y cada campo explica para qué se usa.

Capturas: `Evidencias_Sprint6/s6-20` a `s6-30`.

## 10. Venta directa y seguimiento del pedido (API v6.1.10, web v6.1.4)

### 10.1 «Venta rápida» ahora se llama **Venta directa**

Antes de esta pantalla, el sistema no tenía cómo registrar a mano la venta de un cliente que llegaba al local: el cliente nuevo tenía que crear su cuenta en el portal y hacer el pedido por su cuenta, y nadie del local le tomaba el pedido. Eso es lo que el jurado esperaba ver: que el personal **tome la venta**, como en cualquier tienda. «Venta rápida» sonaba a atajo; **venta directa** es el nombre del canal: el vendedor atiende al cliente cara a cara (o por teléfono o WhatsApp) y registra la venta él mismo.

En la misma pantalla, en «1 · Cliente», se elige:

| Opción | Qué pide | Qué pasa |
|---|---|---|
| **Cliente registrado** | Elegirlo de la lista | Igual que antes; los «fidelizados» reciben su descuento solo |
| **Cliente nuevo** | Nombre, teléfono/WhatsApp, tipo de cliente y CI/NIT opcional | Se registra **en la misma operación** que la venta. Si la venta no se puede hacer (por ejemplo, falta stock), el cliente tampoco queda registrado. Si el teléfono ya es de otro cliente activo, el sistema dice de quién es y pide elegirlo de la lista, para no duplicar fichas |

La dirección, el correo y las observaciones se completan después en la ficha, si hacen falta. Desde ahí también se le puede invitar al portal (9.4).

### 10.2 Código de seguimiento por pedido

Como en las tiendas en línea, cada pedido nace con un **código de seguimiento** (por ejemplo `7D5M-WX6J-FARW-NRNW`): **16 letras y números al azar**, dentro de lo habitual en los códigos de seguimiento (de 10 a 22 caracteres), sin las que se confunden al dictarlas (O/0, I/1) y en grupos de cuatro para leerlo y copiarlo sin errores. No es el número del pedido (`PED-018`), que es correlativo y se podría adivinar. Los pedidos anteriores recibieron su código al actualizar el sistema.

**¿Se puede repetir?** No. Con 32 símbolos y 16 posiciones hay 32¹⁶ ≈ 1,2 × 10²⁴ códigos posibles: aunque la chanchería llegara a un millón de pedidos, la probabilidad de que dos coincidan sería de una en unos 2,4 billones (≈ 4 × 10⁻¹³). Además, el sistema comprueba que el código no exista antes de guardarlo y la base de datos lo exige único, así que aunque coincidieran, se genera otro. Los primeros pedidos con seguimiento tenían 10 caracteres y siguen valiendo.

Con ese código el cliente abre **Rastrea tu pedido** (`/Seguimiento/CODIGO`, o `/Seguimiento` para escribirlo) **sin iniciar sesión** ni crear una cuenta. El inicio de sesión tiene el enlace «¿Tienes un código de seguimiento? Rastrea tu pedido».

### 10.3 Barra de estado

La misma barra se ve en la página pública, en la ficha del pedido del personal y en el portal del comprador:

| Retiro en el local | A domicilio |
|---|---|
| Pedido confirmado → En preparación → Listo para recoger → Entregado | Pedido confirmado → En preparación → Preparado → En camino → Entregado |

El paso actual se marca en color; los hechos llevan su fecha y hora (la entrega guarda ahora cuándo se preparó y cuándo salió a reparto). «En preparación» dice si los productos ya están separados en cámara o si parte se está produciendo. Si la entrega tuvo una diferencia, el último paso dice «Entrega con observación»; si el pedido se canceló, la barra lo muestra. Una venta en mostrador («Se lo lleva ahora») aparece entregada de una vez.

### 10.4 Avisar por WhatsApp

En la ficha del pedido, **Enviar seguimiento por WhatsApp** abre el chat con el cliente y un mensaje según el paso en que va, por ejemplo: «Hola Pensión La Casera, tu pedido PED-024 está listo: puedes pasar a recogerlo por el local. Puedes seguirlo aquí: … (código CNNL-6DB4-QNZC-FY86)». También están **Copiar enlace** y **Ver como el cliente**.

### 10.5 Privacidad de la página pública

La página muestra el número del pedido, el nombre del cliente, los productos con su cantidad, la modalidad y la fecha comprometida. **No** muestra precios, saldo, teléfono ni dirección: quien reciba el enlace reenviado no ve datos sensibles. Las consultas tienen un tope por minuto y por IP; con 32¹⁶ combinaciones, adivinar un código no es posible.

Capturas: `Evidencias_Sprint6/s6-31` a `s6-36`.

## 11. Menú en el orden del pedido (web v6.1.5)

### 11.1 Por qué

El menú estaba ordenado por módulos del sistema (espacio de trabajo, producción, inventario, cobranza, transporte), y lo comercial iba todo junto. Ahora sigue **el recorrido de un pedido**, desde que se registra al usuario y al cliente hasta que se entrega y se cobra. Cada sección lleva su número de paso:

| Paso | Sección | Opciones |
|---|---|---|
| 1 | Usuarios y clientes | Usuarios, Clientes (y Tipos de cliente), Clientes fidelizados |
| 2 | Catálogo y precios | Productos, Gestión de costos |
| 3 | Ventas | Venta directa, Cotizaciones, Pedidos |
| 4 | Producción | Por producir (lo que piden los pedidos), Sanidad, Producción |
| 5 | Almacén | Pesajes y entradas, Existencias, Cámaras, Control de frío, Incidencias |
| 6 | Preparación y entrega | Pedidos por preparar, Entregas, Rutas, Transportes, Conflictos de recepción |
| 7 | Cobro | Notas de venta, Saldos y pagos, Seguimiento de cobro, Recordatorios de cobro |
| — | Consultas | Reportes |
| — | Administración | Auditoría, Papelera |

«Seguimiento» de cobranza pasa a llamarse **Seguimiento de cobro**, para no confundirlo con el seguimiento del pedido (sección 10).

### 11.2 Cada perfil ve solo lo suyo

El orden cambió, los permisos no: cada opción se muestra con el mismo permiso que antes. Las secciones sin opciones para un perfil no aparecen, y los pasos se numeran con las que ve. Por ejemplo:

| Perfil | Lo que ve |
|---|---|
| Ventas | 1 Usuarios y clientes · 2 Catálogo y precios · 3 Ventas · 4 Preparación y entrega · 5 Cobro · Consultas |
| Almacén | 1 Catálogo y precios · 2 Producción · 3 Almacén · 4 Preparación y entrega · Consultas |
| Reparto | 1 Almacén (control de frío) · 2 Preparación y entrega (entregas) · Consultas |
| Comprador | 1 Catálogo · 2 Mis compras (mis cotizaciones, mis pedidos) · 3 Pagos (mi estado de cuenta) · Consultas |

El verificador de la web compara, para los 8 perfiles, las opciones de antes y de ahora: ninguno gana ni pierde una. En el navegador se entró con los 7 perfiles de la demostración y cada opción del menú abrió sin «sin permiso».

### 11.3 El menú ya no vuelve arriba

Cada sección es una página nueva del servidor. Antes, al elegir una opción de abajo del menú, la página nueva mostraba el menú desde arriba y había que volver a bajar. Ahora el menú recuerda dónde estaba y, si se entra directo a una opción de abajo, se desplaza solo hasta mostrarla. En los navegadores que lo admiten (Chrome y Edge), el menú y la barra superior quedan quietos al cambiar de página y solo cambia el contenido.

Capturas: `Evidencias_Sprint6/s6-37` a `s6-41`.

## 12. «Avisar al cliente» y QR del seguimiento (API v6.1.12, web v6.1.6)

### 12.1 Avisar al cliente en cada paso

Antes, para avisar al cliente había que entrar a la ficha del pedido y pulsar «Enviar seguimiento por WhatsApp». Ahora el aviso aparece en el momento en que el pedido cambia de paso. Al **preparar**, **despachar** o **registrar la recepción** de una entrega, el mensaje de éxito trae el botón **Avisar a (cliente) por WhatsApp**, con el mensaje del paso en que va el pedido y su enlace de seguimiento:

| Acción en Entregas | Mensaje |
|---|---|
| Preparar, retiro en el local | «… tu pedido PED-024 está listo: puedes pasar a recogerlo por el local. Puedes seguirlo aquí: …» |
| Preparar, a domicilio | «… tu pedido PED-022 está listo y sale pronto a reparto. …» |
| Despachar, a domicilio | «… tu pedido PED-022 ya va en camino. …» |
| Recepción conforme | «… tu pedido PED-018 ya fue entregado. ¡Gracias por tu compra! …» |
| Recepción con observación | «… se entregó con una observación; la estamos revisando contigo. …» |

El botón abre el chat con el número del cliente si el perfil puede consultar clientes (Ventas, Administración). El repartidor no ve datos de clientes: para él, WhatsApp abre el mensaje y pide elegir el contacto. Si una recepción queda en conflicto, no hay aviso, porque el pedido no cambió de paso. Si algo falla al armar el aviso, la operación ya quedó hecha y solo no aparece el botón.

Para que el repartidor pueda avisar sin consultar pedidos, cada entrega trae ahora el código de seguimiento del pedido (API v6.1.12).

### 12.2 QR del seguimiento en la nota de venta

La nota de venta, en PDF y en la página para imprimir, lleva entre las dos firmas un **código QR** con el enlace de seguimiento del pedido, con «Sigue tu pedido» y el código debajo. El cliente lo escanea con la cámara del celular y abre la página pública del seguimiento, sin iniciar sesión. Una nota anulada no lleva QR.

El enlace usa la dirección pública de la web configurada en la API (`Recuperacion:UrlWeb`, la misma del enlace para recuperar la contraseña; en Docker Compose, `URL_WEB`). El QR se genera dentro del sistema con la biblioteca QRCoder (licencia MIT), sin servicios externos.

Se comprobó leyendo los QR con un lector de códigos: el del PDF y el de la página impresa abren `…/Seguimiento/CODIGO` del pedido.

Capturas: `Evidencias_Sprint6/s6-42` a `s6-46`.

## 13. Orden visual de todas las secciones (web v6.1.7)

### 13.1 Qué se observó

En pantallas grandes o con zoom (que es como se ve en un proyector o en un monitor a 125 % o 150 %), varias pantallas se veían desordenadas: botones uno encima de otro, tarjetas que casi chocan, códigos y fechas partidos en dos renglones. En una pantalla pequeña o alejada casi no se notaba.

### 13.2 Cómo se revisó

Se recorrieron **todas las secciones y lo que abre cada una** (84 páginas con el administrador, más las de Ventas, Reparto y el comprador, y las públicas): menú, fichas, formularios, confirmaciones. Cada página se midió en el navegador a **1100, 1280, 1536 y 1920 px** de ancho y en tablet (**768 y 1024 px**) con una auditoría automática que busca: elementos encimados, contenido que sale de su tarjeta, tarjetas pegadas, desborde horizontal, botones partidos en dos renglones, grupos de botones apilados, cabeceras en dos filas, títulos apretados y celdas cortadas. Después se miró cada captura a 1280 px.

### 13.3 Qué se corrigió

| Antes | Ahora |
|---|---|
| La ficha del pedido tenía hasta 10 botones en tres filas, mezclados con avisos, y la nota de venta quedaba dentro de otra tarjeta | **Qué hacer con este pedido** los agrupa en *Cobro*, *Preparación y entrega* y *Cambios al pedido*, con un solo botón principal por grupo y su aclaración («Pagar no marca la entrega», «Entregar no cobra») |
| Los botones de la cabecera se repartían de forma desigual o bajaban a una segunda fila y apretaban el título («Carmen / Vaca») | Los botones quedan juntos a la derecha y, si no caben, bajan enteros debajo del título |
| Códigos, fechas e importes se partían: «DEMO- / L4», la hora sola en otro renglón, «Bs / 6,00/unidad» | Quedan siempre en un renglón |
| Acciones de las filas apiladas o de distinto tamaño (Existencias, Entregas, Transportes, Cámaras, Recordatorios) | En una sola línea, con el mismo tamaño |
| Filtros de Auditoría sin etiquetas, uno debajo de otro | Rejilla con etiquetas (Usuario, Módulo, Acción, Desde, Hasta, Registros) |
| Títulos de tarjeta pegados al formulario; pestañas de Reportes pegadas a la tarjeta | Con su separación |
| Tablero: un hueco grande bajo el título hasta 1280 px y un indicador suelto en otra fila | Sin hueco; los cinco indicadores en una fila, con el número alineado |
| Portal del comprador: botones de la cabecera sobre el sello decorativo; el pedido mostraba columnas internas (cámara, preparación) y textos para el personal | Sin el sello detrás de los botones; el comprador ve lo suyo |

Resultado de la auditoría después de los cambios: ningún desborde horizontal en ningún ancho; lo que sigue marcado son falsos positivos revisados a mano (tablas ocultas dentro de «Ver importes», un enlace y un botón de distinta altura de línea).

Capturas: `Evidencias_Sprint6/s6-47` (antes) a `s6-49`.

## 14. QR del producto, trazabilidad y buscador (API v6.1.13, web v6.1.8)

### 14.1 QR del producto

Cada producto tiene su **QR desde que se crea**: al guardar un producto nuevo se abre su ficha con el QR listo. **Imprimir etiquetas** arma una hoja A4 de 3 × 7 etiquetas (63,5 × 38,1 mm, el formato de las hojas adhesivas comunes) con el QR, el nombre, la presentación, el código y, si el perfil ve precios, el precio. El QR lleva el enlace `/p/{id}` del producto: el identificador no cambia aunque se edite el código o el nombre, así que una etiqueta ya pegada sigue sirviendo.

Lo que pasa al escanearlo depende de quién lo escanea:

| Quién | Qué ve |
|---|---|
| Cualquiera, sin cuenta | El producto como en un catálogo: nombre, presentación, precio de venta y «Disponible hoy» o «A pedido». Sin costos ni cantidades exactas. **Pedir este producto** lleva a iniciar sesión o crear la cuenta |
| Comprador con sesión | Lo mismo, y **Pedir este producto** abre la solicitud de cotización con el producto ya elegido |
| Personal con acceso al catálogo | La ficha del producto, donde cada perfil ve su parte |

En la ficha: el **propietario o administrador** ve todo y puede editar; **Ventas** ve el precio, Costos y precios y los pedidos recientes con ese producto; **Almacén** ve el stock (en cámara, reservado, disponible) y los lotes; **Producción** ve los lotes, las órdenes que lo produjeron y puede editar el catálogo. «Ver como el cliente» abre la vista pública. Un producto desactivado deja de mostrarse en la vista pública.

### 14.2 Trazabilidad del lote

Cada lote tiene su ficha (`/Almacen/Lote/{código}`), que responde dos preguntas:

- **De dónde vino:** la orden de producción y el animal (con su último control sanitario), los lotes que se usaron como insumo (por ejemplo, la carne con que se hizo el chorizo), o la procedencia y la guía si el lote se recibió de fuera; el pesaje y la entrada a cámara.
- **A dónde fue:** en qué cámara está y cuánto queda reservado; a qué pedidos se reservó o entregó, de qué clientes, si la entrega se hizo y con qué nota de venta; en qué órdenes se usó y qué lotes salieron de ellas.

Si un cliente reclama por un producto, desde su pedido se llega al lote (en la ficha del pedido, cada línea dice de qué lote sale, para quien consulta inventario), y desde el lote a todos los demás clientes que recibieron ese mismo lote. El código de un lote es un enlace en Existencias, Pesajes, Entradas, Movimientos, Pedidos por preparar, Cámaras, Producción y en la alerta «Lote por vencer» del tablero. Almacén ve a qué pedido fue un lote pero no el cliente ni la nota (no consulta clientes ni saldos).

### 14.3 Buscador y enlaces entre referencias

En la barra superior hay un **buscador**: un código exacto (PED-005, DEMO-L1, NV-000010, COT-003 o el código de seguimiento que dicta el cliente) abre su ficha directo; un nombre lista lo que coincide. Busca productos, lotes, pedidos, cotizaciones, clientes, notas de venta, órdenes y animales, solo entre lo que el perfil puede consultar; el comprador solo encuentra sus pedidos, cotizaciones y notas. Además, en la ficha del pedido el cliente y cada producto son enlaces.

Se comprobó con un lector de códigos que el QR de la ficha y el de las etiquetas abren `…/p/{id}` del producto.

Capturas: `Evidencias_Sprint6/s6-50` a `s6-56`.

## 15. Tienda, promociones, WhatsApp, cómo va tu negocio, mi cuenta y la app (API v6.1.14–v6.1.17, web v6.1.9–v6.1.12, app v6.1.0)

### 15.1 Stock mínimo y fotos del producto

Cada producto tiene su **stock mínimo**. Cuando lo disponible baja de ese número, el producto aparece en **Stock bajo**, en el tablero y en el inicio de la app. Lo cambia quien maneja el catálogo o el inventario.

Cada producto admite **hasta 6 fotos**, con estas reglas:
- formatos JPG, PNG o WebP, de 3 MB como máximo;
- una de ellas es la portada, y se puede ordenar el resto;
- la API las sirve en `fotos/{id}`, sin sesión, porque son públicas.

Las fotos de las capturas son ilustraciones generadas para la prueba, no fotos reales del negocio.

### 15.2 Tienda en la página de inicio

La página de inicio pasó a ser **la tienda**. Muestra el catálogo con:
- buscador y filtros por familia, «En oferta» y «Disponible hoy»;
- fotos;
- el **precio base**: el precio final llega en la cotización, según el tipo de cliente y la cantidad;
- «Disponible hoy» o «A pedido».

Sin cuenta se puede mirar y armar **Mi selección**. Para pedir hay que entrar o crear la cuenta, y entonces la selección se convierte en solicitud de cotización con los productos ya elegidos. El comprador puede escribir un cupón al pedir.

### 15.3 Ofertas, cupones, avísame y atención

- **Ofertas y cupones**, para quien maneja costos:
  - una *oferta* baja el precio de un producto entre dos fechas;
  - un *cupón* es un código para todo el pedido, con tope de usos.
- **Un solo descuento por pedido: el mayor** entre fidelización, oferta y cupón. Sumarlos dejaría vender por debajo del costo.
- **Avísame cuando vuelva**: el comprador lo pide desde un producto agotado. Cuando vuelve a haber stock, el personal lo ve en «Lo que esperan» y en «Por avisar».
- **Atención**: el comprador escribe una consulta, un pedido grande o un reclamo. Ventas lo ve en «Atención a clientes», con un contador en el menú, y responde. La respuesta le aparece al comprador en «Mi atención».

### 15.4 Mensajes de WhatsApp y «Por avisar»

Se mantuvo el envío con enlaces `wa.me`: el mensaje sale desde el WhatsApp del celular o de la computadora de quien atiende. Iniciar la sesión de WhatsApp dentro del sistema exige la API oficial de WhatsApp Business, una cuenta verificada y un costo por mensaje. Queda como mejora futura.

- **Plantillas de mensajes**: cada mensaje del sistema tiene un texto editable con variables (`{cliente}`, `{pedido}`, `{saldo}`…) y «Volver al texto original». Si falta una variable obligatoria, el cambio no se guarda. Todos los botones de WhatsApp usan la plantilla del negocio.
- **Por avisar**: junta a quién le falta un mensaje, con el texto ya escrito:
  - cobros por vencer;
  - pedidos listos o en camino;
  - productos que volvieron;
  - descuento de cliente fidelizado;
  - ofertas y cupones vigentes, solo para quien aceptó recibirlos.

  «Mandar por WhatsApp» abre el mensaje y lo registra como enviado; «Omitir» lo saca de la lista.

### 15.5 Cómo va tu negocio y Mi cuenta

**Cómo va tu negocio** responde, para el dueño y para Finanzas, «¿cómo me fue?». Muestra:
- vendido, cobrado y por cobrar del mes, con lo vencido;
- un gráfico de los últimos 12 meses, con su tabla;
- lo más vendido y los mejores clientes de los últimos 30 días;
- los productos sin movimiento;
- un resumen del mes listo para mandar por WhatsApp.

**Mi cuenta**, para todos los perfiles:
- las sesiones abiertas, con el dispositivo de cada una;
- cerrar una sesión, las demás o todas;
- cambiar la contraseña.

El comprador, además, puede:
- activar o quitar las ofertas por WhatsApp. Se guarda la fecha del consentimiento, y la ficha del cliente lo muestra;
- **cancelar una solicitud o cotización que todavía no es pedido**. Si se cancela y se confirma al mismo tiempo, solo una de las dos queda;
- **eliminar su cuenta**, con su contraseña y una página que explica qué se borra:
  - sin compras, se borran sus datos;
  - con compras, la ficha de cliente se conserva como registro de la venta, pero ya sin acceso.

### 15.6 Una sola app para todos los perfiles

La app Android dejó de ser solo del repartidor. Se rehízo en **Jetpack Compose** con los colores de la web, y cada cuenta ve lo que le dan sus permisos:

| Perfil | Pestañas |
|---|---|
| Comprador | Tienda, Mi selección, Mis pedidos, Cuenta |
| Personal (ventas, finanzas, almacén, producción, administración) | Inicio, Buscar, Secciones, Cuenta |
| Repartidor | Reparto, Buscar, Cuenta |
| Sin cuenta | Tienda, Mi selección, Cuenta |

Por qué se recorre más fácil que la web en el celular:
- **Barra inferior fija.** Cada pestaña guarda su historial.
- **Inicio con lo urgente.** Cifras del día y «Necesita tu atención», con cuántos casos hay de cada cosa.
- **Un buscador.**
- **Todo enlazado.** Del pedido se va al cliente y a la cotización. Del cliente se puede llamar, escribir por WhatsApp o ver el mapa.
- **Deslizar para actualizar.**

El reparto sin señal del Sprint 3 sigue igual: captura en Room, fotos privadas, envío al volver la red.

**Cómo se verificó:**
- **Pruebas de la app:** 57.
  - 40 anteriores;
  - 11 de qué ve cada perfil, de la selección y de la validación de la recepción;
  - 6 recorridos que dibujan las pantallas reales con Robolectric contra la API local con el escenario de demostración, y guardan las capturas de `Evidencias_Sprint6/app/`.
- **Errores encontrados:** dos, corregidos antes de subir. El tamaño de página que la API no acepta y las existencias paginadas.
- **Pendiente:** la prueba en un teléfono físico.

### 15.7 Qué no se hizo y por qué

No se agregaron estas funciones:
- la carga de productos desde la tienda, porque se hace en el catálogo del personal;
- precios en dólares;
- la tienda en inglés;
- sucursales.

Se dejaron fuera por alcance: el negocio vende en bolivianos, en un solo local y a clientes de la zona.

Capturas: `Evidencias_Sprint6/s6-58` a `s6-78` (web) y `Evidencias_Sprint6/app/app-01` a `app-21` (app).

## 16. Prueba completa desde el navegador y la app contra la API real (web v6.1.13, app v6.1.1)

Con la base vacía, se recorrió toda la web con cada perfil, en escritorio y en celular, y la app contra la API real. Lo que se encontró y se corrigió:
- **Pedido al contado sin condición.** Cobranza lo mostraba «sin condición acordada» y no se podía despachar aunque estuviera pagado. Desde la API v6.1.19 la condición la registra la misma confirmación (sección 18).
- **Ficha del pedido:** muestra arriba los descuentos y el «Total a pagar». La cotización muestra el cupón que pidió el cliente.
- **Crear cuenta desde «Mi selección»:** la sesión queda abierta y vuelve a la solicitud.
- **Celular:** «Stock bajo» y el inicio del comprador ya no se desplazan de lado.
- **Textos:** estados en palabras («Pendiente de acuerdo», «Fabricación · confirmada») y «unidades» en plural.
- **Producción y almacén:** planificar una orden ya no ofrece animales rechazados, y control de frío propone la cámara del lote.
- **App:** el repartidor registra la recepción en la pantalla de captura y la cola la envía (la nota de venta sale sola y el seguimiento marca «Entregado»). El comprador pide la cotización con el botón. Una cotización en revisión muestra el precio de referencia en vez de Bs 0,00.

## 17. Catálogo sin señal para la dueña (API v6.1.18, web v6.1.14, app v6.1.2)

En la app, la dueña crea productos y cambia datos, precio y fotos sin conexión. Los cambios se guardan en el teléfono y se suben solos al volver la señal.

Reglas para que nada se pise:

| Caso | Qué hace el sistema |
|---|---|
| Precio escrito sin señal | Rige desde que llega al servidor, **nunca hacia atrás**: lo ya cotizado o vendido no cambia. También desde la web, una hora pasada rige desde que se guarda |
| El mismo envío llega dos veces | Cada cambio lleva una clave única: se aplica una sola vez |
| Otra persona cambió lo mismo mientras tanto | No se pisa. La app muestra «lo que pusiste», «cómo está ahora» y «cómo estaba», y la dueña elige cuál queda. Los campos que solo cambió uno se juntan solos |
| El cambio esperó más de 12 horas | Se pide confirmar antes de aplicarlo |
| Producto nuevo con foto | La foto nunca sube antes que su producto |
| La web edita un producto que cambió la app | Avisa quién lo cambió y a qué hora, y muestra cómo está ahora |
| Ventas cotiza una solicitud vieja | Ve «Cambió el precio desde que el cliente pidió», con el precio de antes y el de ahora |

En la web, el historial de precios marca los que llegaron desde la app: «Sin señal · escrito en la app · subido por Lucía Méndez». «Corregir» solo aparece en un precio que todavía no empezó; uno que ya rige se reemplaza con otro.

**Cómo se verificó:**
- **API:** 17 comprobaciones nuevas (SIN SEÑAL 1–17).
- **Web:** 3 comprobaciones nuevas (WEB 119–121) y un recorrido con el navegador, 14 de 14.
- **App:** 13 pruebas en `CatalogoSinSenalTest` y el recorrido `duenaCatalogoSinSenal`.
- **Emulador Android:**
  - cambiar el chorizo y tomarle una foto sin señal; al volver la señal se subieron solos;
  - el chicharrón se cambió en el teléfono y en la web a la vez; la app pidió decidir y quedó el de la dueña.

Capturas: `Evidencias_Sprint6/s6-79` a `s6-81` (web) y `Evidencias_Sprint6/app/app-25` a `app-29` (app).

## 18. Correcciones del recorrido completo (API v6.1.19, web v6.1.15–v6.1.16, app v6.1.3)

| Lo que se vio | Qué hace ahora |
|---|---|
| Un pedido al contado quedaba «sin condición acordada» si no se confirmaba desde la web | La confirmación registra la condición de contado en la misma operación |
| En Cobranza, el descuento de Bs 12,60 quedaba como un cargo aparte: «Por productos 12,60» y un pago de 107,40 repartido 84 + 23,40 | El descuento se resta del producto que lo tuvo. Un cupón o la fidelización se reparten según lo que debe cada producto. La tabla tiene la columna «Descuento» y el pago se reparte sobre lo que de verdad se debe |
| El margen estimado del pedido no restaba la oferta | Lo resta («Menos descuentos del pedido: − Bs 12,60»); el reporte también |
| Mensajes técnicos o en inglés («The Detalles field is required», «Vigencia del producto seleccionado: …») | Mensajes en castellano con el nombre del campo («Agrega al menos un producto.», «El nombre admite hasta 100 caracteres.») |
| Se podía crear un cupón del 90 % sin aviso | Si el descuento deja algún producto en su costo o por debajo, el sistema los nombra y pide confirmarlo con una casilla |
| La tienda no mostraba los botones de WhatsApp en el servidor | El despliegue recibe `NEGOCIO_WHATSAPP` y los demás datos del negocio |
| La web en producción fuera de Docker daba error 500 al primer formulario | Si `/datos` no se puede escribir, guarda las llaves de sesión junto a la aplicación |
| El teléfono conservaba para siempre una entrega ya confirmada | Al volver a descargar, sale de la lista; la captura sigue en el historial |
| Las pruebas de pantalla de la app necesitaban dos cuentas creadas a mano | Solo necesitan la cuenta `admin` y el escenario de demostración: crean su dueña y su compradora y preparan la entrega del repartidor |

**Cómo se verificó:**
- **API:** 804 comprobaciones (12 nuevas, CORRECCIONES 1–12).
- **Web:** 124 comprobaciones (WEB 122–124) y un recorrido con el navegador, 10 de 10.
- **App:** 74 pruebas, 0 omitidas. Las pruebas de pantalla pasaron dos veces seguidas, con una base vacía y solo el escenario de demostración.

Capturas: `Evidencias_Sprint6/s6-82` a `s6-84`.

## 19. Barrido completo de la web fusionada (API v6.1.20, web v6.1.17, app v6.1.4)

Con todo fusionado, un robot recorrió la web con los 9 perfiles y una persona sin cuenta. Siguió cada enlace y revisó cada página en escritorio (1440 px) y en celular (390 px): 1.178 visitas. Buscaba:
- errores 500 y de JavaScript;
- desborde a lo ancho y botones encimados;
- textos en inglés o códigos técnicos;
- páginas lentas.

Después se revisaron las capturas a ojo.

| Lo que se encontró | Qué hace ahora |
|---|---|
| El comprador abría su pedido desde el inicio y veía un error 500: la página leía las plantillas de WhatsApp, que son del personal | Usa el texto original del mensaje; el comprador comparte su seguimiento sin error |
| El inicio decía «Confirmado» a un pedido ya entregado o despachado | Muestra el estado real: «Despachado», «Entregado» |
| El comprador veía en su pedido el total sin el descuento (Bs 67,50), aunque pagó Bs 57,37; la app tampoco mostraba la oferta | La web y la app muestran «Total de productos», «Descuentos» y «Total a pagar», igual que el personal |
| Producción y Almacén veían el pedido de una reserva como enlace, y Finanzas el «Origen COT-…» del pedido; al tocarlo, «No tienes acceso» | Quien no puede abrir la ficha ve el código como texto |
| Los reportes mostraban «PENDIENTE PESAJE», «PREPARADA», «CONTADO» | Estados y modalidades en palabras, en el filtro y en la tabla |
| En el celular, el QR del producto, los botones del seguimiento y los enlaces largos de los mensajes se salían de la pantalla | Se acomodan al ancho del celular |
| La papelera mostraba la cuenta que borró su titular como `eliminada-9b4e…` y ofrecía restaurarla | Dice «Cuenta eliminada por su titular» y no se restaura, porque sus datos personales ya se borraron (RNF17) |

**Cómo se verificó:**
- **API:** 1 comprobación nueva en «Mi cuenta» y CORRECCIONES 13.
- **Web:** WEB 125–127.
- **App:** una prueba nueva del total a pagar.
- **Navegador:** recorrido de cada corrección, 13 de 13, y el mismo total para el comprador y para Ventas.
- **Robot:** al repetir el barrido, sin errores 500, sin enlaces sin acceso y sin desborde en las páginas corregidas.

Capturas: `Evidencias_Sprint6/s6-85` a `s6-88`.

## 20. Filtros y paginación en todas las listas (API v6.1.21, web v6.1.18)

**Observación.** Varias tarjetas con listas no tenían filtros ni paginación: auditoría y productos sí, pero pesajes, entregas, rutas, control de frío, avisos, promociones, recordatorios y casi todas las listas dentro de una ficha no. Con meses de uso esas listas crecen y cuesta encontrar un registro.

**Qué se hizo.** Toda lista de la web tiene ahora la misma barra arriba y la misma paginación abajo.
- **Barra común:**
  - búsqueda, que no distingue tildes ni mayúsculas;
  - los desplegables que tienen sentido en esa lista (estado, modalidad, tipo, evaluación…);
  - fechas «Desde» y «Hasta» cuando el registro tiene fecha;
  - registros por página (10, 20, 50 o 100);
  - «Limpiar», que vuelve a la lista completa.
- **Búsqueda sin resultados:** dice «Nada coincide con los filtros», para no confundirla con una lista vacía.
- **Listas que crecen sin límite** (transportes, rutas, entregas, conflictos de recepción, control de frío, órdenes de producción, pesajes, entradas y movimientos de stock): filtran en la API, que solo devuelve la página pedida. Un rango de fechas al revés se rechaza con un mensaje claro.
- **Listas cortas** (avisos, atención, promociones, por producir, clientes fidelizados, recordatorios, «Por avisar», plantillas, tipos de cliente, stock bajo): la API las entrega completas y la web las filtra y pagina.
- **Listas dentro de una ficha.** Se filtran y paginan cada una por su lado, sin mover las demás. Al buscar, la página vuelve a esa misma lista. Son:

| Ficha | Listas |
|---|---|
| Producto | lotes, pedidos, órdenes de producción |
| Lote | dónde está, a dónde fue, usado en producción, incidencias |
| Cliente | pedidos; en cobranza, cargos y pagos |
| Pedido | señas, historial de condición, garantías |
| Cámara | lotes |
| Orden de producción | resultados, consumos, previsiones |
| Animal | controles |
| Producto (precios) | vigencias de precio |
| Estado de cuenta | movimientos, pedidos con saldo |
| Mi cuenta | sesiones |
| Cómo va tu negocio | «Sin movimiento» |

- **Otras pantallas:** los resultados de un reporte y los de «Buscar» también se paginan.
- **Celular e impresión:** en celular la barra ocupa el ancho de la pantalla; al imprimir no aparece.

**Qué no lleva barra, a propósito:**
- las líneas de un documento (pedido, cotización, nota de venta, recibo): se leen completas;
- los formularios;
- los resúmenes de 6 a 10 filas del inicio y de «Cómo va tu negocio», que ya enlazan a su lista completa.

**Verificación.**
- **API:** 7 comprobaciones nuevas.
  - Buscar un transporte por placa trae solo ese vehículo, y el filtro de estado separa los inactivos.
  - Los 9 listados aceptan búsqueda y cuentan solo lo que coincide.
  - Un rango de fechas al revés se rechaza; uno válido se acepta.
  - Cada fila devuelta cumple el estado o la modalidad pedidos.
- **Web:** 6 comprobaciones nuevas.
  - Los filtros se leen de la dirección y conservan los demás datos (el cliente elegido, el tipo de reporte).
  - Un tamaño de página raro vuelve a 20.
  - Pedir una página que no existe muestra la última.
  - Las listas de una ficha no se mezclan entre sí.
  - Las fechas se comparan en días de Bolivia.
- **Robot en el navegador:** abre cada lista (también las de las fichas y las del comprador) y comprueba que tiene barra y paginación. Busca un texto que no existe y comprueba que aparecen «Nada coincide» y «Limpiar». Pasa a la página 2 y comprueba que conserva el tamaño elegido. Comprueba que filtrar los lotes de un producto no vacía sus pedidos.

Capturas: `Evidencias_Sprint6/s6-89` (entregas con su barra), `s6-90` (las tres listas de la ficha de un producto), `s6-91` (lote) y `s6-92` (celular).
