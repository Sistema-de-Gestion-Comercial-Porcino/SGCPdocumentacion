# SGCPdocumentacion

Documentación del Sistema de Gestión Comercial Porcino: requerimientos, modelado UML, mockups, definiciones del sistema y planificación de sprints. El código vive en los otros tres repositorios de la organización.

El índice completo de la entrega está en [LEEME.md](LEEME.md).

## Equipo

- Dario Haziel Tambo Parra · Desarrollador
- Angel Sebastian Eguez Mur · Desarrollador
- Sofia Cuellar Roca · Product Owner
- Victor Manuel Manrique Arancivia · Scrum Master

## Repositorios del proyecto

| Repositorio | Contenido |
|---|---|
| [SGCPapi](https://github.com/Sistema-de-Gestion-Comercial-Porcino/SGCPapi) | API ASP.NET Core 10 con EF Core y MySQL 8 |
| [SGCPuiweb](https://github.com/Sistema-de-Gestion-Comercial-Porcino/SGCPuiweb) | Web ASP.NET Core MVC, consume la API |
| [SGCPuimovil](https://github.com/Sistema-de-Gestion-Comercial-Porcino/SGCPuimovil) | Aplicación Android en Kotlin |
| SGCPdocumentacion | este repositorio |

## Contenido

| Carpeta | Qué hay |
|---|---|
| `00_Definicion/` | Reglas del sistema, catálogo de casos de uso, matriz de trazabilidad, guías de ejecución y verificación |
| `01_Proyecto_de_Sistemas/` | BPM verticales |
| `02_Ingenieria_de_Software/` | Modelos UML, diagramas y diccionario de clases |
| `04_Mockups_Balsamiq/` | 72 pantallas editables de web y Android |
| `05_Feria/` | Animación 3D del SGCP para la feria del 2 de diciembre: un solo HTML que se abre sin internet; sus fuentes y `armar.py` están en `fuente/` |
| `99_Herramientas/` | Utilidades de apoyo |

Documentos de referencia para quien retome la implementación:

- [Cómo ejecutar el sistema](00_Definicion/Como_ejecutar_el_sistema.md) · levantar API, web y Android en orden
- [Levantar con Docker](00_Definicion/Levantar_con_Docker.md) · la base en contenedor, con operación diaria, reinicio limpio y solución de fallas
- [Cambio a MySQL](00_Definicion/Cambio_a_MySQL.md) · qué se cambió al dejar SQL Server y las tres trampas de MySQL
- [Errores encontrados en el Sprint 1](00_Definicion/Errores_encontrados_Sprint1.md) · defectos corregidos, con su causa
- [Método de verificación](00_Definicion/Metodo_de_verificacion.md) · cómo se comprueba que funciona

## Control de versiones

Formato `vMAYOR.MENOR.PARCHE`, donde **MAYOR es el número de sprint**:

| Posición | Significado | Ejemplo |
|---|---|---|
| MAYOR | número de sprint. `0` es el trabajo anterior a la primera entrega | `v2.4.0` pertenece al Sprint 2 |
| MENOR | número de parte del reparto: P1, P2, P3 o P4 | `v2.1.0` es la parte 1 del Sprint 2 |
| PARCHE | corrección sobre esa misma parte, sin agregar funcionalidad | `v2.1.1` |

Los cuatro repositorios comparten MAYOR y MENOR, porque el sprint y la parte son los mismos para todos; el PARCHE avanza por separado en cada repositorio.

**La etiqueta de cierre de un sprint es `vN.4.0`**, la versión del commit de P4, que es siempre el último. Desde el Sprint 2 no se crea `vN.0.0`: quedaría por detrás de versiones ya entregadas. El Sprint 1 conserva su `v1.0.0` porque se entregó en un solo bloque.

Cada versión de la tabla tiene su etiqueta en git, así que `git show v1.0.0` muestra el estado exacto de esa fila. **La etiqueta se crea después del commit**, nunca antes, o apunta al estado anterior:

```bash
git commit -m "v1.0.0 - Sprint 1"
git tag -a v1.0.0 -m "Sprint 1 entregado"
git push origin main --follow-tags
```

En la columna *Cambio*, los prefijos son fijos para que la tabla se pueda leer de un tirón: `Corrección:`, `Documentación:`, `Infraestructura:`, o nada cuando es funcionalidad nueva. Si el cambio llegó por una rama, la fila termina en `(PR #n)`; la rama en sí no se anota, porque git ya la guarda en el commit de fusión.

Desde `v1.0.0` el prefijo es `v` sin punto, que es la convención y lo que admite una etiqueta de git. Las filas anteriores se conservan como se escribieron.

### Historial

Más reciente arriba.

| Versión | Fecha | Sprint | Cambio | Autor |
|---|---|---|---|---|
| v6.1.3 | 2026-12-18 | 6 | «Caseros» pasa a llamarse «Clientes fidelizados» en la sección 9 y en las capturas `s6-20` a `s6-30` (rehechas; `s6-28-clientes-fidelizados.png`). | Dario Haziel Tambo Parra |
| v6.1.2 | 2026-12-18 | 6 | Sección 9 de `00_Definicion/Observaciones_defensa_Sprint6.md`: cuándo se emite la nota de venta en una venta a crédito (al entregar, con lo pagado a cuenta, el saldo y el reconocimiento de deuda; Ley 843 art. 4 a), venta en mostrador, «Caseros», activación del portal con código de un solo uso y por qué no basta el CI o el teléfono, tipos de cliente para conocer al cliente objetivo y tabla de campos obligatorios y opcionales del cliente. Requisitos RF32–RF35 y RNF12. Capturas `Evidencias_Sprint6/s6-20` a `s6-30`. | Dario Haziel Tambo Parra |
| v6.1.1 | 2026-12-17 | 6 | Numeración automática y velocidad (sección 8 de `00_Definicion/Observaciones_defensa_Sprint6.md`): recibos `REC-…` y lotes `LOT-…` puestos por el sistema, comprobante del banco opcional, cobro en un clic desde el pedido, pagos sin duplicados, requisitos RF30, RF31, RNF10 y RNF11, medición antes y después con 1.200 pedidos, capturas `s6-15` a `s6-19`. | Dario Haziel Tambo Parra |
| v6.1.0 | 2026-12-17 | 6 | Observaciones de la defensa (`00_Definicion/Observaciones_defensa_Sprint6.md`): cambio hecho por cada observación, qué hace el sistema automáticamente, respuestas de teoría (caso de uso, actor, include/extend, RF/RNF, PESTEL, ciclo de vida), 15 casos de uso agrupados en 8 procesos con diagrama include/extend, RF22–RF29 y RNF07–RNF09, despliegue, guion de demostración y 14 capturas de evidencia. | Dario Haziel Tambo Parra |
| v5.3.2 | 2026-12-16 | 5 | Evidencias de prueba en la web de la eliminación de registros (7 capturas) y de los documentos comerciales (28 capturas: nota de venta, recibo y estado de cuenta), tomadas con la base vacía y todos los datos cargados desde los formularios, con las correcciones de la API #42 y la web #37. Cada carpeta tiene su `LEEME.md` con qué demuestra cada captura y cómo repetir la prueba. | Dario Haziel Tambo Parra |
| v5.3.1 | 2026-12-15 | 5 | Documentación final de documentos comerciales sin valor fiscal: nota de venta, recibo y estado de cuenta, con reglas de numeración, permisos y evidencias de prueba. | Sofia Cuellar Roca |
| v5.3.0 | 2026-12-15 | 5 | Documentación de eliminación de registros: guía de borrado físico, papelera y restauración, con evidencias previstas de mensajes y permisos. | Sofia Cuellar Roca |
| v5.1.32 | 2026-12-15 | 5 | Informe final para imprimir (51 páginas): solo el BPMN propuesto (TO-BE), por tramos, uno por hoja (letra impresa de 3 a 6,6 pt en lugar de 1 pt); casos de uso antes que la arquitectura; sin el BPMN actual, el DER, las capturas ni la sección de verificación automática. Introducción y problema en lenguaje sencillo; sección 8 con el aporte de cada integrante a los repositorios. Fragmentos de código de Builder, Factory Method y Strategy actualizados a main. Planilla regenerada con los PR del 15-dic (105 PR, 477 commits). | Dario Haziel Tambo Parra |
| v5.2.0 | 2026-12-14 | 5 | Cámaras y evidencias de prueba de Sebastián: guía `00_Definicion/Camaras_y_ubicaciones.md` (qué es una cámara, cómo se calcula la ocupación, cómo se migraron los textos de ubicación y qué pasa con el control de frío) y la carpeta `00_Definicion/Evidencias_Pendientes_Sprint5/Sebastian/` con las capturas de pesaje por unidad, orden de producción, cámaras y buscador y un `LEEME.md` que dice qué demuestra cada una. | Angel Sebastian Eguez Mur |
| v5.1.31 | 2026-12-14 | 5 | ASA1 sin las aclaraciones «anteriormente SGCC» (portada y siglas) y documentos de patrones con los quince casos de uso vigentes en lugar de doce; entregable 3 rearmado. Paginación e índices sin cambios. | Dario Haziel Tambo Parra |
| v5.1.30 | 2026-12-14 | 5 | Nombre SGCP en todos los diagramas: los .mdj, el DER y sus PNG decían SGCC; se reexportaron los PDF afectados y el PDF conjunto (ahora `Diagramas_SGCP_Completo.pdf`, 84 páginas) y se renombraron los archivos *_SGCC. Patrones creacionales corregido (texto y nombre) y entregable 3 rearmado con los índices intactos. Planilla: sprint 5 y sus tareas terminados, columna «Esta.» de la hoja 7 en Hecho/Futuro, versiones reales en la hoja 6 e incidencias cerradas. Informe final: estado final de cada RF y redacción de la sección 3 corregida. | Dario Haziel Tambo Parra |
| v5.1.29 | 2026-12-14 | 5 | Informe final impreso del Proyecto integrador (52 páginas, carta vertical, APA 7) en lugar de la guía de rutas anterior: reúne los cuatro entregables con las tablas de RF/RNF y MoSCoW del ASA1, casos de uso general, BPMN AS-IS y TO-BE (cada diagrama con una tabla legible de su contenido), clases, DER, secuencia de CU09, los siete patrones con su código de `main`, implementación con 418 + 46 comprobaciones y capturas de la web, la planilla de sprints impresa (resumen, planificación, Sprint Backlog del formato, distribución, control e incidencias), matriz de coherencia RF→CU→sprint→sistema y la organización real del equipo; Excel de sprints actualizado al 14 dic (94 PR, 307 commits). Generador en `99_Herramientas/informe_final_20261214/`. | Dario Haziel Tambo Parra |
| v5.1.28 | 2026-12-14 | 5 | Enunciado de la parte de Sofía, en lugar de la eliminación ya fusionada: documentos comerciales sin valor fiscal (nota de venta numerada y anulable con importe en letras, recibo de pago o de seña y estado de cuenta del cliente con saldo corrido), más la documentación pendiente de la eliminación, en 8 PR y 59 commits, con maqueta de la nota de venta, reglas de emisión, permisos y pruebas en la web; explica por qué no se emite una factura (SIAT en línea desde octubre de 2026): `Reparto_del_SGCP/Sprint5/Enunciado_Documentos_Comerciales_Sofia.docx` (y `.pdf`), fuente en `Reparto_del_SGCP/fuentes/` y generador en `99_Herramientas/documentos_sofia/`. | Dario Haziel Tambo Parra |
| v5.1.27 | 2026-12-11 | 5 | Enunciado de los seis pendientes de la revisión del 11 dic (pesaje por unidad, cámaras y buscador, errores con detalle, orden de producción, eliminación física y lógica en todo el sistema, tablero comercial) repartido entre Sebastián, Sofía y Victor en 28 PR y siete turnos, con cada commit definido, comprobación por comandos y prueba obligatoria en la web: `Reparto_del_SGCP/Sprint5/Enunciado_Pendientes_SGCP.docx` y `.pdf`, fuente en `Reparto_del_SGCP/fuentes/`. Maqueta del tablero (`Maqueta_Tablero_CRM_SGCP.png`) y herramientas en `99_Herramientas/pendientes_sgcp/` (`enunciado.py`, `md_a_docx.py`, `maqueta_tablero.py` y `comprobar.py`, que mide el avance de cada uno). Entregable 4 regenerado con los commits y PR al 11 dic. | Dario Haziel Tambo Parra |
| v5.1.26 | 2026-12-09 | 5 | BPM vertical propuesto rehecho con un carril por perfil (Comprador, Ventas, Finanzas, Propietario, Superadministrador, Administrador, Producción, Almacén y Repartidor); el sistema no es actor: sus pasos van en verde («En SGCP: …») en el carril de quien los dispara. BPMN horizontal propuesto con el mismo flujo (tareas de servicio y de usuario, compuertas exclusivas y eventos de enlace). Ambos se generan con `99_Herramientas/bpm_vertical_sgcp.py` y `bpmn_horizontal_sgcp.py` y se exportan con `render_mdj`. BPM y BPMN actuales con la línea de recorrido aclarada. Excel de formato y entregable 4 con SGCP y nueve actores; ASA1 v1.7 con los perfiles separados. | Dario Haziel Tambo Parra |
| v5.1.25 | 2026-12-01 | 5 | Tareas finales de Ingeniería de Software completas en `02_Ingenieria_de_Software/Tareas_finales/`: el ASA1 (Word y PDF) vive solo ahí, sin la copia de la raíz; entregable 3 en un solo PDF (`Patrones_de_Diseno_SGCP.pdf`, 70 páginas: creacionales, estructurales y de comportamiento); entregable 4 con las hojas «6 Perfil» y «7 Requerimientos» de `Formato Proyecto - SGCP Actualizado.xlsx` (`99_Herramientas/integrador_20261129/anexar_formato.py`); guía del proyecto integrador y enlaces de `LEEME.md`, `Indice_entrega.md` y `Fuentes_vigentes.md` con las carpetas reordenadas (`EntregaDiagramas/`, `PDFDiagramas/`). | Dario Haziel Tambo Parra |
| v5.1.21 | 2026-11-30 | 5 | Cardinalidades alineadas con los índices únicos de SGCPapi (vigentes desde el 7 nov): una seña por pago (`retiene`), una aplicación por seña (`aplica_sena`), un cargo por detalle (`detalla`), un comprobante por pedido (`factura`), una entrega por pedido (`se_entrega`), un pesaje por lote (`pesa_lote`) y una entrada por lote (`ingresa_lote`). Pasan de 0..* a 0..1 en el DER (hojas 0, 2, 3, 5, 6 y 7) y en el diagrama de clases; diccionario y PDF de clases regenerados. `Diagramas_SGCP_Completo.pdf` vuelto a unir desde los 84 PDF individuales, como hace `pdfs.py`: baja de 39 MB a 2,3 MB (v5.1.18 y v5.1.19 lo habían inflado al reemplazar la página 17 por separado). | Dario Haziel Tambo Parra |
| v5.1.20 | 2026-11-30 | 5 | Animación 3D de la feria en `05_Feria/` (`Animacion_SGCP_Feria.html`, un solo archivo con three.js r162 y el logo embebidos; se rearma con `python3 -I 05_Feria/fuente/armar.py`). `.gitignore` para `__pycache__/` y los registros locales de herramientas. | Dario Haziel Tambo Parra |
| v5.1.19 | 2026-11-30 | 5 | Diagrama de clases con `inicioFalla: DateTime[0..1]` en ControlFrio (migración InicioFallaFrio de SGCPapi); caja agrandada y asociación con Entrega reajustada. Diccionario de clases regenerado (también `vigenteHasta [0..1]` de Cotizacion, que ya estaba en el modelo). PDF de clases y página 17 del PDF conjunto actualizados. | Dario Haziel Tambo Parra |
| v5.1.18 | 2026-11-30 | 5 | DER con el atributo `inicio_falla` de CONTROL_FRIO (migración InicioFallaFrio de SGCPapi, 27 nov): hoja 5 y vista general regeneradas con `99_Herramientas/der_20261117`. Nota del diagrama de clases corregida: SeguimientoCobro ya existe en la API; PDF de clases y página 17 del PDF conjunto actualizados. | Dario Haziel Tambo Parra |
| v5.1.17 | 2026-11-29 | 5 | ASA1 con quince casos de uso (antes decía doce; se suman CU02, CU04 y CU15 a la lista de requerimientos funcionales y fila 1.6 del historial). PDF del ASA1 y de Patrones creacionales regenerados con la numeración nueva. | Dario Haziel Tambo Parra |
| v5.1.16 | 2026-11-29 | 5 | PDF de las tareas finales (Elección de la metodología ágil y Proyecto integrador final), exportados desde ONLYOFFICE. | Dario Haziel Tambo Parra |
| v5.1.15 | 2026-11-29 | 5 | Tareas finales de Ingeniería de Software en `02_Ingenieria_de_Software/Tareas_finales/`: `Eleccion_metodologia_agil_SGCP.docx` (Scrum, XP y Crystal Clear comparadas; se elige Scrum con prácticas de XP), `Proyecto_integrador_final_SGCP.docx` (guía que une los cuatro entregables) y `Gestion_Sprints_SGCP.xlsx` (planificación, distribución, ejecución con los PR y commits reales, y control). Herramientas en `99_Herramientas/metodologia_20261129/` y `99_Herramientas/integrador_20261129/`. | Dario Haziel Tambo Parra |
| v5.1.14 | 2026-11-29 | 5 | Numeración nueva de casos de uso llevada a todo el repositorio: guía del Sprint 1, estados y revisiones de sprint, ASA1, Agilidad en acción, los tres documentos de patrones, mockups de Balsamiq y su índice, y el historial de este README. Solo cambia el texto de los docx (portada, índice y estilos intactos). PDF regenerados con LibreOffice: guía del Sprint 1, ASA1 de `PDFentrega` y patrones estructurales y de comportamiento. Herramienta: `99_Herramientas/casos_uso_20261129/renumerar_textos.py`. Enunciados de las tareas finales (Elección de la mejor metodología ágil y Proyecto integrador final) en `02_Ingenieria_de_Software/Tareas_finales/`. | Dario Haziel Tambo Parra |
| v5.1.11 | 2026-11-29 | 5 | Casos de uso numerados de arriba hacia abajo en el orden del diagrama (CU01–CU15), sin mover ningún elemento. Se renombraron los 52 diagramas por caso y sus 52 PDF de revisión, y se regeneraron las exportaciones y `Diagramas_SGCP_Completo.pdf`. Actores ajustados a los accesos definitivos: Administrador consulta Gestión de costos (CU07) y el Responsable de entrega ya no consulta Productos (CU06). Catálogo de casos de uso y matriz de trazabilidad con la equivalencia anterior; nuevo `00_Definicion/Accesos_por_rol.md`. Herramienta: `99_Herramientas/casos_uso_20261129/renumerar.py` | Dario Haziel Tambo Parra |
| v5.1.2 | 2026-11-25 | 5 | Corrección de la guía del Sprint 2 tras revisión: historia del control de frío coherente (la Cámara 1 falló la noche antes del consumo; el lomo y el jamón en Cámara 2), cantidad del jamón por pesaje y venta sin pedido, por qué fabricar no genera cargo de servicio, el pedido de lomo separado del jamón, animal rechazado no rehabilitable, y sección 6.2 con tres decisiones abiertas de la API (reingreso de animal, liberar derivado, baja por merma); pasos numerados automáticamente (53) | Dario Haziel Tambo Parra |
| v5.1.3 | 2026-11-26 | 5 | Casos de uso del Sprint 5 sobre la disposición manual del diagrama (sin mover nada): CU10 suma Incidencias, CU11 Pedidos por preparar, CU12 Seguimiento; Finanzas se asocia con CU05, CU09, CU06 y CU14 (V-1) y Responsable de entrega con CU11 por el control de frío de entregas (S-1); PNG y copia de Entrega actualizados | Dario Haziel Tambo Parra |
| v5.1.4 | 2026-11-26 | 5 | Guía del Sprint 2 verificada de punta a punta en base vacía (53 de 53 pasos en la web y contra la API): estados como los muestra la web, control sanitario con la fecha actual (no futura), frío sobre un Lote, Almacén solo consulta Sanidad, acción de auditoría como la muestra la pantalla, y paso de respaldo y restauración con los scripts de V-3 | Dario Haziel Tambo Parra |
| v5.1.7 | 2026-11-27 | 5 | Guía del Sprint 2 con los perfiles reales (Administrador, Propietario y Ventas en lugar de la cuenta del equipo de desarrollo) y los pasos de la revisión a mano: filtro de Sanidad, rechazo que no se repite, apto → rechazado con motivo, consumo irreversible (la orden ya no se anula), Pedidos por preparar compacto, retiro en el local atendido por Ventas, a domicilio solo repartidor y frío de una cámara completa con hora de inicio (58 pasos, recorridos en la web sobre base nueva). Casos de uso: Administrador → CU09 y documentación de CU09, CU10, CU11 y CU13, sin mover la disposición manual. | Dario Haziel Tambo Parra |
| v5.1.1 | 2026-11-25 | 5 | Documentación: guía «Prueba integral del Sprint 2 del SGCP» en Word (APA), en `00_Definicion/Prueba_integral_Sprint2_SGCP.docx`: 50 pasos por perfil para RF-04, RF-18, RF-17, RF-20, RNF-03 y RNF-06 con el resultado esperado de cada uno, matriz de cumplimiento, pendientes y guion corto de la demostración; generador en `99_Herramientas/sprint2_20261125/` | Dario Haziel Tambo Parra |
| v5.1.0 | 2026-11-25 | 5 | Documentación: revisión integral de los sprints contra el código y reparto final entre tres integrantes (`00_Definicion/Revision_integral_y_reparto_final.md`); CU08 alineado con SGCPapi: secuencia, colaboración y actividad nombran `POST cotizaciones/solicitudes` y `PUT cotizaciones/{id}/solicitud`, objetos de CU08 con el permiso `cotizaciones.solicitar`, `Cotizacion.vigenteHasta` 0..1 (opcional en BORRADOR) en todos los modelos; PDF de CU08 y de clases regenerados con `render_mdj`; script en `99_Herramientas/cu05_20261125/` | Dario Haziel Tambo Parra |
| v4.1.10 | 2026-11-23 | 4 | Documentación: dinámica «Agilidad en acción» de la Clase XXVIII resuelta con el SGCP (12 principios con ejemplos del proyecto, matriz de análisis, simulación de dos sprints con el cambio a QR y móvil, tribunal ágil, reflexión y factores humanos) en Word (APA), en `02_Ingenieria_de_Software/Dinamicas/`; generador en `99_Herramientas/agilidad_20261123/` | Dario Haziel Tambo Parra |
| v4.1.9 | 2026-11-20 | 4 | Documentación: se agregan la especificación de requerimientos ASA1 (Word y PDF), la lista de integrantes y el ZIP de entrega de SGCPapi de Web III | Dario Haziel Tambo Parra |
| v4.1.8 | 2026-11-20 | 4 | Documentación: recorrido de pruebas de los sprints 1 a 4 en Word (APA), con las 213 comprobaciones ejecutadas el 20 de noviembre sobre `main` (API contra MySQL 8.4, web y Android), su cruce con los criterios del Backlog y lo que queda sin medir; generador en `99_Herramientas/pruebas_20261120/` | Dario Haziel Tambo Parra |
| v4.1.7 | 2026-11-20 | 4 | Documentación: diagramas alineados con SGCPapi. Clases con los nombres de la API (CondicionPago, Cargo, InsumoProduccion, EvidenciaRecepcion, Recepcion; nuevas Sena y EntradaInventario; sin FaeneoDesposte, FabricacionDerivado ni Ubicacion) y operaciones tomadas de los servicios reales; SeguimientoCobro con sus operaciones de SGCPapi v4.3.0 y estado RESUELTA de Incidencia (v4.3.2). Estados, objetos, mensajes de secuencia/colaboración/actividad, componentes, despliegue y DER (40 entidades, 63 relaciones) rehechos con el modelo nuevo. Casos de extensión numerados CU02, CU04, CU15 con sus diagramas de secuencia, actividad, colaboración y objetos. Balsamiq con el menú real de la web y pantallas de Señas, Rutas, Conflictos de recepción, Auditoría, CU02 y CU04. PDF regenerados con `99_Herramientas/render_mdj` (84 diagramas, sin la exportación de StarUML) | Dario Haziel Tambo Parra |
| v4.1.6 | 2026-11-19 | 4 | Documentación: casos de uso rehechos con un solo actor por rol (Superadministrador, Propietario, Administrador, Finanzas, Ventas, Comprador, Producción, Almacén, Responsable de entrega) y con las secciones del menú en cada caso; roles nuevos llevados a colaboración, secuencias, actividades, objetos, estados y BPMN propuesto; `tipoDocumento` en Cliente | Dario Haziel Tambo Parra |
| v4.1.5 | 2026-11-19 | 4 | Corrección: el PDF de evidencias de `WebIII` (y el que va dentro del ZIP) lleva cada captura de Swagger a página completa en A4; se agrega su fuente `.docx` | Dario Haziel Tambo Parra |
| v4.1.4 | 2026-11-19 | 4 | Documentación: carpeta `WebIII` con el ZIP de entrega de SGCPapi (sin `bin`, `obj` ni `.vs`), el PDF de evidencias y la guía de cumplimiento de la rúbrica | Dario Haziel Tambo Parra |
| v4.1.3 | 2026-11-18 | 4 | Corrección: las guías vigentes (ejecución, Docker, método de verificación, entrega P1 y repartos) usan `dotnet ef ... --context SgcpContext`, necesario desde que SGCPapi tiene también el contexto de SQL Server | Dario Haziel Tambo Parra |
| v4.1.2 | 2026-11-18 | 4 | Documentación: reparto de la tarea «API Integrador» de Web III por integrante, con criterios de la rúbrica, ramas, versiones y plazo interno, en `Reparto_del_SGCP/WebIII_API_Integrador/` | Dario Haziel Tambo Parra |
| v4.1.1 | 2026-11-17 | 4 | Documentación: diagrama entidad-relación en notación de Chen derivado del modelo de clases (41 entidades, 59 relaciones, 259 atributos): vista general y siete hojas por módulo en `.drawio` y PNG, con su generador en `99_Herramientas/der_20261117/` | Dario Haziel Tambo Parra |
| v1.2.0 | 2026-11-14 | 1 | Prueba del APK en un teléfono real (RNF-05): TECNO CK7n con Android 14, acceso correcto por cable y por wifi, con capturas | Angel Sebastian Eguez Mur |
| v4.1.0 | 2026-11-07 | 2, 3 y 4 | Documentación: entrega técnica de la parte de API de P1, decisiones de integración y matriz de reportes propuesta | Dario Haziel Tambo Parra |
| v1.0.1 | 2026-11-07 | 1 | Corrección: el reparto decía seis patrones y la lista oficial tiene siete; el esquema de versiones aclara que MENOR es el número de parte y que la etiqueta de cierre es `vN.4.0` | Dario Haziel Tambo Parra |
| v1.0.0 | 2026-11-06 | 1 | Documentación: reparto del trabajo por sprint e integrante, y convención de versionamiento de los cuatro repositorios | Dario Haziel Tambo Parra |
| v.0.1.0 | 2026-11-06 | 1 | Modelado UML, mockups, definiciones del sistema, planificación del Sprint 1, cambio de motor a MySQL, guía de ejecución y método de verificación | Dario Haziel Tambo Parra |
