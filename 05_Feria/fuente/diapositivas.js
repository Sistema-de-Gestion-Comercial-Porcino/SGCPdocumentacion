// Arma 05_Feria/Exposicion_SGCP_Feria.pptx: diapositivas para exponer el SGCP en la feria.
// Uso: NODE_PATH=<carpeta con node_modules> node diapositivas.js
// Necesita pptxgenjs, react, react-dom, react-icons y sharp (no se guardan en el repositorio).
// Los datos salen del informe final y del documento del caso; las capturas, de Informe_final_figuras.
const path = require("path");
const fs = require("fs");
const pptxgen = require("pptxgenjs");
const React = require("react");
const ReactDOMServer = require("react-dom/server");
const sharp = require("sharp");
const fa = require("react-icons/fa6");

const AQUI = __dirname;
const FERIA = path.resolve(AQUI, "..");
const FIGURAS = path.resolve(FERIA, "../02_Ingenieria_de_Software/Tareas_finales/Informe_final_figuras");
const SALIDA = path.join(FERIA, "Exposicion_SGCP_Feria.pptx");

// Paleta del logo y de la web del SGCP
const THEME = {
  name: "SGCP",
  headFontFace: "Cambria",
  bodyFontFace: "Calibri",
  colors: {
    dk1: "1E2B26", lt1: "FFFFFF", dk2: "0F3B31", lt2: "F5F1E7",
    accent1: "D9733A", accent2: "2E7D5B", accent3: "A9C7B6", accent4: "E9E1D0",
    accent5: "5F7069", accent6: "B5462E", hlink: "2E7D5B", folHlink: "5F7069",
  },
};
const HEX = THEME.colors;
const W = 13.333, H = 7.5, M = 0.6;

async function icono(Comp, color, px = 256) {
  const svg = ReactDOMServer.renderToStaticMarkup(React.createElement(Comp, { color: "#" + color, size: px }));
  const buf = await sharp(Buffer.from(svg)).resize(px, px).png().toBuffer();
  return "image/png;base64," + buf.toString("base64");
}

async function logoCircular() {
  // El logo viene sobre fondo negro: se recorta el círculo y se deja transparente alrededor.
  const archivo = path.join(AQUI, "logo_sgcp_circular.jpeg");
  const { data, info } = await sharp(archivo).greyscale().raw().toBuffer({ resolveWithObject: true });
  let x0 = info.width, y0 = info.height, x1 = 0, y1 = 0;
  for (let y = 0; y < info.height; y++) for (let x = 0; x < info.width; x++) {
    if (data[y * info.width + x] > 45) { x0 = Math.min(x0, x); y0 = Math.min(y0, y); x1 = Math.max(x1, x); y1 = Math.max(y1, y); }
  }
  const lado = Math.min(x1 - x0, y1 - y0);
  const recorte = await sharp(archivo).extract({ left: x0, top: y0, width: lado, height: lado }).resize(800, 800).png().toBuffer();
  const mascara = Buffer.from(`<svg width="800" height="800"><circle cx="400" cy="400" r="398" fill="#fff"/></svg>`);
  const buf = await sharp(recorte).ensureAlpha().composite([{ input: mascara, blend: "dest-in" }]).png().toBuffer();
  return "image/png;base64," + buf.toString("base64");
}

const captura = (n) => path.join(FIGURAS, n);

(async () => {
  const pres = new pptxgen();
  pres.layout = "LAYOUT_WIDE";
  pres.author = "Equipo SGCP";
  pres.title = "SGCP · Sistema de Gestión Comercial Porcino";
  pres.theme = { headFontFace: THEME.headFontFace, bodyFontFace: THEME.bodyFontFace };
  const C = pres.SchemeColor;
  const LOGO = await logoCircular();

  const pie = (oscuro) => [
    { image: { data: LOGO, x: M, y: 6.92, w: 0.34, h: 0.34 } },
    { text: { text: "SGCP · Sistema de Gestión Comercial Porcino", options: {
      x: M + 0.45, y: 6.92, w: 7, h: 0.34, fontSize: 10, color: oscuro ? C.accent3 : C.accent5, valign: "middle", margin: 0 } } },
  ];
  pres.defineSlideMaster({
    title: "CONTENIDO", background: { color: HEX.lt2 }, margin: [0.5, M, 0.7, M],
    objects: [
      { placeholder: { options: { name: "title", type: "title", x: M, y: 0.45, w: W - 2 * M, h: 0.95,
        fontSize: 34, bold: true, color: C.text2, valign: "middle", margin: 0 }, text: "" } },
      ...pie(false),
    ],
    slideNumber: { x: W - M - 0.6, y: 6.92, w: 0.6, h: 0.34, fontSize: 10, color: C.accent5, align: "right" },
  });
  pres.defineSlideMaster({
    title: "OSCURA", background: { color: HEX.dk2 }, margin: [0.5, M, 0.7, M],
    objects: [
      { placeholder: { options: { name: "title", type: "title", x: M, y: 0.45, w: W - 2 * M, h: 0.95,
        fontSize: 34, bold: true, color: C.background1, valign: "middle", margin: 0 }, text: "" } },
      ...pie(true),
    ],
    slideNumber: { x: W - M - 0.6, y: 6.92, w: 0.6, h: 0.34, fontSize: 10, color: C.accent3, align: "right" },
  });
  pres.defineSlideMaster({ title: "PORTADA", background: { color: HEX.dk2 } });

  const sombra = () => ({ type: "outer", color: "0F3B31", blur: 8, offset: 3, angle: 90, opacity: 0.18 });
  const circuloIcono = async (s, Comp, x, y, d, fondo, color, nombre) => {
    s.addShape(pres.shapes.OVAL, { x, y, w: d, h: d, fill: { color: fondo }, line: { type: "none" }, objectName: nombre + " fondo" });
    const p = d * 0.25;
    s.addImage({ data: await icono(Comp, color), x: x + p, y: y + p, w: d - 2 * p, h: d - 2 * p, objectName: nombre });
  };

  // 1. Portada -------------------------------------------------------------
  pres.addSection({ title: "Presentación" });
  let s = pres.addSlide({ masterName: "PORTADA", sectionTitle: "Presentación" });
  s.addImage({ data: LOGO, x: 0.9, y: 1.45, w: 4.4, h: 4.4, objectName: "Logo SGCP" });
  s.addText("FERIA DE PROYECTOS · INGENIERÍA DE SOFTWARE", { x: 6.0, y: 1.35, w: 6.7, h: 0.4, fontSize: 13, bold: true,
    color: C.accent1, charSpacing: 2, margin: 0, isTextBox: true });
  s.addText("Sistema de Gestión Comercial Porcino", { x: 6.0, y: 1.85, w: 6.7, h: 1.7, fontFace: THEME.headFontFace,
    fontSize: 44, bold: true, color: C.background1, margin: 0, valign: "top", isTextBox: true });
  s.addText("Del pedido al cobro, para una chanchería de Santa Cruz de la Sierra", { x: 6.0, y: 3.6, w: 6.7, h: 0.8,
    fontSize: 20, italic: true, color: C.accent3, margin: 0, isTextBox: true });
  s.addText([
    { text: "Dario Haziel Tambo Parra", options: { breakLine: true } },
    { text: "Angel Sebastian Eguez Mur", options: { breakLine: true } },
    { text: "Sofia Cuellar Roca", options: { breakLine: true } },
    { text: "Victor Manuel Manrique Arancivia" },
  ], { x: 6.0, y: 4.65, w: 6.7, h: 1.35, fontSize: 16, color: C.background1, margin: 0, paraSpaceAfter: 2, isTextBox: true });
  s.addText("Universidad del Valle · Diciembre de 2026", { x: 6.0, y: 6.3, w: 6.7, h: 0.4, fontSize: 13,
    color: C.accent3, margin: 0, isTextBox: true });
  s.addNotes("Presentarnos: somos el equipo del SGCP. En una frase: un sistema para que una chanchería de Santa Cruz venda, entregue y cobre sin depender del cuaderno ni de la memoria del dueño.");

  // 2. El problema ---------------------------------------------------------
  pres.addSection({ title: "Problema" });
  s = pres.addSlide({ masterName: "CONTENIDO", sectionTitle: "Problema" });
  s.addText("Hoy la venta vive en el celular y en un cuaderno", { placeholder: "title" });
  const problemas = [
    [fa.FaWhatsapp, "El pedido llega al dueño", "Por WhatsApp o una llamada, en su canal personal."],
    [fa.FaBrain, "El precio, de memoria", "Se acuerda sin mirar cuánto costó reponer la carne ese día."],
    [fa.FaBook, "Todo en un cuaderno", "Lo despachado se anota por orden de salida, no por cliente."],
  ];
  for (let i = 0; i < 3; i++) {
    const x = M + i * 4.1, y = 1.75, w = 3.8, h = 3.15;
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w, h, rectRadius: 0.12, fill: { color: C.background1 },
      line: { type: "none" }, shadow: sombra(), objectName: `Tarjeta ${i + 1}` });
    await circuloIcono(s, problemas[i][0], x + 0.35, y + 0.35, 0.95, HEX.dk2, HEX.lt2, `Icono ${i + 1}`);
    s.addText(problemas[i][1], { x: x + 0.35, y: y + 1.5, w: w - 0.7, h: 0.5, fontFace: THEME.headFontFace, fontSize: 20,
      bold: true, color: C.text2, margin: 0, isTextBox: true });
    s.addText(problemas[i][2], { x: x + 0.35, y: y + 2.05, w: w - 0.7, h: 0.9, fontSize: 16, color: C.text1,
      margin: 0, valign: "top", isTextBox: true });
  }
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: M, y: 5.3, w: W - 2 * M, h: 1.15, rectRadius: 0.12,
    fill: { color: C.text2 }, line: { type: "none" }, objectName: "Consecuencia" });
  s.addText([
    { text: "Resultado: ", options: { bold: true, color: C.accent1 } },
    { text: "el saldo de cada cliente solo se conoce cuando el propio cliente lo reconoce." },
  ], { x: M + 0.4, y: 5.3, w: W - 2 * M - 0.8, h: 1.15, fontSize: 20, color: C.background1, valign: "middle", margin: 0, isTextBox: true });
  s.addNotes("Esta es la causa raíz que encontramos: la venta pasa por el canal personal del dueño, el precio no se compara con el costo del día y el cuaderno no está ordenado por cliente. Por eso nadie sabe cuánto debe cada uno hasta que el cliente lo confirma.");

  // 3. Por qué importa -----------------------------------------------------
  s = pres.addSlide({ masterName: "CONTENIDO", sectionTitle: "Problema" });
  s.addText("En Santa Cruz, equivocarse en el precio cuesta caro", { placeholder: "title" });
  const datos = [
    ["13,3", "Bs/kg", "de diferencia entre el precio mayorista y el del consumidor: la más alta del país (La Paz 7,9; Cochabamba 6,2)."],
    ["26 %", "", "varió el precio en gancho en seis semanas: de 22 a 19 y a 24 Bs (abril–mayo de 2025)."],
    ["42 %", "", "de la carne de cerdo del país sale de Santa Cruz: 53.582 toneladas en 2023."],
  ];
  for (let i = 0; i < 3; i++) {
    const x = M + i * 4.1;
    s.addText([
      { text: datos[i][0], options: { fontSize: 66, bold: true, color: C.accent1, fontFace: THEME.headFontFace } },
      { text: datos[i][1] ? " " + datos[i][1] : "", options: { fontSize: 24, bold: true, color: C.accent1 } },
    ], { x, y: 1.9, w: 3.8, h: 1.3, margin: 0, valign: "bottom", isTextBox: true, objectName: `Cifra ${i + 1}` });
    s.addText(datos[i][2], { x, y: 3.35, w: 3.6, h: 1.6, fontSize: 16, color: C.text1, margin: 0, valign: "top", isTextBox: true });
  }
  s.addText("Con márgenes así de amplios y precios que cambian cada semana, vender sin ver el costo y cobrar sin saber el saldo es perder dinero sin notarlo.", {
    x: M, y: 5.35, w: W - 2 * M, h: 0.9, fontSize: 18, italic: true, color: C.text2, margin: 0, isTextBox: true });
  s.addNotes("Tres datos del documento del caso. El margen de 13,3 Bs por kilo es de mayo de 2025; la variación del 26 % es del precio en gancho entre abril y mayo de 2025; la producción es de 2023.");

  // 4. Condición de diseño -------------------------------------------------
  s = pres.addSlide({ masterName: "OSCURA", sectionTitle: "Problema" });
  s.addText("Nuestra condición de diseño", { placeholder: "title" });
  await circuloIcono(s, fa.FaStopwatch, M, 1.95, 1.25, HEX.accent1, HEX.lt1, "Cronómetro");
  s.addText("«Si cargar un pedido toma más tiempo que anotarlo en el cuaderno, el sistema no se usa.»", {
    x: M + 1.65, y: 1.75, w: 10.4, h: 2.1, fontFace: THEME.headFontFace, fontSize: 32, italic: true, color: C.background1,
    margin: 0, valign: "middle", isTextBox: true });
  s.addText([
    { text: "El riesgo es de adopción, no tecnológico.", options: { bold: true, color: C.accent1, breakLine: true } },
    { text: "Cada pantalla se pensó para que registrar sea más rápido que escribir: el pedido nace de una cotización aceptada y los datos del cliente y del producto ya están cargados." },
  ], { x: M + 1.65, y: 4.35, w: 10.4, h: 1.7, fontSize: 18, color: C.accent3, margin: 0, valign: "top", paraSpaceAfter: 6, isTextBox: true });
  s.addNotes("Esta frase es literal del documento del caso y guió todas las decisiones: si el sistema es más lento que el cuaderno, el dueño vuelve al cuaderno.");

  // 5. Flujo ---------------------------------------------------------------
  pres.addSection({ title: "Solución" });
  s = pres.addSlide({ masterName: "CONTENIDO", sectionTitle: "Solución" });
  s.addText("Un solo flujo, del acuerdo al cobro", { placeholder: "title" });
  const pasos = [
    [fa.FaHandshake, "Cotización", "Se acuerda el precio con el cliente"],
    [fa.FaClipboardCheck, "Pedido", "Nace de la cotización aceptada; muestra el margen"],
    [fa.FaIndustry, "Producción", "Desposte y derivados, por animal"],
    [fa.FaBoxesStacked, "Inventario", "Stock real, reservas por pedido y frío"],
    [fa.FaTruckFast, "Entrega", "Reparto con la app, aun sin señal"],
    [fa.FaCoins, "Cobranza", "Saldo = cargos − pagos aplicados"],
  ];
  const ancho = (W - 2 * M) / 6;
  for (let i = 0; i < 6; i++) {
    const cx = M + i * ancho + ancho / 2;
    if (i < 5) s.addShape(pres.shapes.LINE, { x: cx + 0.6, y: 2.75, w: ancho - 1.2, h: 0, line: { color: C.accent3, width: 2, endArrowType: "triangle" }, objectName: `Flecha ${i + 1}` });
    await circuloIcono(s, pasos[i][0], cx - 0.6, 2.15, 1.2, i === 5 ? HEX.accent1 : HEX.dk2, HEX.lt1, `Paso ${i + 1}`);
    s.addText(pasos[i][1], { x: cx - ancho / 2 + 0.05, y: 3.6, w: ancho - 0.1, h: 0.5, fontFace: THEME.headFontFace, fontSize: 19,
      bold: true, color: C.text2, align: "center", margin: 0, isTextBox: true });
    s.addText(pasos[i][2], { x: cx - ancho / 2 + 0.12, y: 4.15, w: ancho - 0.24, h: 1.2, fontSize: 14, color: C.text1,
      align: "center", valign: "top", margin: 0, isTextBox: true });
  }
  s.addText("Cada paso deja registro: quién lo hizo, cuándo y por qué. Nada se borra; lo que está mal se anula con su motivo.", {
    x: M, y: 5.75, w: W - 2 * M, h: 0.7, fontSize: 16, italic: true, color: C.accent5, margin: 0, isTextBox: true });
  s.addNotes("Recorrer el flujo de izquierda a derecha con un ejemplo: una chicharronería pide costilla, se le cotiza, acepta, se arma el pedido, sale de producción, se reserva en inventario, se entrega y queda el saldo.");

  // 6. Margen --------------------------------------------------------------
  s = pres.addSlide({ masterName: "CONTENIDO", sectionTitle: "Solución" });
  s.addText("El dueño ve cuánto gana antes de confirmar", { placeholder: "title" });
  s.addImage({ path: captura("C3_pedido.png"), x: M, y: 1.6, w: 7.3, h: 7.3 * 908 / 1280, shadow: sombra(), objectName: "Captura del pedido" });
  const margen = [
    [fa.FaTag, "Él pone el precio", "El sistema no lo impone: lo propone desde la cotización."],
    [fa.FaScaleBalanced, "Comparado con el costo", "Al confirmar, muestra el margen frente al costo registrado."],
    [fa.FaLink, "Todo se puede seguir", "Pedido, cotización de origen y animal del que salió cada corte."],
  ];
  for (let i = 0; i < 3; i++) {
    const y = 1.75 + i * 1.6;
    await circuloIcono(s, margen[i][0], 8.35, y, 0.8, HEX.dk2, HEX.lt1, `Margen ${i + 1}`);
    s.addText(margen[i][1], { x: 9.35, y: y - 0.05, w: 3.4, h: 0.45, fontSize: 18, bold: true, color: C.text2, margin: 0, isTextBox: true });
    s.addText(margen[i][2], { x: 9.35, y: y + 0.42, w: 3.4, h: 0.85, fontSize: 14, color: C.text1, margin: 0, valign: "top", isTextBox: true });
  }
  s.addNotes("Captura real del pedido PED-001: costilla de cerdo, 12 kg a 36 Bs. El recuadro verde muestra el margen estimado de 96 Bs, calculado con el costo registrado. Esa información es interna: el cliente no la ve.");

  // 7. Saldo ---------------------------------------------------------------
  s = pres.addSlide({ masterName: "CONTENIDO", sectionTitle: "Solución" });
  s.addText("El saldo de cada cliente, siempre a la vista", { placeholder: "title" });
  s.addImage({ path: captura("C4_cobranza.png"), x: W - M - 7.3, y: 1.6, w: 7.3, h: 7.3 * 908 / 1280, shadow: sombra(), objectName: "Captura de cobranza" });
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: M, y: 1.75, w: 4.6, h: 1.6, rectRadius: 0.12, fill: { color: C.text2 }, line: { type: "none" }, objectName: "Fórmula" });
  s.addText([
    { text: "Saldo =", options: { breakLine: true, fontSize: 18, color: C.accent3 } },
    { text: "cargos − pagos aplicados", options: { fontSize: 24, bold: true, color: C.background1, fontFace: THEME.headFontFace } },
  ], { x: M + 0.3, y: 1.75, w: 4.0, h: 1.6, valign: "middle", margin: 0, isTextBox: true });
  s.addText([
    { text: "Al contado, no se despacha sin pagar.", options: { bullet: true, breakLine: true } },
    { text: "A crédito, con fecha de vencimiento y seguimiento de cobros.", options: { bullet: true, breakLine: true } },
    { text: "La seña se aplica a los cargos del pedido o se devuelve.", options: { bullet: true, breakLine: true } },
    { text: "El comprador ve solo lo suyo desde su cuenta.", options: { bullet: true } },
  ], { x: M, y: 3.65, w: 4.6, h: 2.9, fontSize: 16, color: C.text1, paraSpaceAfter: 8, valign: "top", margin: 0, isTextBox: true });
  s.addNotes("Captura real de Saldos y pagos para la Chicharronería Doña Rosa: 432 Bs de cargos, 200 pagados, 232 de saldo. El saldo lo calcula el servidor, no se escribe a mano.");

  // 8. Arquitectura --------------------------------------------------------
  s = pres.addSlide({ masterName: "CONTENIDO", sectionTitle: "Solución" });
  s.addText("Tres piezas, una sola regla", { placeholder: "title" });
  const piezas = [
    [fa.FaDesktop, "Web", "ASP.NET Core MVC", "Pantallas de los nueve perfiles: propietario, ventas, finanzas, producción, almacén, comprador…"],
    [fa.FaServer, "API central", "ASP.NET Core 10 · EF Core", "Reglas de negocio, permisos con JWT, auditoría y reportes en PDF y Excel. MySQL o SQL Server."],
    [fa.FaMobileScreenButton, "App Android", "Kotlin · Room (SQLite)", "Del repartidor: descarga sus entregas y registra la recepción con evidencia, aun sin conexión."],
  ];
  for (let i = 0; i < 3; i++) {
    const x = M + i * 4.1, y = 1.7, w = 3.8, h = 3.6, centro = i === 1;
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w, h, rectRadius: 0.12, fill: { color: centro ? C.text2 : C.background1 },
      line: { type: "none" }, shadow: sombra(), objectName: `Pieza ${i + 1}` });
    await circuloIcono(s, piezas[i][0], x + 0.35, y + 0.35, 0.9, centro ? HEX.accent1 : HEX.dk2, HEX.lt1, `Icono pieza ${i + 1}`);
    s.addText(piezas[i][1], { x: x + 1.4, y: y + 0.35, w: w - 1.6, h: 0.5, fontFace: THEME.headFontFace, fontSize: 22, bold: true,
      color: centro ? C.background1 : C.text2, margin: 0, isTextBox: true });
    s.addText(piezas[i][2], { x: x + 1.4, y: y + 0.85, w: w - 1.6, h: 0.4, fontSize: 13, color: centro ? C.accent3 : C.accent5, margin: 0, isTextBox: true });
    s.addText(piezas[i][3], { x: x + 0.35, y: y + 1.55, w: w - 0.7, h: 1.85, fontSize: 16, color: centro ? C.background1 : C.text1,
      margin: 0, valign: "top", isTextBox: true });
  }
  for (const x of [M + 3.8, M + 7.9]) {
    s.addShape(pres.shapes.LINE, { x: x + 0.02, y: 3.5, w: 0.26, h: 0, line: { color: C.accent1, width: 3, beginArrowType: "triangle", endArrowType: "triangle" }, objectName: "Conexión" });
  }
  s.addText("Las reglas viven en la API, no en la pantalla: si algo no se puede hacer, la web y la app muestran el mismo mensaje con el registro que hay que corregir.", {
    x: M, y: 5.65, w: W - 2 * M, h: 0.8, fontSize: 16, italic: true, color: C.accent5, margin: 0, isTextBox: true });
  s.addNotes("La API es la única que decide. Así la web y la app no pueden contradecirse, y el mismo modelo corre en MySQL y en SQL Server.");

  // 9. Reparto sin señal ---------------------------------------------------
  s = pres.addSlide({ masterName: "OSCURA", sectionTitle: "Solución" });
  s.addText("Entregar aunque no haya señal", { placeholder: "title" });
  const reparto = [
    [fa.FaCloudArrowDown, "Descarga", "Con conexión, el repartidor baja solo sus entregas asignadas."],
    [fa.FaCamera, "Registra", "Sin señal: la recepción y su evidencia quedan guardadas en el teléfono."],
    [fa.FaArrowsRotate, "Sincroniza", "Al volver la señal se envía con una clave única: si llega dos veces, cuenta una."],
    [fa.FaCircleCheck, "Cierra", "La entrega queda ENTREGADA u OBSERVADA según la recepción."],
  ];
  for (let i = 0; i < 4; i++) {
    const x = M + i * 3.07;
    await circuloIcono(s, reparto[i][0], x, 1.85, 1.1, i === 3 ? HEX.accent1 : HEX.accent2, HEX.lt1, `Reparto ${i + 1}`);
    s.addText(`${i + 1}. ${reparto[i][1]}`, { x, y: 3.2, w: 2.8, h: 0.5, fontFace: THEME.headFontFace, fontSize: 21, bold: true,
      color: C.background1, margin: 0, isTextBox: true });
    s.addText(reparto[i][2], { x, y: 3.75, w: 2.75, h: 1.6, fontSize: 16, color: C.accent3, margin: 0, valign: "top", isTextBox: true });
  }
  s.addText("Entregar y cobrar se controlan por separado: entregar no cancela la deuda y pagar no marca la entrega.", {
    x: M, y: 5.7, w: W - 2 * M, h: 0.7, fontSize: 16, italic: true, color: C.background1, margin: 0, isTextBox: true });
  s.addNotes("En Santa Cruz el reparto va a mercados y zonas con mala señal. Por eso la app guarda la recepción en el teléfono con una clave única y la envía cuando hay conexión; si llega dos veces, se registra una sola.");

  // 10. Confiable ----------------------------------------------------------
  pres.addSection({ title: "Calidad y equipo" });
  s = pres.addSlide({ masterName: "CONTENIDO", sectionTitle: "Calidad y equipo" });
  s.addText("Confiable por diseño", { placeholder: "title" });
  const calidad = [
    [fa.FaUserShield, "Permisos por perfil", "Nueve perfiles; cada uno ve y hace solo lo suyo. La cuenta se bloquea al quinto intento fallido."],
    [fa.FaClockRotateLeft, "Auditoría completa", "Cada acción queda registrada con usuario y hora de Bolivia. Nada se borra: se anula con motivo."],
    [fa.FaPuzzlePiece, "Siete patrones de diseño", "Builder, Factory Method, Strategy, Command, State, Adapter y Facade, aplicados en el código."],
    [fa.FaListCheck, "Pruebas automáticas", "Corren en cada pull request en GitHub, contra MySQL y SQL Server, antes de fusionar."],
  ];
  for (let i = 0; i < 4; i++) {
    const x = M + (i % 2) * 6.15, y = 1.7 + Math.floor(i / 2) * 2.4, w = 5.9, h = 2.15;
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w, h, rectRadius: 0.12, fill: { color: C.background1 }, line: { type: "none" },
      shadow: sombra(), objectName: `Calidad ${i + 1}` });
    await circuloIcono(s, calidad[i][0], x + 0.35, y + 0.4, 0.95, HEX.dk2, HEX.lt1, `Icono calidad ${i + 1}`);
    s.addText(calidad[i][1], { x: x + 1.55, y: y + 0.35, w: w - 1.85, h: 0.5, fontFace: THEME.headFontFace, fontSize: 20, bold: true,
      color: C.text2, margin: 0, isTextBox: true });
    s.addText(calidad[i][2], { x: x + 1.55, y: y + 0.85, w: w - 1.85, h: 1.15, fontSize: 15, color: C.text1, margin: 0, valign: "top", isTextBox: true });
  }
  s.addNotes("Ejemplo de patrón: el Adapter permite conectar después un proveedor de facturación en línea sin cambiar el resto del sistema. Las comprobaciones automáticas corren en GitHub en cada pull request.");

  // 11. Equipo -------------------------------------------------------------
  s = pres.addSlide({ masterName: "CONTENIDO", sectionTitle: "Calidad y equipo" });
  s.addText("Cómo lo construimos", { placeholder: "title" });
  const cifras = [["5", "sprints con Scrum"], ["4", "repositorios en GitHub"], ["538", "commits"], ["112", "pull requests"]];
  for (let i = 0; i < 4; i++) {
    const x = M + i * 3.07;
    s.addText(cifras[i][0], { x, y: 1.65, w: 2.9, h: 1.1, fontFace: THEME.headFontFace, fontSize: 60, bold: true, color: C.accent1,
      margin: 0, valign: "bottom", isTextBox: true, objectName: `Cifra equipo ${i + 1}` });
    s.addText(cifras[i][1], { x, y: 2.8, w: 2.9, h: 0.45, fontSize: 16, color: C.text1, margin: 0, isTextBox: true });
  }
  const equipo = [
    ["Dario Haziel Tambo Parra", "Developer"], ["Angel Sebastian Eguez Mur", "Developer"],
    ["Sofia Cuellar Roca", "Product Owner"], ["Victor Manuel Manrique Arancivia", "Scrum Master"],
  ];
  for (let i = 0; i < 4; i++) {
    const x = M + (i % 2) * 6.15, y = 3.75 + Math.floor(i / 2) * 1.35;
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w: 5.9, h: 1.1, rectRadius: 0.12, fill: { color: C.background1 }, line: { type: "none" },
      shadow: sombra(), objectName: `Integrante ${i + 1}` });
    await circuloIcono(s, fa.FaUser, x + 0.25, y + 0.2, 0.7, HEX.dk2, HEX.lt1, `Icono integrante ${i + 1}`);
    s.addText([
      { text: equipo[i][0], options: { bold: true, color: C.text2, fontSize: 17, breakLine: true } },
      { text: equipo[i][1], options: { color: C.accent5, fontSize: 14 } },
    ], { x: x + 1.15, y, w: 4.6, h: 1.1, valign: "middle", margin: 0, isTextBox: true });
  }
  s.addNotes("Cada cambio entró por un pull request revisado. Las cifras son las del informe final al 15 de diciembre de 2026.");

  // 12. Cierre -------------------------------------------------------------
  pres.addSection({ title: "Cierre" });
  s = pres.addSlide({ masterName: "OSCURA", sectionTitle: "Cierre" });
  s.addText("Lo que sigue", { placeholder: "title" });
  const sigue = [
    [fa.FaPiggyBank, "Ganancia por chancho", "El dueño ya anota el costo total de cada animal. Registrarlo al darlo de alta mostrará cuánto dejó cada chancho."],
    [fa.FaFileInvoiceDollar, "Facturación en línea", "Conectar un proveedor autorizado por el SIN, a través del Adapter, sin cambiar el resto del sistema."],
  ];
  for (let i = 0; i < 2; i++) {
    const y = 1.75 + i * 1.75;
    await circuloIcono(s, sigue[i][0], M, y, 1.0, HEX.accent1, HEX.lt1, `Sigue ${i + 1}`);
    s.addText(sigue[i][1], { x: M + 1.35, y: y - 0.05, w: 6.6, h: 0.5, fontFace: THEME.headFontFace, fontSize: 22, bold: true, color: C.background1, margin: 0, isTextBox: true });
    s.addText(sigue[i][2], { x: M + 1.35, y: y + 0.48, w: 6.6, h: 0.95, fontSize: 16, color: C.accent3, margin: 0, valign: "top", isTextBox: true });
  }
  s.addImage({ data: LOGO, x: 9.15, y: 1.6, w: 3.0, h: 3.0, objectName: "Logo de cierre" });
  s.addText("¡Gracias! ¿Preguntas?", { x: 8.3, y: 4.85, w: 4.7, h: 0.8, fontFace: THEME.headFontFace, fontSize: 30, bold: true,
    color: C.background1, align: "center", margin: 0, isTextBox: true });
  s.addText("Pruebe el sistema en nuestro puesto", { x: 8.3, y: 5.6, w: 4.7, h: 0.5, fontSize: 16, italic: true, color: C.accent1,
    align: "center", margin: 0, isTextBox: true });
  s.addNotes("Cerrar con el siguiente paso que nos pidió el propio cliente en la entrevista: saber cuánto gana con cada chancho. Invitar a probar el sistema en el puesto.");

  await pres.writeFile({ fileName: SALIDA });
  const { applyTheme } = require(process.env.PPTX_SKILL + "/scripts/apply_theme.js");
  await applyTheme(SALIDA, THEME);
  console.log("Escrito", SALIDA);
})().catch((e) => { console.error(e); process.exit(1); });
