/* Búsqueda local de la biblioteca. Nunca guarda las consultas ni las envía a un servicio. */
(() => {
  "use strict";

  const indice = new WeakMap();
  const normalizar = s => String(s || "").toLowerCase().normalize("NFD")
    .replace(/[\u0300-\u036f]/g, "").replace(/[^a-z0-9]+/g, " ").trim();
  const vacias = new Set("a ante con como de del el en la las lo los o para por que se sin su un una y".split(" "));
  const equivalentes = [
    ["rx", "radiografia", "radiografias", "radiologia"],
    ["rm", "rmn", "resonancia"], ["tc", "tac", "tomografia"],
    ["usg", "ultrasonido", "ecografia"], ["lca", "cruzado anterior"],
    ["cubito", "ulna"], ["perone", "fibula"], ["escayola", "yeso"],
    ["omoplato", "escapula"], ["ferulizacion", "ferula"]
  ];
  const variantes = new Map(equivalentes.flatMap(g => g.map(x => [x, g])));
  function palabras(q) {
    const tokens = normalizar(q).split(" ").filter(Boolean);
    const claves = tokens.filter(a => !vacias.has(a));
    return [...new Set(claves.length ? claves : tokens)].slice(0, 10);
  }
  function ficha(t) {
    if (indice.has(t)) return indice.get(t);
    const titulo = normalizar(t.titulo);
    const partes = t.resumen.secciones.map((s, i) => {
      const rotulo = normalizar([s.titulo, ...(s.rotulos || [])].join(" "));
      const texto = normalizar([rotulo, ...s.puntos, s.figura?.descripcion, s.ejercicio?.pregunta, s.ejercicio?.respuesta].join(" "));
      return { i, rotulo, texto };
    });
    const texto = [titulo, normalizar([t.resumen.intro, t.preguntaInicial, ...(t.resumen.perlas || [])].join(" ")),
      ...partes.map(p => p.texto)].join(" ");
    const f = { titulo, texto, partes, vocabulario: null };
    indice.set(t, f);
    return f;
  }
  function proxima(a, b) {
    if (Math.abs(a.length - b.length) > 1) return false;
    let i = 0;
    while (i < a.length && a[i] === b[i]) i++;
    if (a.length === b.length) return a.slice(i + 1) === b.slice(i + 1) ||
      a[i] === b[i + 1] && a[i + 1] === b[i] && a.slice(i + 2) === b.slice(i + 2);
    return a.length > b.length ? a.slice(i + 1) === b.slice(i) : a.slice(i) === b.slice(i + 1);
  }
  function opciones(palabra) {
    const formas = variantes.get(palabra) || [palabra];
    return palabra.length > 4 && palabra.endsWith("s") ? [...formas, palabra.slice(0, -1)] : formas;
  }
  function aparece(texto, clave) {
    return clave.length <= 2 ? (" " + texto + " ").includes(" " + clave + " ") : (" " + texto).includes(" " + clave);
  }
  function buscar(temas, consulta) {
    const claves = palabras(consulta);
    if (!claves.length) return [];
    const consultaLimpia = normalizar(consulta);
    const encontrados = [];
    for (const tema of temas) {
      const f = ficha(tema);
      const grupos = claves.map(opciones);
      let penalizacion = 0;
      for (let i = 0; i < grupos.length; i++) {
        if (grupos[i].some(x => aparece(f.texto, x))) continue;
        if (claves[i].length < 5) { penalizacion = -1; break; }
        f.vocabulario ||= [...new Set(f.texto.split(" "))];
        const similar = f.vocabulario.find(x => proxima(x, claves[i]));
        if (!similar) { penalizacion = -1; break; }
        grupos[i] = [similar];
        penalizacion += 30;
      }
      if (penalizacion < 0) continue;
      const contar = txt => grupos.filter(g => g.some(x => aparece(txt, x))).length;
      const enTitulo = contar(f.titulo);
      const peso = enTitulo * 16 + (enTitulo === claves.length ? 42 : 0) +
        (f.titulo === consultaLimpia ? 60 : f.titulo.includes(consultaLimpia) ? 18 : 0);
      const seccion = f.partes.map(p => {
        const n = contar(p.texto);
        const enRotulo = contar(p.rotulo);
        const exacta = p.texto.includes(consultaLimpia);
        return { i: p.i, n, puntos: (n === claves.length ? 12 : 0) + (enRotulo === claves.length ? 18 : 0) + n * 4 + enRotulo * 8 + (exacta ? 4 : 0) };
      }).sort((a,b) => b.puntos - a.puntos)[0];
      const apartado = enTitulo !== claves.length && seccion?.n === claves.length ? seccion.i : null;
      encontrados.push({ tema, apartado, peso: peso + (seccion?.puntos || 0) - penalizacion, aproximada: !!penalizacion });
    }
    const exactos = encontrados.filter(x => !x.aproximada);
    return (exactos.length ? exactos : encontrados).sort((a,b) => b.peso - a.peso);
  }
  function coincide(nombre, consulta) {
    const texto = normalizar(nombre);
    return palabras(consulta).every(q => opciones(q).some(x => aparece(texto, x)));
  }
  // Miniaturas originales. Los rótulos y las medidas pertenecen a la figura ampliada del tema.
  const trazos = [
    [
      "M18 30L11 37Q3 36 5 43Q5 48 11 47Q10 55 17 53Q22 52 21 46L29 38 25 34 29 30Z M30 20L38 12Q36 5 43 5Q49 6 47 12Q54 11 52 17Q51 23 45 21L36 30 31 29 34 24Z M18 26L13 24M25 18L23 12M40 37L46 40",
      "M14 45V32C2 7 24 4 34 14L46 19 44 25 29 21Q24 17 19 23L26 27 25 46Z M10 11Q20 1 35 9L49 14 M15 28Q22 21 25 33",
      "M9 7C20 4 25 17 20 24L13 27 9 24Q3 18 9 7Z M22 27C30 21 35 33 27 37L22 37Q16 33 22 27Z M29 26L40 23Q47 21 46 30L41 49 34 49 36 34 28 36M12 26Q8 42 19 46Q26 48 30 39",
      "M12 46L19 34C21 22 27 15 37 15L45 6 51 12 43 22C43 32 36 38 25 40L18 51Z M18 43Q35 14 43 16M23 40Q34 35 43 21M6 22L11 17 15 20 21 11",
      "M8 44H49M11 9V44 M12 42L30 17Q39 5 43 13L48 22 M31 19V44 M6 14L11 8 16 14 M38 33L44 39 51 30"
    ], [
      "M20 11H11V49H44V11H36M20 8H25Q28 2 31 8H36V15H20Z M17 26L20 29 25 22M29 26H38M17 39L20 42 25 35M29 39H38",
      "M12 10L24 28 45 35 43 42 20 36Q17 35 16 31L6 14Z M21 32L36 11M30 18Q39 22 38 32 M25 31A4 4 0 1 1 17 31 4 4 0 1 1 25 31",
      "M10 6H46V50H10Z M19 13L24 27 30 24 29 30 35 42M25 12L28 20 34 21 33 26 41 40 M15 39H21 M15 44H23",
      "M9 39Q1 23 12 12C26 -2 50 8 49 27Q49 34 44 39 M18 33A12 12 0 1 1 38 32 M19 35H37L47 46H9ZM21 39H32",
      "M17 14H10V49H46V14H39M18 8H38V17H18Z M14 33H21L24 23 30 41 33 29 36 33H42"
    ], [
      "M8 23H48V33H8Z M13 15H43V21H13Z M17 18V39 M39 18V39 M14 27H20 M36 27H42 M28 24L26 28 30 30 28 34",
      "M15 10Q20 4 25 10L46 31Q52 37 46 42L42 46Q37 52 31 46L10 25Q4 20 10 15Z M15 19A4 4 0 1 0 23 19 4 4 0 1 0 15 19 M24 28A4 4 0 1 0 32 28 4 4 0 1 0 24 28 M33 37A4 4 0 1 0 41 37 4 4 0 1 0 33 37",
      "M8 8V48M14 8V48 M9 13H45M9 20H45M9 36H45M9 43H45 M30 5V27L39 25V5 M30 33L39 31V51M30 33V51",
      "M12 7Q19 9 24 7L23 27 47 39Q54 49 41 49L13 42Q7 40 8 33Z M11 15H24M10 22H23M9 29H27 M10 39L23 28M22 44L32 32M32 47L40 36",
      "M7 18H27V28H7M14 18V28M20 18V28 M27 23L37 12Q45 4 48 15V29 M43 16A4 4 0 1 1 35 16 4 4 0 1 1 43 16 M42 30H52V45H42ZM7 39H30M23 34L30 39 23 44"
    ], [
      "M24 6H32V14H40V22H32V30H24V22H16V14H24Z M5 41H15L19 34 25 50 30 39 34 42H50",
      "M14 6L18 21 25 24 23 14 21 6M29 50L27 36 35 32 38 48 M7 15L10 28 15 27 21 31 12 36 15 50M30 6L34 17 47 19 39 25 45 30 49 46",
      "M9 28C9 10 46 9 46 29C46 48 10 48 9 28Z M29 14V43M29 28L13 19M29 28L17 39 M34 20V33M31 30L34 34 38 30 M18 8V14M23 9L18 14 13 9",
      "M10 7C4 15 5 26 18 31L26 25Q12 18 19 10Z M24 33A9 9 0 1 1 42 33Q43 37 39 41L42 49H31L30 42Q24 39 24 33 M29 19L40 12M32 10L40 12 38 20",
      "M16 6V22Q16 30 8 36L5 49 M23 6V23Q23 32 14 40L12 49 M26 6V24Q26 31 39 37L43 49M34 6V23Q34 26 44 31L51 47 M27 18Q22 12 31 11Q36 18 27 18"
    ],
    [
      "M4 20Q14 13 21 23L26 25M31 24L36 26Q46 30 51 20M24 30L27 42 31 42 33 30M7 27Q15 23 22 31M49 27Q44 23 37 31M23 15L25 9M30 16L34 11",
      "M17 9C31 0 43 16 33 27L33 43Q41 49 33 52L24 49Q13 50 19 44L22 23Q10 18 17 9Z M20 20Q27 24 35 21M21 31L26 34 33 30",
      "M13 4L14 25Q7 29 9 36L14 42 48 48 50 41 25 36Q27 26 21 25V5M11 35L22 38 M29 29L49 32 48 37 30 35ZM17 24Q18 31 26 30",
      "M12 49V29L7 13 11 8 19 16 25 9 32 15 37 10 45 18 41 26V47M10 26L19 29 27 25 33 28 42 23 M20 30L25 33 23 48 M34 31V49",
      "M17 50L5 28Q4 23 9 24L16 32V13Q17 8 21 14L23 26V8Q26 3 29 8L30 25 32 10Q35 6 38 11L37 27 41 17Q45 14 47 19L44 38 37 50Z M18 33Q28 34 29 42"
    ], [
      "M6 9Q23 4 24 21L19 26Q11 33 21 40L28 43M30 21Q31 6 50 9L47 20Q39 21 36 30 M32 26A6 6 0 1 0 32 38L39 36 40 50 47 50 47 33Q47 26 38 30L32 26",
      "M21 5L21 27Q13 33 20 37L28 35 36 37Q43 33 35 27V5 M16 49V43L38 43V49 M26 33A5 5 0 1 0 30 25Q23 26 26 33Z",
      "M11 7H32L29 17V39L34 47H17V17Z M38 12L45 10 42 43 39 49 36 44ZM18 27L25 29 29 25",
      "M14 6V24L11 33 14 36 39 34 35 8M21 8V30 M14 42L30 39 46 45 48 50H13ZM29 35L34 40",
      "M10 40Q13 33 10 26C6 12 16 8 19 17L21 24Q28 21 28 16C28 8 39 9 39 20L34 37Q30 42 26 49H16Q10 47 10 40Z M12 8V6M21 8V5M29 7L30 4M38 7L40 6"
    ], [
      "M16 5L16 18C5 29 18 32 27 25C35 29 45 25 35 18V5M16 50V40Q10 31 19 32L35 32Q41 34 35 40V50M46 15Q55 27 46 28Q39 26 46 15Z",
      "M14 49L8 27Q8 21 13 25L18 31V12Q20 8 23 12V24L25 7Q28 3 31 7V24L34 11Q37 7 40 12L38 27 43 18Q46 16 47 22L43 40 35 50 M28 13V36",
      "M9 48L21 36M16 29L27 40M18 32L39 11 46 18 25 38M32 10L47 25M39 15L47 7M44 4L51 11M24 25L27 28M29 20L32 23",
      "M28 5Q18 11 10 12V28Q12 42 28 51Q45 42 46 28V12Q36 11 28 5Z M18 26L25 33 38 19",
      "M9 5V49H39V39M9 5H31L39 13V18M30 5V15H39M16 18H25M16 25H24 M22 39L25 32 43 14 49 20 31 38 22 39"
    ]
  ];
  function miniatura(tema) {
    if (!/^R[1-4]$/.test(tema.anio || "") || tema.estado !== "educativo" || !Number.isInteger(tema.numero)) return "";
    const icono = trazos[tema.bloque - 1]?.[tema.numero - 1];
    if (!icono) return "";
    return '<svg aria-hidden="true" class="simbolo-tema color-' + tema.numero + '" viewBox="-9 -9 74 74" fill="none">' +
      '<path d="' + icono + '" stroke="currentColor" stroke-width="2.5" stroke-linejoin="round" stroke-linecap="round"/></svg>';
  }
  const api = Object.freeze({ buscar, coincide, miniatura });
  if (typeof module !== "undefined" && module.exports) module.exports = api;
  else window.RABiblioteca = api;
})();
