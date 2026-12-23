/* motor.js — La lógica de Ritmo sin pantalla (v2.0): captura rápida en español, huecos libres, empalmes, acomodo del día,
   hábitos, horas por categoría, mapa de 12 semanas y ciclos de enfoque.
   Puro: no toca la pantalla, la memoria del teléfono ni la red. Pruebas: node --test pruebas/ritmo-motor.test.cjs */
(function (root, fabrica) {
  if (typeof module === 'object' && module.exports) module.exports = fabrica();
  else root.RitmoMotor = fabrica();
})(typeof self !== 'undefined' ? self : this, function () {
  'use strict';

  // ---------- Fechas y horas ----------
  const pad = n => String(n).padStart(2, '0');
  const aYmd = d => `${d.getFullYear()}-${pad(d.getMonth() + 1)}-${pad(d.getDate())}`;
  const deYmd = s => { const [y, m, d] = String(s).split('-').map(Number); return new Date(y, m - 1, d); };
  const mas = (ymd, n) => { const d = deYmd(ymd); d.setDate(d.getDate() + n); return aYmd(d); };
  const dow = ymd => deYmd(ymd).getDay();
  const aMin = t => { const m = /^(\d{1,2}):(\d{2})$/.exec(String(t || '')); return m ? Number(m[1]) * 60 + Number(m[2]) : null; };
  const aHora = min => { min = ((Math.round(min) % 1440) + 1440) % 1440; return `${pad(Math.floor(min / 60))}:${pad(min % 60)}`; };

  // ---------- Categorías ----------
  const CATEGORIAS = [
    { id: 'hospital', nombre: 'Hospital', emoji: '🏥', color: '#4FB3BF' },
    { id: 'estudio', nombre: 'Estudio', emoji: '📚', color: '#7C6FF0' },
    { id: 'ejercicio', nombre: 'Ejercicio', emoji: '💪', color: '#3FBFA0' },
    { id: 'comida', nombre: 'Comida', emoji: '🍽️', color: '#F2A93B' },
    { id: 'descanso', nombre: 'Descanso', emoji: '😴', color: '#8A94A6' },
    { id: 'pendiente', nombre: 'Pendientes', emoji: '📌', color: '#F2836B' },
    { id: 'personal', nombre: 'Personal', emoji: '✨', color: '#EC6A8C' }
  ];
  const categoria = id => CATEGORIAS.find(c => c.id === id) || CATEGORIAS[CATEGORIAS.length - 1];

  // Sin acentos y en minúsculas, con el mismo largo que el original (para poder cortar el texto original en el mismo lugar).
  const ACENTOS = { á: 'a', à: 'a', ä: 'a', â: 'a', é: 'e', è: 'e', ë: 'e', ê: 'e', í: 'i', ì: 'i', ï: 'i', î: 'i', ó: 'o', ò: 'o', ö: 'o', ô: 'o', ú: 'u', ù: 'u', ü: 'u', û: 'u', ñ: 'n' };
  const plano = s => String(s == null ? '' : s).replace(/[A-ZÁÀÄÂÉÈËÊÍÌÏÎÓÒÖÔÚÙÜÛÑ]/g, c => c.toLowerCase()).replace(/[áàäâéèëêíìïîóòöôúùüûñ]/g, c => ACENTOS[c]);

  const PALABRAS = [
    ['hospital', /\b(guardias?|pase de visita|visita|hospital|quirofano|cirugias?|consultas?|consultorio|entrega|sesion clinica|juntas?|turno|piso|urgencias)\b/],
    ['estudio', /\b(estudi\w*|repas\w*|leer|lectura|enarm|usmle|mir|simulacros?|clases?|cursos?|temas?|tarjetas|articulos?|tesis|preguntas|reactivos|examen)\b/],
    ['ejercicio', /\b(gym|gimnasio|ejercicio|correr|caminar|caminata|nadar|yoga|pesas|futbol|bici\w*|entren\w*|crossfit|pilates|padel|tenis|basquet\w*)\b/],
    ['descanso', /\b(dormir|siesta|descans\w*|desconectar\w*|meditar|relajar\w*|acostar\w*|posguardia)\b/],
    ['comida', /\b(desayun\w*|comer|comida|cenar|cena|almorzar|almuerzo|lunch|cocinar|agua|cafe)\b/],
    ['pendiente', /\b(pagar|comprar|super|lavar|lavanderia|banco|tramites?|llamar|cita|mandado|limpiar|enviar|recoger|pendientes?|uniforme)\b/]
  ];
  const EMOJIS = [
    [/\bcorrer\b/, '🏃'], [/\bcamina(r|ta)\b/, '🚶'], [/\byoga\b/, '🧘'], [/\bagua\b/, '💧'], [/\bcafe\b/, '☕'], [/\b(leer|lectura)\b/, '📖'],
    [/\bllamar\b/, '📞'], [/\b(comprar|super|mandado)\b/, '🛒'], [/\bpagar\b/, '💳'], [/\b(dormir|acostar\w*)\b/, '🌙'], [/\bsimulacros?\b/, '⏱️'],
    [/\b(lavar|lavanderia|uniforme)\b/, '🧺'], [/\b(pastillas?|medicina|vitaminas?)\b/, '💊'], [/\b(preguntas|reactivos)\b/, '📝'], [/\bdesayun\w*/, '🍳']
  ];
  const EMOJI_CAT = { '🏥': 'hospital', '🩺': 'hospital', '📚': 'estudio', '🧠': 'estudio', '📝': 'estudio', '📋': 'estudio', '🎯': 'estudio', '⏱️': 'estudio', '📖': 'estudio', '💻': 'estudio', '💪': 'ejercicio', '🚶': 'ejercicio', '🏃': 'ejercicio', '🧘': 'ejercicio', '🍽️': 'comida', '💧': 'comida', '☕': 'comida', '🌙': 'descanso', '😴': 'descanso', '🛌': 'descanso', '🚿': 'descanso', '🧹': 'pendiente', '🧺': 'pendiente', '📌': 'pendiente', '📞': 'pendiente', '💊': 'pendiente' };
  const APPS_ESTUDIO = ['study', 'enarm', 'usmle', 'mir'];

  function categoriaDeTexto(texto) {
    const t = plano(texto), hit = PALABRAS.find(([, re]) => re.test(t));
    return hit ? hit[0] : '';
  }
  // Categoría de una actividad: la que eligió el médico o, si es de una versión anterior, la que se deduce de su origen, su nombre o su emoji.
  function catDe(a) {
    if (!a) return 'personal';
    if (CATEGORIAS.some(c => c.id === a.cat)) return a.cat;
    if (/^rol:.*:posguardia$/.test(a.sourceKey || '')) return 'descanso';
    if (/^rol:/.test(a.sourceKey || '')) return 'hospital';
    if (APPS_ESTUDIO.includes(a.sourceApp)) return 'estudio';
    return categoriaDeTexto(a.title) || EMOJI_CAT[a.emoji] || 'personal';
  }
  const emojiDe = (texto, cat) => { const t = plano(texto), hit = EMOJIS.find(([re]) => re.test(t)); return hit ? hit[1] : categoria(cat).emoji; };

  // ---------- Captura rápida: «Estudiar sepsis mañana 8 pm 45 min» ----------
  const DIAS = ['domingo', 'lunes', 'martes', 'miercoles', 'jueves', 'viernes', 'sabado'];
  const DIA = '(?:domingos?|lunes|martes|miercoles|jueves|viernes|sabados?)';
  const MESES = ['enero', 'febrero', 'marzo', 'abril', 'mayo', 'junio', 'julio', 'agosto', 'septiembre', 'octubre', 'noviembre', 'diciembre'];
  const MES = '(?:enero|ene|febrero|feb|marzo|mar|abril|abr|mayo|may|junio|jun|julio|jul|agosto|ago|septiembre|setiembre|sept|sep|octubre|oct|noviembre|nov|diciembre|dic)';
  const NUMEROS = { un: 1, una: 1, dos: 2, tres: 3, cuatro: 4, cinco: 5, seis: 6, siete: 7, ocho: 8, nueve: 9, diez: 10, once: 11, doce: 12, quince: 15, veinte: 20, treinta: 30, cuarenta: 40, cincuenta: 50 };
  const NUM = '(?:\\d{1,3}|' + Object.keys(NUMEROS).join('|') + ')';
  const HORAN = '(?:\\d{1,2}|una|dos|tres|cuatro|cinco|seis|siete|ocho|nueve|diez|once|doce)';
  const AMPM = '(?:a\\.?\\s?m\\b\\.?|p\\.?\\s?m\\b\\.?)';
  const PARTE = '(?:(?:de|en|por)\\s+la\\s+(?:manana|tarde|noche|madrugada)|del?\\s+medio\\s?dia)';
  const num = s => (/^\d/.test(s) ? Number(s) : NUMEROS[s] || 0);
  const diaDe = s => DIAS.findIndex(d => s.replace(/s$/, '') === d.replace(/s$/, ''));
  const mesDe = s => MESES.findIndex(m => m.slice(0, 3) === (s === 'setiembre' ? 'sep' : s.slice(0, 3)));

  function parseRapido(texto, ctx) {
    ctx = ctx || {};
    const hoy = ctx.hoy || aYmd(new Date()), ahora = ctx.ahora == null ? -1 : ctx.ahora;
    let orig = String(texto == null ? '' : texto).replace(/\s/g, ' '), n = plano(orig);
    const r = { titulo: '', fecha: '', start: '', dur: 0, repeat: '', dias: [], solo: [], remindMin: null, cat: '', emoji: '', algo: false };
    // Busca `re`; si `fn` no devuelve false, borra ese pedazo del texto para que no quede en el título.
    const toma = (re, fn) => {
      const m = re.exec(n);
      if (!m || fn(m) === false) return false;
      const hueco = ' '.repeat(m[0].length);
      n = n.slice(0, m.index) + hueco + n.slice(m.index + m[0].length);
      orig = orig.slice(0, m.index) + hueco + orig.slice(m.index + m[0].length);
      r.algo = true;
      return true;
    };
    const re = (s) => new RegExp(s);

    // 1) Aviso: «avísame 30 min antes»
    toma(re(`\\b(?:(?:y\\s+)?(?:avis\\w+|record\\w+|recuerd\\w+)\\s+)?(?:con\\s+)?(${NUM})\\s*(min(?:uto)?s?|h(?:ora)?s?)\\s+(?:de\\s+)?ante(?:s|lacion)\\b`), m => {
      r.remindMin = Math.min(180, num(m[1]) * (/^h/.test(m[2]) ? 60 : 1));
    });

    // 2) Solo en cierto tipo de día del rol
    const suma = x => { if (!r.solo.includes(x)) r.solo.push(x); };
    toma(/\b(?:solo\s+)?(?:en\s+(?:mis\s+|las?\s+)?|cada\s+|mis\s+|(?:en\s+)?(?:los\s+)?dias\s+de\s+)pos\s?-?guardias?\b/, () => suma('posguardia'));
    toma(/\b(?:solo\s+)?(?:cuando\s+no\s+(?:tenga|haya|este\s+de)\s+guardia|(?:los\s+)?dias\s+sin\s+guardia|sin\s+guardia|(?:en\s+)?(?:mis\s+|los\s+)?dias\s+libres)\b/, () => suma('libre'));
    toma(/\b(?:solo\s+)?(?:en\s+(?:mis\s+|las\s+)|cada\s+|solo\s+en\s+|(?:en\s+)?(?:los\s+)?dias\s+de\s+)guardias?\b/, () => suma('guardia'));

    // 3) Repetición
    const dias = lista => { r.repeat = 'dias'; r.dias = [...new Set(lista.map(diaDe).filter(d => d >= 0))].sort(); };
    toma(/\b(?:de\s+)?lunes\s+a\s+viernes\b|\bentre\s+semana\b/, () => { r.repeat = 'weekdays'; }) ||
    toma(/\b(?:todos\s+los\s+dias|cada\s+dia|diario|diariamente|a\s+diario|todas\s+las\s+(?:mananas|tardes|noches)|cada\s+(?:manana|tarde|noche))\b/, m => {
      r.repeat = 'daily';
      const p = /(manana|tarde|noche)/.exec(m[0]);
      if (p) n += ` en la ${p[1]}`, orig += ` en la ${p[1]}`;
    }) ||
    toma(/\b(?:cada|los|todos\s+los)\s+fin(?:es)?\s+de\s+semana\b|\bfines\s+de\s+semana\b/, () => { r.repeat = 'dias'; r.dias = [0, 6]; }) ||
    toma(re(`\\b(?:todos\\s+los|los|cada)\\s+(${DIA}(?:\\s*(?:,\\s*y|,|y|e)\\s*(?:los\\s+)?${DIA})*)\\b`), m => dias(m[1].match(new RegExp(DIA, 'g')))) ||
    toma(re(`\\b(?:el\\s+)?${DIA}(?:\\s*(?:,\\s*y|,|y|e)\\s*(?:el\\s+)?${DIA})+\\b`), m => dias(m[0].match(new RegExp(DIA, 'g')))) ||
    toma(/\b(?:cada\s+mes|mensual(?:mente)?|todos\s+los\s+meses)\b/, () => { r.repeat = 'mensual'; }) ||
    toma(/\b(?:cada\s+semana|semanal(?:mente)?|todas\s+las\s+semanas)\b/, () => { r.repeat = 'weekly'; });
    if (!r.repeat) { // «L, M y V» o «L-V», solo en mayúsculas
      const m = /(?:^|[\s,])([LMXJVSD](?:(?:\s*[,\/-]\s*|\s+y\s+|\s+a\s+|\s+)[LMXJVSD])+)(?=$|[\s,.])/.exec(orig);
      if (m) {
        const letras = m[1].match(/[LMXJVSD]/g), ini = m.index + m[0].length - m[1].length;
        const rango = /^L\s*(?:-|\s+a\s+)\s*V$/.test(m[1]);
        if (rango) r.repeat = 'weekdays';
        else { r.repeat = 'dias'; r.dias = [...new Set(letras.map(l => 'DLMXJVS'.indexOf(l)))].sort(); }
        const hueco = ' '.repeat(m[1].length);
        n = n.slice(0, ini) + hueco + n.slice(ini + m[1].length);
        orig = orig.slice(0, ini) + hueco + orig.slice(ini + m[1].length);
        r.algo = true;
      }
    }
    if (r.repeat === 'dias' && r.dias.length === 1) r.repeat = 'weekly';

    // 4) Hora: rango, «a las 8 y media de la noche», «8:30 pm», «20:00»
    let parte = '', inferida = false;
    const leerParte = s => (/tarde/.test(s) ? 'tarde' : /noche/.test(s) ? 'noche' : /madrugada/.test(s) ? 'madrugada' : /medio/.test(s) ? 'mediodia' : /manana/.test(s) ? 'manana' : '');
    const hora24 = (hTxt, mTxt, ap, p) => {
      let h = num(hTxt);
      const m = mTxt ? Number(mTxt) : 0;
      if (h > 23 || m > 59) return null;
      if (ap) { if (h > 12) return h * 60 + m; if (/^p/.test(ap)) h = h % 12 + 12; else h = h % 12; return h * 60 + m; }
      if (p === 'tarde' || p === 'mediodia') h = h < 12 && h > 0 ? h + 12 : h;
      else if (p === 'noche') h = h >= 6 && h < 12 ? h + 12 : h === 12 ? 0 : h;
      else if (p === 'manana' || p === 'madrugada') h = h === 12 ? 0 : h;
      else if (h > 0 && h < 13 && !/^0\d/.test(hTxt)) { if (h <= 5) h += 12; inferida = true; }
      return h * 60 + m;
    };
    const fijar = (min) => { if (min == null) return false; r.start = aHora(min); };
    const H = `(${HORAN})(?::(\\d{2}))?(?:\\s*(${AMPM}))?`;
    toma(re(`\\b(?:de|desde)\\s+(?:las?\\s+)?${H}\\s+(?:a|hasta)\\s+(?:las?\\s+)?${H}(?:\\s+(${PARTE}))?(?:\\s*(?:hrs?|h)\\b)?`), m => {
      const p = leerParte(m[7] || ''), b = hora24(m[4], m[5], m[6], p);
      const a = hora24(m[1], m[2], m[3] || (m[6] && num(m[1]) <= num(m[4]) ? m[6] : ''), p);
      if (a == null || b == null) return false;
      const fin = [b, m[6] || p ? b : b + 720, b + 1440].find(x => x > a); // «de 10 a 8» termina a las 20:00; «de 22:00 a 6:00», al día siguiente
      fijar(a); r.dur = Math.min(1440, fin - a);
    }) ||
    toma(re(`\\b(\\d{1,2}):(\\d{2})(?:\\s*(${AMPM}))?\\s*(?:-|–|a)\\s*(\\d{1,2}):(\\d{2})(?:\\s*(${AMPM}))?`), m => {
      const b = hora24(m[4], m[5], m[6], ''), a = hora24(m[1], m[2], m[3] || m[6], '');
      if (a == null || b == null) return false;
      fijar(a); r.dur = b > a ? b - a : b - a + 1440;
    }) ||
    toma(re(`\\b(?:a|para|desde)\\s+las?\\s+${H}(?:\\s+y\\s+(media|cuarto))?(?:\\s*(?:hrs?|h)\\b)?(?:\\s+(${PARTE}))?`), m =>
      fijar((x => (x == null ? null : x + (m[4] === 'media' ? 30 : m[4] === 'cuarto' ? 15 : 0)))(hora24(m[1], m[2], m[3], leerParte(m[5] || ''))))) ||
    toma(re(`\\b(\\d{1,2}):(\\d{2})(?:\\s*(${AMPM}))?(?:\\s*(?:hrs?|h)\\b)?(?:\\s+(${PARTE}))?`), m => fijar(hora24(m[1], m[2], m[3], leerParte(m[4] || '')))) ||
    toma(re(`\\b(\\d{1,2})\\s*(${AMPM})`), m => fijar(hora24(m[1], '', m[2], ''))) ||
    toma(re(`\\b(\\d{1,2})\\s+(${PARTE})`), m => fijar(hora24(m[1], '', '', leerParte(m[2])))) ||
    toma(/\b(?:al?|del?)\s+medio\s?dia\b/, () => fijar(720));

    // 5) Duración: «45 min», «hora y media», «1 h 30», «media hora»
    const prep = '(?:(?:por|durante|de)\\s+)?';
    toma(re(`\\b${prep}(?:una\\s+)?hora\\s+y\\s+media\\b`), () => { r.dur = r.dur || 90; }) ||
    toma(re(`\\b${prep}(${NUM})\\s*h(?:ora)?s?\\s*(?:y|con)?\\s*(media|cuarto|\\d{1,2})\\s*(?:m(?:in(?:uto)?s?)?)?\\b`), m => {
      const extra = m[2] === 'media' ? 30 : m[2] === 'cuarto' ? 15 : Number(m[2]);
      if (extra > 59) return false;
      r.dur = r.dur || num(m[1]) * 60 + extra;
    }) ||
    toma(re(`\\b${prep}media\\s+hora\\b`), () => { r.dur = r.dur || 30; }) ||
    toma(re(`\\b${prep}(?:un\\s+)?cuarto\\s+de\\s+hora\\b`), () => { r.dur = r.dur || 15; }) ||
    toma(re(`\\b${prep}(\\d{1,2})[.,](\\d)\\s*h(?:ora)?s?\\b`), m => { r.dur = r.dur || Math.round((Number(m[1]) + Number(m[2]) / 10) * 60); }) ||
    toma(re(`\\b${prep}(${NUM})\\s*h(?:r|ora)?s?\\b`), m => {
      const h = num(m[1]);
      if (h > 12 && h < 24 && !r.start) return fijar(h * 60); // «20 h» es una hora del día
      if (!(h > 0 && h <= 24)) return false;
      r.dur = r.dur || h * 60;
    }) ||
    toma(re(`\\b${prep}(${NUM})\\s*(?:m|min|mins|minutos?)\\b`), m => { const x = num(m[1]); if (!x) return false; r.dur = r.dur || Math.min(1440, x); }) ||
    toma(/\b(\d{1,3})\s?(?:'|’|′)/, m => { r.dur = r.dur || Number(m[1]); });

    // 6) Fecha
    const futura = (dia, mes, anio) => {
      const h = deYmd(hoy);
      let y = anio || h.getFullYear(), m = mes == null ? h.getMonth() : mes, d = new Date(y, m, dia);
      if (d.getDate() !== dia) return '';
      if (!anio && aYmd(d) < hoy) { d = mes == null ? new Date(y, m + 1, dia) : new Date(y + 1, m, dia); if (d.getDate() !== dia) return ''; }
      return aYmd(d);
    };
    toma(re(`\\b(?:el\\s+)?(?:${DIA}\\s+)?(?:dia\\s+)?(\\d{1,2})\\s+(?:de\\s+)?(${MES})\\b(?:\\s+(?:de|del)\\s+(\\d{4}))?`), m => { const f = futura(Number(m[1]), mesDe(m[2]), Number(m[3]) || 0); if (!f) return false; r.fecha = f; }) ||
    toma(/\b(?:el\s+)?(\d{1,2})\/(\d{1,2})(?:\/(\d{2,4}))?\b/, m => { const a = Number(m[3]) || 0, f = Number(m[2]) <= 12 && Number(m[2]) > 0 ? futura(Number(m[1]), Number(m[2]) - 1, a && a < 100 ? 2000 + a : a) : ''; if (!f) return false; r.fecha = f; }) ||
    toma(/\bpasado\s+manana\b/, () => { r.fecha = mas(hoy, 2); }) ||
    toma(re(`\\b(?:en|dentro\\s+de)\\s+(${NUM})\\s+(dias?|semanas?)\\b`), m => { r.fecha = mas(hoy, num(m[1]) * (/^s/.test(m[2]) ? 7 : 1)); }) ||
    toma(re(`\\b(?:(?:para\\s+)?(?:el|este)\\s+)?(proximo\\s+)?(${DIA})(?:\\s+que\\s+(?:viene|entra))?(?:\\s+(\\d{1,2}))?\\b`), m => {
      const d = diaDe(m[2]), h = (d - dow(hoy) + 7) % 7;
      if (d < 0) return false;
      if (m[3]) { const f = futura(Number(m[3])); if (f && dow(f) === d) { r.fecha = f; return; } return false; } // «viernes 25»
      r.fecha = mas(hoy, h || 7);
    }) ||
    toma(/\b(?:el\s+dia|el)\s+(\d{1,2})\b(?!\s*(?:%|preguntas|reactivos|casos))/, m => { const f = Number(m[1]) >= 1 && Number(m[1]) <= 31 ? futura(Number(m[1])) : ''; if (!f) return false; r.fecha = f; }) ||
    toma(/\besta\s+(noche|tarde)\b/, m => { r.fecha = hoy; parte = m[1]; }) ||
    toma(/\bhoy\b/, () => { r.fecha = hoy; }) ||
    toma(/(?:^|\s)(?:para\s+)?manana\b/, m => (/\b(?:la|una|cada|rutina\s+de)\s*$/.test(n.slice(0, m.index)) ? false : (r.fecha = mas(hoy, 1), true)));
    // Parte del día suelta: «en la noche»
    toma(re(`\\b${PARTE}\\b`), m => { parte = leerParte(m[0]); });
    if (/\brutina\s+de\s+manana\b/.test(n)) parte = parte || 'manana'; // es el nombre de la rutina, no el día siguiente
    if (parte && !r.start) r.start = { manana: '08:00', tarde: '16:00', noche: '20:00', madrugada: '05:00', mediodia: '12:00' }[parte] || '';
    else if (parte && inferida && (parte === 'tarde' || parte === 'noche') && aMin(r.start) < 720) r.start = aHora(aMin(r.start) + 720);
    // «a las 9» dicho a las 8 de la noche es a las 21:00
    else if (!parte && inferida && (!r.fecha || r.fecha === hoy) && !r.repeat && ahora >= 0 && aMin(r.start) < 720 && aMin(r.start) <= ahora && aMin(r.start) + 720 > ahora) r.start = aHora(aMin(r.start) + 720);

    if (r.solo.length && !r.repeat && !r.fecha) r.repeat = 'daily';
    if (r.repeat && r.repeat !== 'none' && !r.fecha) r.fecha = primerDia(r, hoy);

    // 7) Lo que queda es el título
    let t = orig.replace(/\s+([,.;:])/g, '$1').replace(/\s+/g, ' ').trim();
    for (let i = 0; i < 6; i++) t = t.replace(/^[\s,;:.–-]+|[\s,;:–-]+$/g, '').replace(/\s+(?:a|al|de|del|el|la|las|los|por|para|durante|en|y|e|cada|desde)$/i, '').replace(/^(?:a|y|de|por|para|en)\s+/i, x => (r.algo ? '' : x));
    r.titulo = t ? t.charAt(0).toUpperCase() + t.slice(1) : '';
    r.cat = categoriaDeTexto(r.titulo);
    r.emoji = r.cat || EMOJIS.some(([x]) => x.test(plano(r.titulo))) ? emojiDe(r.titulo, r.cat || 'personal') : '';
    return r;
  }

  // Primer día, desde `desde`, en que cae la repetición (sin mirar el rol).
  function primerDia(a, desde) {
    for (let i = 0; i < 7; i++) {
      const d = mas(desde, i), wd = dow(d);
      if (a.repeat === 'weekdays' ? wd >= 1 && wd <= 5 : a.repeat === 'dias' || (a.repeat === 'weekly' && a.dias && a.dias.length) ? a.dias.includes(wd) : true) return d;
    }
    return desde;
  }

  // ---------- Textos ----------
  const DIAS_LETRA = ['D', 'L', 'M', 'X', 'J', 'V', 'S'];
  const unir = l => (l.length < 2 ? l.join('') : `${l.slice(0, -1).join(', ')} y ${l[l.length - 1]}`);
  const enOrden = dias => [...dias].sort((a, b) => ((a + 6) % 7) - ((b + 6) % 7));
  const NOMBRE_SOLO = { guardia: 'en guardia', posguardia: 'en posguardia', libre: 'sin guardia' };
  function textoRepite(a) {
    const base = { daily: 'Todos los días', weekdays: 'Lunes a viernes', weekly: 'Cada semana', mensual: 'Cada mes' }[a.repeat] ||
      (a.repeat === 'dias' ? unir(enOrden(a.dias || []).map(d => DIAS_LETRA[d])) : '');
    if (!base) return '';
    const solo = (a.solo || []).length && a.solo.length < 3 ? a.solo : [];
    return base + (solo.length ? ` · ${unir(solo.map(x => NOMBRE_SOLO[x]))}` : '');
  }
  function duracion(min) {
    min = Math.round(Number(min) || 0);
    if (min < 60) return `${min} min`;
    const h = Math.floor(min / 60), m = min % 60;
    return m ? `${h} h ${m} min` : `${h} h`;
  }
  // «1.5 h» para totales
  const horas = min => { const h = Math.round(min / 6) / 10; return `${h >= 10 ? Math.round(h) : h} h`; };

  // ---------- El día ----------
  const esRol = a => /^rol:/.test(a.sourceKey || '');   // la guardia puesta como actividad: es el fondo del día, no un bloque más
  const intervalo = a => { const s = aMin(a.start); return a.anytime || s == null ? null : [s, s + (Number(a.dur) || 30)]; };

  // Une los intervalos que se tocan. Entrada y salida: [[ini, fin], …] en minutos.
  function unirIntervalos(lista) {
    const o = lista.filter(x => x && x[1] > x[0]).map(x => [x[0], x[1]]).sort((a, b) => a[0] - b[0]), out = [];
    o.forEach(x => { const u = out[out.length - 1]; if (u && x[0] <= u[1]) u[1] = Math.max(u[1], x[1]); else out.push(x); });
    return out;
  }
  // Ratos libres de al menos `minimo` minutos entre `desde` y `hasta`.
  function huecos(ocupados, desde, hasta, minimo) {
    const out = [];
    let t = desde;
    unirIntervalos(ocupados).forEach(([a, b]) => { if (a - t >= minimo && a <= hasta) out.push([t, a]); t = Math.max(t, b); });
    if (hasta - t >= minimo) out.push([t, hasta]);
    return out;
  }
  // Con qué se empalma cada actividad: { id: 'título de la otra' }
  function empalmes(acts) {
    const con = {}, l = acts.filter(a => !esRol(a) && intervalo(a));
    for (let i = 0; i < l.length; i++) for (let j = i + 1; j < l.length; j++) {
      const [a1, b1] = intervalo(l[i]), [a2, b2] = intervalo(l[j]);
      if (a1 < b2 && a2 < b1) { con[l[i].id] = con[l[i].id] || l[j].title; con[l[j].id] = con[l[j].id] || l[i].title; }
    }
    return con;
  }
  // Reparte las actividades del día: lo que va ahora, lo que se pasó, lo que sigue, sin hora y hechas.
  function clasificar(acts, { hecha, ahora, esHoy }) {
    const g = { ahora: null, siguiente: null, vencidas: [], siguientes: [], sinHora: [], hechas: [] };
    const conHora = [];
    acts.forEach(a => {
      if (hecha(a)) g.hechas.push(a);
      else if (!intervalo(a)) g.sinHora.push(a);
      else conHora.push(a);
    });
    conHora.sort((a, b) => aMin(a.start) - aMin(b.start));
    if (!esHoy) { g.siguientes = conHora; return g; }
    const corre = conHora.filter(a => { const [s, f] = intervalo(a); return ahora >= s && ahora < f; });
    g.ahora = corre.filter(a => !esRol(a)).pop() || corre[0] || null;
    conHora.forEach(a => {
      if (a === g.ahora) return;
      const [s, f] = intervalo(a);
      if (f <= ahora) g.vencidas.push(a);
      else if (s <= ahora || g.ahora || g.siguiente) g.siguientes.push(a);
      else g.siguiente = a;
    });
    return g;
  }
  // Acomoda pendientes en los ratos libres, en orden, sin mover lo que ya tiene hora. Lo que tendría que empezar pasada la medianoche
  // ya no es de hoy: va a `fuera`. Devuelve { plan: [{id, start}], fuera: [id] }.
  function acomodar({ pendientes, ocupados, desde, hasta, aire = 5 }) {
    const busy = ocupados.map(x => [x[0], x[1]]), plan = [], fuera = [];
    const redondo = t => Math.ceil(t / 5) * 5;
    pendientes.forEach(p => {
      const dur = Math.max(5, Number(p.dur) || 30);
      const h = huecos(busy, redondo(desde), hasta, dur).find(([a, b]) => redondo(a) < 1440 && b - redondo(a) >= dur);
      if (!h) { fuera.push(p.id); return; }
      const s = redondo(h[0]);
      plan.push({ id: p.id, start: aHora(s) });
      busy.push([Math.max(0, s - aire), s + dur + aire]);
    });
    return { plan, fuera };
  }

  // ---------- La semana ----------
  // Tramos de guardia que caen dentro del día: la de hoy hasta medianoche y lo que falta de la de ayer. Entrada: { ent, dur } en minutos.
  const tramosGuardia = (hoy, ayer) => hoy.map(g => [g.ent, Math.min(1440, g.ent + g.dur)]).concat(ayer.filter(g => g.ent + g.dur > 1440).map(g => [0, Math.min(1440, g.ent + g.dur - 1440)]));
  // Minutos por categoría de un día; lo que se empalma dentro de una categoría no se cuenta doble (el pase de visita dentro de la guardia).
  function minutosPorCategoria(acts, guardia) {
    const inter = {}, suelto = {};
    acts.forEach(a => {
      if (esRol(a)) return;
      const c = catDe(a), x = intervalo(a);
      if (x) (inter[c] = inter[c] || []).push([x[0], Math.min(1440, x[1])]);
      else suelto[c] = (suelto[c] || 0) + (Number(a.dur) || 0);
    });
    if (guardia && guardia.length) inter.hospital = (inter.hospital || []).concat(guardia);
    const out = {};
    CATEGORIAS.forEach(({ id }) => {
      const m = unirIntervalos(inter[id] || []).reduce((s, [a, b]) => s + b - a, 0) + (suelto[id] || 0);
      if (m) out[id] = m;
    });
    return out;
  }
  const sumar = (a, b) => { Object.keys(b).forEach(k => { a[k] = (a[k] || 0) + b[k]; }); return a; };

  // ---------- Avances ----------
  // Constancia de lo que se repite: últimas veces que tocó, racha y porcentaje. `toca(a, ymd)` y `hecha(a, ymd)` los da la app.
  function habitos(acts, { toca, hecha, hoy, dias = 28, muestra = 10 }) {
    return acts.filter(a => a.repeat && a.repeat !== 'none' && !esRol(a)).map(a => {
      const veces = [];
      for (let i = 0; i < 120 && (i < dias || veces.length < 60); i++) {
        const d = mas(hoy, -i);
        if (d < a.date) break;
        if (toca(a, d)) veces.push({ ymd: d, hecha: !!hecha(a, d), i });
      }
      const pend = veces.length && veces[0].i === 0 && !veces[0].hecha; // la de hoy todavía cuenta
      const cerradas = pend ? veces.slice(1) : veces, rec = cerradas.filter(v => v.i < dias);
      let racha = 0;
      for (const v of cerradas) { if (!v.hecha) break; racha++; }
      const hechas = rec.filter(v => v.hecha).length;
      return { id: a.id, act: a, ultimas: veces.slice(0, muestra).reverse(), total: rec.length, hechas, pct: rec.length ? Math.round((hechas / rec.length) * 100) : null, racha };
    }).filter(h => h.ultimas.length);
  }
  // 12 semanas de lunes a domingo; nivel 0–4 según lo cumplido. `dia(ymd)` → { total, hechas, tipo }
  function calor(dia, hoy, semanas = 12) {
    const lunes = mas(hoy, -((dow(hoy) + 6) % 7)), out = [];
    for (let s = semanas - 1; s >= 0; s--) {
      const fila = [];
      for (let d = 0; d < 7; d++) {
        const ymd = mas(lunes, -7 * s + d), futuro = ymd > hoy, x = futuro ? { total: 0, hechas: 0, tipo: '' } : dia(ymd);
        const pct = x.total ? x.hechas / x.total : 0;
        fila.push({ ymd, futuro, total: x.total, hechas: x.hechas, tipo: x.tipo, nivel: !x.total || !x.hechas ? 0 : pct >= 1 ? 4 : pct >= 0.7 ? 3 : pct >= 0.4 ? 2 : 1 });
      }
      out.push(fila);
    }
    return out;
  }
  // Días seguidos con al menos 60 % hecho. No la rompen los días sin nada planeado, el de hoy ni los de guardia o posguardia.
  function diasSeguidos(dia, hoy, umbral = 0.6, tope = 365) {
    let n = 0;
    for (let i = 0; i < tope; i++) {
      const x = dia(mas(hoy, -i));
      if (!x) break;
      if (x.total && x.hechas / x.total >= umbral) n++;
      else if (x.total && i > 0 && x.tipo !== 'guardia' && x.tipo !== 'posguardia') break;
    }
    return n;
  }

  // ---------- Enfoque por ciclos ----------
  const MODOS = { continuo: null, '25/5': [25, 5], '50/10': [50, 10] };
  // Fases en segundos para `trabajo` segundos de enfoque, con descansos en medio (nunca al final).
  function fases(trabajo, modo) {
    const c = MODOS[modo];
    if (!c || trabajo <= c[0] * 60) return [{ tipo: 'enfoque', seg: trabajo, n: 1 }];
    const out = [];
    for (let resta = trabajo, n = 1; resta > 0; n++) {
      let seg = Math.min(resta, c[0] * 60);
      if (resta - seg > 0 && resta - seg < 300) seg = resta; // un resto de menos de 5 min se queda en el mismo ciclo
      out.push({ tipo: 'enfoque', seg, n });
      resta -= seg;
      if (resta > 0) out.push({ tipo: 'descanso', seg: c[1] * 60, n });
    }
    return out;
  }
  const totalFases = f => f.reduce((s, x) => s + x.seg, 0);
  function faseEn(f, t) {
    let ini = 0;
    for (let i = 0; i < f.length; i++) { if (t < ini + f[i].seg) return { i, ...f[i], resta: ini + f[i].seg - t, fin: false }; ini += f[i].seg; }
    return { i: f.length - 1, ...f[f.length - 1], resta: 0, fin: true };
  }
  // Segundos de trabajo (sin descansos) en los primeros `t` segundos.
  const trabajoHasta = (f, t) => { let ini = 0, s = 0; f.forEach(x => { if (x.tipo === 'enfoque') s += Math.max(0, Math.min(x.seg, t - ini)); ini += x.seg; }); return s; };

  return {
    CATEGORIAS, categoria, catDe, categoriaDeTexto, emojiDe, parseRapido, primerDia, plano,
    textoRepite, duracion, horas, unir, enOrden, DIAS_LETRA,
    esRol, intervalo, unirIntervalos, huecos, empalmes, clasificar, acomodar,
    tramosGuardia, minutosPorCategoria, sumar, habitos, calor, diasSeguidos,
    MODOS, fases, totalFases, faseEn, trabajoHasta, mas, dow, aMin, aHora
  };
});
