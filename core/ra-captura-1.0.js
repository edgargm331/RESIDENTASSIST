/* Resident Assist - nucleo compartido RACaptura 1.0.0 (26 dic 2026): capturar a un paciente en segundos.
   1) leer(texto): «Rosa Perez 61 F 58 kg cama 4 alergia penicilina fractura de cadera» -> cada dato en su campo. Reglas fijas: sin IA, sin red y sin
      guardar nada. Lo que no reconoce lo dice; nunca adivina un numero sin unidad (salvo la edad pegada al nombre).
   2) En cada especialidad: boton (+) abajo a la derecha, ese renglon arriba de la ficha y, en los campos de numeros, el teclado numerico y el
      contenido seleccionado al tocarlo, para escribir encima. El medico revisa y guarda con los botones de siempre de su app.
   Sintaxis ES5. Uso: <script defer src="../../core/ra-captura-1.0.js" data-ra-app="mg"></script>. Pruebas: pruebas/ra-captura-1.0.test.cjs */
(function (root) {
  "use strict";

  var VERSION = "1.0.0";

  /* ------------------------------------------------------------------ 1. Leer el renglon */
  function plano(s) { /* sin acentos y en minusculas, del MISMO largo: los indices valen en los dos */
    var r = "", i, c;
    for (i = 0; i < s.length; i++) { c = s.charAt(i).normalize("NFD").charAt(0).toLowerCase(); r += c || s.charAt(i); }
    return r;
  }

  var NUM = { un: 1, uno: 1, una: 1, dos: 2, tres: 3, cuatro: 4, cinco: 5, seis: 6, siete: 7, ocho: 8, nueve: 9, diez: 10, once: 11, doce: 12, trece: 13, catorce: 14, quince: 15, dieciseis: 16,
    diecisiete: 17, dieciocho: 18, diecinueve: 19, veinte: 20, treinta: 30, cuarenta: 40, cincuenta: 50, sesenta: 60, setenta: 70, ochenta: 80, noventa: 90, cien: 100, ciento: 100 };
  var U = "(?:un[oa]?|dos|tres|cuatro|cinco|seis|siete|ocho|nueve)";
  var D1 = "(?:diez|once|doce|trece|catorce|quince|dieciseis|diecisiete|dieciocho|diecinueve|veinte|veinti" + U + ")";
  var D2 = "(?:treinta|cuarenta|cincuenta|sesenta|setenta|ochenta|noventa)(?: y " + U + ")?";
  var N = "(?:cien(?:to)?(?: (?:" + D2 + "|" + D1 + "|" + U + "))?|" + D2 + "|" + D1 + "|" + U + ")";
  function valorPalabra(t) {
    var s = 0;
    t.split(" ").forEach(function (p) {
      if (p === "y") return;
      if (NUM[p] !== undefined) s += NUM[p];
      else if (/^veinti/.test(p)) s += 20 + (NUM[p.slice(6)] || 0);
    });
    return s;
  }
  /* «sesenta y un años», «cama cuatro»: solo junto a su unidad o su palabra */
  function palabrasANumeros(o) {
    [new RegExp("\\b(" + N + ")(?= (?:anos?|meses|mes|dias?|semanas?|kilos?|kilogramos?|kg|centimetros?|cm|sdg)\\b)", "g"), new RegExp("\\b((?:cama|cuna|cubiculo|sala|quirofano|edad|peso|talla|piso) )(" + N + ")\\b", "g")].forEach(function (re, k) {
      var p = plano(o), m, L = [];
      while ((m = re.exec(p))) L.push(k ? [m.index + m[1].length, m[2]] : [m.index, m[1]]);
      L.reverse().forEach(function (x) { o = o.slice(0, x[0]) + valorPalabra(x[1]) + o.slice(x[0] + x[1].length); });
    });
    return o;
  }

  var ALERGENO = "(?:penicilinas?|amoxicilina(?: ?/? ?(?:con )?(?:acido )?clavul[a-z]*)?|ampicilina|dicloxacilina|cefalosporinas?|cefalexina|ceftriaxona|cefotaxima|cefuroxima|betalactamicos?|carbapenemicos?|" +
    "sulfas?|sulfonamidas?|sulfametoxazol|trimetoprim(?: ?/? ?sulfa[a-z]*)?|tmp(?: ?/? ?smx)?|aines?|aspirina|acido acetilsalicilico|ibuprofeno|naproxeno|diclofenaco|ketorolaco|metamizol|dipirona|" +
    "paracetamol|acetaminofen|tramadol|morfina|opioides?|buprenorfina|macrolidos?|eritromicina|azitromicina|claritromicina|clindamicina|quinolonas?|ciprofloxacino|levofloxacino|tetraciclinas?|doxiciclina|" +
    "metronidazol|vancomicina|aminoglucosidos?|gentamicina|amikacina|latex|yodo|medios? de contraste|contraste(?: yodado)?|mariscos?|camaron(?:es)?|pescado|huevo|cacahuates?|nuez|nueces|leche|polen|polvo|" +
    "lidocaina|anestesicos?(?: locales)?|insulina|heparina|fenitoina|carbamazepina|alopurinol|captopril|enalapril|losartan|clorhexidina|tela adhesiva)";
  var BETALACTAMICO = /penicilin|amoxicilin|ampicilin|dicloxacilin|cefalosporin|cefalexin|ceftriaxon|cefotaxim|cefuroxim|betalactamic|carbapenem/;
  /* Palabras que dicen que un trozo es un diagnostico y no un nombre (sin sufijos sueltos: «Paloma», «Eufemia» e «Hipatia» son personas) */
  var CLINICA = new RegExp("\\b(?:fracturas?|fx|luxacion|esguince|dolor|trauma[a-z]*|tce|politrauma[a-z]*|herida|quemadura|absceso|neumonia|nac|ivu|hta|dm|dm1|dm2|diabetes|diabetic[oa]|hipertens[a-z]*|epoc|asma|icc|iam|sca|evc|erc|lra|sepsis|" +
    "choque|hernia|parto|cesarea|embaraz[a-z]*|preeclampsia|eclampsia|aborto|amenaza|hemorragia|sangrado|fiebre|tos|disnea|vomitos?|diarrea|deshidratacion|crisis|convuls[a-z]*|epilepsia|delirium|demencia|depresion|ansiedad|esquizofrenia|" +
    "psicosis|ideacion|intoxicacion|postoperad[oa]|postqx|preop|insuficiencia|sindrome|probable|infeccion|obstruccion|colico|litiasis|tumor|cancer|masa|trombosis|embolia|infarto|arritmia|fibrilacion|cefalea|migrana|vertigo|sincope|caida|control|valoracion|revision|seguimiento|curacion|" +
    "crup|varicela|dengue|covid|influenza|gripa|exantema|urticaria|erisipela|acne|anemia|gota|lumbago|parkinson|alzheimer|glaucoma|catarata|ojo|perdida|hipoacusia|epistaxis|ictericia|retencion|hematuria|anuria|puerperio|trabajo|ruptura|" +
    "rodilla|cadera|hombro|tobillo|muneca|codo|columna|femur|tibia|humero|radio|clavicula|pelvis|abdomen|abdominal|toracico|agud[oa]|cronic[oa]|enfermedad(?:es)?|" +
    "[a-z]{3,}(?:itis|osis|iasis|algia|ectomia|plejia|paresia|rragia)|(?:carcin|aden|melan|lip|hemat|sarc|linf|gli)oma|(?:an|leuc|bacteri|glic|natr|kal|ur|hipox|isqu|toxi)emia|(?:cardio|neuro|nefro|encefalo|retino|hepato|coagulo|artro|menisco)patia)\\b");
  /* «HTA 10 años»: el tiempo de una enfermedad cronica, no la edad */
  var CRONICA = /\b(?:hta|has|dm|dm1|dm2|diabetes(?: mellitus)?(?: tipo)?(?: ?[12])?|diabetic[oa]|hipertension(?: arterial)?|hipertens[oa]|epoc|asma|erc|icc|epilepsia|hipotiroidismo|artritis(?: reumatoide)?|parkinson|lupus|vih|tabaquismo|fumador[a]?|fuma|alcoholismo|tratamiento|tx|casad[oa]|viud[oa]) (?:de |por |x |hace )?$/;
  var RELLENO = /^(?:paciente|pte|px|es|ingresa|acude|consulta|cursa|cuenta|de|del|con|y|e|el|la|los|las|que|quien|refiere|presenta|sexo|edad|peso|pesa|talla|mide|por|a|al|en|es|se|su|un|una|anos?|tiene|sr|sra|srta|senor|senora|don|dona|diagnostico|dx|alergias?|nombre|:|-|\.)\.?\s+|\s+(?:de|del|con|y|e|el|la|los|las|que|en|por|a|al|se|su|sexo|peso|pesa|edad|:|-)$/;

  function numero(s) { return parseFloat(String(s).replace(",", ".")); }
  function titulo(s) {
    var letras = s.replace(/[^A-Za-zÀ-ÿ]/g, "");
    if (letras && letras !== letras.toLowerCase() && letras !== letras.toUpperCase()) return s; /* ya lo escribio con mayusculas y minusculas */
    return s.toLowerCase().split(" ").map(function (p, i) { return i && /^(?:de|del|la|las|los|y|e)$/.test(p) ? p : /^(?:[a-zñ]\.)+[a-zñ]?\.?$/.test(p) || /^rn$/.test(p) ? p.toUpperCase() : p.charAt(0).toUpperCase() + p.slice(1); }).join(" ");
  }
  function iniciales(nombre) {
    var s = String(nombre || "").trim();
    if (/^(?:[A-Za-zÑñ]\.?){2,5}$/.test(s) && (s.indexOf(".") > 0 || s === s.toUpperCase())) return s.replace(/\./g, "").toUpperCase().split("").join(".") + ".";
    var L = s.split(/[\s.]+/).filter(function (p) { return p && !/^(?:de|del|la|las|los|y|e|sr|sra|rn)$/i.test(p); }).map(function (p) { return p.charAt(0).toUpperCase(); }).slice(0, 5);
    return L.length ? L.join(".") + "." : "";
  }

  /* op.pedi: sin unidad no hay edad y «3 m» son meses · op.gyo: «38 semanas» son de embarazo */
  function leer(texto, op) {
    op = op || {};
    var o = palabrasANumeros(String(texto || "").normalize("NFC").replace(/[\r\n\t]+/g, ", ").replace(/[¦|]/g, " ").replace(/\s+/g, " ").trim().slice(0, 600));
    var p = plano(o), r = { nombre: "", edad: null, unidad: "", sexo: "", peso: null, talla: null, cama: "", expediente: "", alergias: "", betalactamico: false, dx: "", sdg: "", g: null, p: null, c: null, a: null, cr: null, tfg: null, asa: "", fnac: "", resto: [] };
    var primero = -1, iEdad = -1; /* donde empieza el primer dato reconocido: antes de el va el nombre */
    var esEdad = false;
    function quita(i, n) { if (esEdad) { iEdad = i; esEdad = false; } var z = new Array(n + 1).join("¦"); o = o.slice(0, i) + z + o.slice(i + n); p = p.slice(0, i) + z + p.slice(i + n); if (primero < 0 || i < primero) primero = i; }
    function saca(re, fn) { /* la primera coincidencia que fn acepte */
      var g = new RegExp(re.source, "g"), m;
      while ((m = g.exec(p))) { if (!m[0]) { g.lastIndex++; continue; } if (/^\d/.test(m[0]) && /\d[.,\/]$/.test(p.slice(0, m.index))) continue; if (fn(m, o.slice(m.index, m.index + m[0].length))) { quita(m.index, m[0].length); return true; } }
      return false;
    }
    function antes(i) { return p.slice(Math.max(0, i - 28), i); }
    function despues(i) { return p.slice(i, i + 24); }

    saca(/\b(?:nacimiento|nacio(?: el)?|nac|f\.? ?n\.?|fecha de nacimiento)\.? ?:? ?(\d{1,2})[\/.-](\d{1,2})[\/.-](\d{4}|\d{2})\b/, function (m) {
      var d = +m[1], me = +m[2], a = +m[3], hoy = op.hoy ? new Date(op.hoy) : new Date();
      if (a < 100) a += a > hoy.getFullYear() % 100 ? 1900 : 2000;
      var f = new Date(a, me - 1, d);
      if (f.getFullYear() !== a || f.getMonth() !== me - 1 || f.getDate() !== d || f > hoy || a < 1900) return false;
      r.fnac = a + "-" + ("0" + me).slice(-2) + "-" + ("0" + d).slice(-2);
      var an = hoy.getFullYear() - a - (hoy.getMonth() < me - 1 || (hoy.getMonth() === me - 1 && hoy.getDate() < d) ? 1 : 0), dias = Math.floor((hoy - f) / 86400000);
      if (an >= 2) { r.edad = an; r.unidad = "a"; } else if (dias >= 31) { r.edad = Math.floor(dias / 30.4375); r.unidad = "m"; } else { r.edad = dias; r.unidad = "d"; }
      return true;
    });
    saca(/\bg ?(\d{1,2}) ?,? ?p ?(\d{1,2})(?: ?,? ?c ?(\d))?(?: ?,? ?a ?(\d))?\b/, function (m) { r.g = +m[1]; r.p = +m[2]; r.c = m[3] === undefined ? null : +m[3]; r.a = m[4] === undefined ? null : +m[4]; return true; });
    saca(new RegExp("\\b(?:embarazo de )?(\\d{1,2})(?: ?[.+,] ?([0-6]))? ?(?:sdg|semanas? de (?:gestacion|embarazo)|sem\\.? de gestacion" + (op.gyo ? "|semanas?|sem" : "") + ")\\b(?! de evolucion)"), function (m) {
      if (+m[1] < 3 || +m[1] > 43) return false;
      r.sdg = m[1] + (m[2] ? "." + m[2] : ""); return true;
    });
    saca(/\b(?:creatinina|creat|cr) ?:? ?(?:de )?(\d{1,2}(?:[.,]\d{1,2})?)(?: ?mg\/?dl)?\b/, function (m) { var v = numero(m[1]); if (v < 0.1 || v > 25) return false; r.cr = v; return true; });
    saca(/\b(?:tfge?|fg|depuracion) ?:? ?(?:de )?(\d{1,3})(?: ?ml(?:\/min)?)?\b/, function (m) { if (+m[1] < 3 || +m[1] > 200) return false; r.tfg = +m[1]; return true; });
    saca(/\basa ?:? ?(iv|v|iii|ii|i|[1-5])\b/, function (m) { r.asa = { "1": "I", "2": "II", "3": "III", "4": "IV", "5": "V" }[m[1]] || m[1].toUpperCase(); return true; });
    /* Signos y laboratorios no van en la ficha: se apartan para que ninguno pase por edad o peso */
    var aparta = /\b(?:(?:ta|pa|t\/a) ?:? ?\d{2,3} ?\/ ?\d{2,3}(?: ?mm ?hg)?|(?:fc|fr|temp(?:eratura)?|t|sat|spo2|so2|sato2|glucosa|glu|dxtx|glasgow|gcs|eva|hb|inr|k|na) ?:? ?\d{1,3}(?:[.,]\d{1,2})?(?: ?(?:%|lpm|rpm|grados|c\b|mg\/?dl))?)/;
    while (saca(aparta, function (m, t) { if (/^eva/i.test(t) && (!/^EVA/.test(t) || parseInt(t.replace(/\D+/, ""), 10) > 10)) return false; r.resto.push(t); return true; })) { /* todos */ }
    var camas = [];
    while (camas.length < 3 && saca(/\b(cama|cuna|cubiculo|cuarto|habitacion|sala|quirofano|qx|box|choque|obs|toco|piso)(?: ?(?:no\.?|num\.?|#))? ?:? ?([a-z]{0,3}[- ]?\d{1,4}(?:-?[a-z](?![a-z]))?)(?![\d.,]*\d)\b/, function (m, t) { t = t.replace(/\s+/g, " ").replace(/ ?: ?/, " "); camas.push(t.charAt(0).toUpperCase() + t.slice(1)); return true; })) { /* piso, sala y cama */ }
    r.cama = camas.join(" · ");
    saca(/\b(?:expediente|exp|folio|registro) ?\.? ?(?:no\.?|num\.?|#)? ?:? ?([a-z0-9]{1,6}(?:-?[a-z0-9]{1,8}){0,3})\b/, function (m, t) { if (!/\d/.test(m[1])) return false; r.expediente = t.slice(t.length - m[1].length).toUpperCase(); return true; });
    function esCambio(i) { return /(?:baj[oa]|perdi[od][a-z]*|subio|gano|aument[a-z]*|adelgaz[a-z]*|disminu[a-z]*|imc|carg[a-z]*|levant[a-z]*|ideal|habitual|previo) ?:? ?(?:de )?$/.test(antes(i)); }
    function kg(m) { var v = numero(m[1]); if (v < 0.3 || v > 350 || esCambio(m.index)) return false; r.peso = v; return true; }
    saca(/\bpes[oa] ?:? ?(?:de |actual ?:? ?(?:de )?)?(\d{1,3}(?:[.,]\d{1,3})?) ?(?:kilogramos?|kilos?|kgs?|k)\b(?! ?\/)/, kg) ||
      saca(/\b(\d{1,3}(?:[.,]\d{1,3})?) ?(?:kilogramos?|kilos?|kgs?|k)\b(?! ?\/)/, kg) ||
      saca(/\bpes[oa] ?:? ?(?:de )?(\d{1,3}(?:[.,]\d{1,3})?)\b(?! ?(?:g|gr|grs|gramos)\b)/, function (m) { var v = numero(m[1]); if (v < 0.3 || v > 350) return false; r.peso = v; return true; }) ||
      saca(/(?:\bpes[oa] ?:? ?(?:de )?)?\b(\d{3,4}) ?(?:gramos|grs?|g)\b/, function (m) { var v = +m[1]; if (v < 300 || v > 9900 || !(op.pedi || /^pes/.test(m[0]) || /\b(?:rn|recien nacid[oa])\b/.test(p))) return false; r.peso = Math.round(v) / 1000; return true; });
    saca(/(?:\b(?:talla|mide|estatura|altura) ?:? ?(?:de )?)?\b([12][.,]\d{1,2}) ?(?:metros?|mts?|m)\b/, function (m) { var v = Math.round(numero(m[1]) * 100); if (v > 230) return false; r.talla = v; return true; }) ||
      saca(/\b(?:talla|mide|estatura|altura) ?:? ?(?:de )?([12][.,]\d{1,2})\b/, function (m) { var v = Math.round(numero(m[1]) * 100); if (v > 230) return false; r.talla = v; return true; }) ||
      saca(/(?:\b(?:talla|mide|estatura|altura) ?:? ?(?:de )?)?\b(\d{2,3}(?:[.,]\d)?) ?(?:centimetros?|cms?)\b/, function (m) { var v = numero(m[1]); if (v < 25 || v > 230) return false; r.talla = v; return true; }) ||
      saca(/\b(?:talla|mide|estatura|altura) ?:? ?(?:de )?(\d{2,3}(?:[.,]\d)?)\b/, function (m) { var v = numero(m[1]); if (v < 25 || v > 230) return false; r.talla = v; return true; });

    /* Edad. «DM2 de 10 años», «hace 3 días» y «2 semanas de evolución» son tiempos, no edades */
    function esTiempo(i, n) {
      var a = antes(i), d = despues(i + n);
      return /(?:hace|desde|durante|por|hasta|cada|en|tras) (?:hace )?$/.test(a) || /^ ?(?:de evolucion|de diagnostic|de tratamiento|atras|previos)/.test(d) || (/ de $/.test(a) && CLINICA.test(a)) || CRONICA.test(a);
    }
    function pon(v, u, tope) { if (!(v >= 0) || v > tope) return false; r.edad = v; r.unidad = u; esEdad = true; return true; }
    var genero = { f: "F", fem: "F", femenino: "F", femenina: "F", mujer: "F", nina: "F", m: "M", masc: "M", masculino: "M", masculina: "M", hombre: "M", varon: "M", nino: "M" };
    /* Lo que va pegado al nombre, al principio, es la edad aunque la app no sea de ninos: «Luis 8 meses» */
    function trasElNombre(i) { var a = p.slice(0, i); return /^[^\d¦,;]{2,60},? ?$/.test(a) && !CLINICA.test(a); }
    if (r.edad === null) {
      saca(/\b(\d{1,2}) ?(?:anos?|a) ?(?:y |con )?(\d{1,2}) ?(?:meses|mes|m)\b/, function (m) { if (+m[2] > 11 || esTiempo(m.index, m[0].length)) return false; return +m[1] < 3 ? pon(+m[1] * 12 + +m[2], "m", 60) : pon(Math.round((+m[1] + m[2] / 12) * 10) / 10, "a", 120); }) ||
      saca(/(?:\bedad ?:? ?(?:de )?)?\b(\d{1,3}(?:[.,]\d{1,2})?) ?(?:anos?|a)\b(?: de edad)?/, function (m) { return !esTiempo(m.index, m[0].length) && pon(numero(m[1]), "a", 120); }) ||
        saca(/\b(\d{1,2}(?:[.,]\d)?) ?(meses|mes|m|semanas?|sem|dias?|d|horas?|hrs?|h)\b(?: de (edad|vida|nacid[oa]))?/, function (m, t) {
          var u = m[2].charAt(0), seguro = !!m[3] || /\b(?:edad|rn|recien nacid[oa]|lactante) ?:? ?$/.test(antes(m.index)) || /\b(?:rn|recien nacid[oa]|lactante)\b/.test(p);
          if (u === "m" && m[2] === "m" && /M/.test(t)) return false; /* «5 M»: hombre, no meses */
          if (!(op.pedi || seguro || trasElNombre(m.index)) || esTiempo(m.index, m[0].length) || (/ de $/.test(antes(m.index)) && !seguro)) return false;
          var v = numero(m[1]);
          return u === "m" ? pon(v, "m", 60) : u === "s" ? pon(Math.round(v * 7), "d", 400) : u === "d" ? pon(v, "d", 400) : pon(0, "d", 1);
        }) ||
        saca(/\bedad ?:? ?(?:de )?(\d{1,3})\b/, function (m) { return !op.pedi && pon(+m[1], "a", 120); });
    }
    if (r.edad === null && !op.pedi) {
      saca(/\b(\d{1,3}) ?[,\/]? ?(femenin[oa]|masculin[oa]|mujer|hombre|varon|fem|masc|f|m)\b/, function (m) { if (!pon(+m[1], "a", 120)) return false; r.sexo = genero[m[2]]; return true; });
    }
    if (!r.sexo) saca(/\b(?:sexo ?:? ?)?(femenin[oa]|masculin[oa]|mujer|hombre|varon|nina|nino|fem|masc)\b\.?/, function (m) { r.sexo = genero[m[1]]; return true; });
    if (!r.sexo) saca(/\bsexo ?:? ?(f|m)\b/, function (m) { r.sexo = genero[m[1]]; return true; });
    if (!r.sexo) { /* una F o una M sola y en mayuscula */
      var ms = /(^|[\s,;¦\/])([FM])(?=$|[\s,;.¦\/])/.exec(o);
      if (ms) { r.sexo = ms[2]; quita(ms.index + ms[1].length, 1); }
    }
    if (r.edad === null && !op.pedi) { /* «Rosa Pérez 61»: el primer número, pegado al nombre y sin unidad */
      var me = /^([^\d¦,;]{2,60}?),? (\d{1,3})(?=$|[\s,;¦])(?! ?[\/.%])/.exec(p);
      if (me && !CLINICA.test(me[1]) && +me[2] >= 1 && +me[2] <= 110) { pon(+me[2], "a", 110); quita(me[0].length - me[2].length, me[2].length); }
    }

    /* Alergias */
    /* Primero la negacion completa: «niega alergias y crónicos» no puede terminar como diagnostico */
    var negado = saca(/\b(?:niega|sin|no(?: (?:tiene|refiere|presenta|hay))?) ([^¦,;.]*?)\balergias?\b((?: (?:a )?(?:medicament[a-z]*|conocid[a-z]*|alimentos|alimentari[a-z]*))*(?: (?:y|o|ni) [^¦,;.]*)?)/, function (m, s) {
      if (m[1] && !/(?:^| )(?:y|o|ni) $/.test(m[1])) return false; /* «sin fiebre, alergia a…» */
      r.alergias = "Negadas";
      if ((m[1] + " " + m[2]).replace(/\b(?:y|o|ni|a|de|otras?|medicament[a-z]*|conocid[a-z]*|alimentos|alimentari[a-z]*)\b/g, "").replace(/\s+/g, "")) r.resto.push(s.trim());
      return true;
    });
    if (!negado) negado = saca(/\b(?:no (?:es |son )?|niega ser |nunca ha sido )alergic[oa]s?\b[^¦,;.]*/, function () { r.alergias = "Negadas"; return true; });
    if (!negado) negado = saca(/\b(?:desconoce|ignora|se desconocen?|no sabe(?: si tiene| de)?) (?:las |sus |si es )?alerg[a-z]*\b/, function () { r.resto.push("alergias: se desconocen"); return true; });
    if (!negado && !saca(/\balergias? ?:? ?(?:negad[ao]s?|ningun[ao]|niega|no)(?: conocid[ao]s?)?\b|\bnkda\b/, function () { r.alergias = "Negadas"; return true; })) {
      var ma = /\b(?:rinitis|conjuntivitis|dermatitis|bronquitis|rinoconjuntivitis|asma|reaccion|choque|proctocolitis) alergic/.test(p) ? null : /\b(?:es |con )?alerg(?:ic[oa]s?|ias?)\b(?: (?:conocidas?|medicamentosas?))? ?:? ?(?:a |al )?(?:(?:la|el|las|los) )?/.exec(p);
      if (ma) {
        var ini = ma.index + ma[0].length, i = ini, une = new RegExp("^ ?(?:,|y|e|\\/|\\+|;) ?(?:a |al )?(?:(?:la|el|las|los) )?(" + ALERGENO + ")\\b"), uno = new RegExp("^" + ALERGENO + "\\b").exec(p.slice(ini)), L = [], x;
        if (uno) {
          L.push(o.slice(i, i + uno[0].length)); i += uno[0].length;
          if ((x = /^ ?\([^)¦]{2,40}\)/.exec(p.slice(i)))) { L[0] += " " + o.slice(i, i + x[0].length).trim(); i += x[0].length; }
          while ((x = une.exec(p.slice(i)))) { L.push(o.slice(i + x[0].length - x[1].length, i + x[0].length)); i += x[0].length; }
        } else { /* no esta en la lista: hasta la coma, hasta otra palabra clave o cuatro palabras */
          x = /^[a-z0-9\/ñ-]+(?: (?!(?:dx|diagnostico|por|con|presenta|refiere|acude)\b)[a-z0-9\/ñ-]+){0,3}/.exec(p.slice(ini));
          if (x) { L.push(o.slice(i, i + x[0].length)); i += x[0].length; }
        }
        if (L.length) { r.alergias = L.map(function (t) { t = t.trim(); return t.charAt(0).toUpperCase() + t.slice(1); }).join(", "); r.betalactamico = BETALACTAMICO.test(plano(r.alergias)); quita(ma.index, i - ma.index); }
        else { r.resto.push("alergia: ¿a qué?"); quita(ma.index, ma[0].length); }
      }
    }

    /* Diagnostico dicho con su nombre, y el paciente dicho con el suyo */
    saca(/\b(?:diagnosticos?|dxs?|idx|impresion diagnostica) ?:? ?(?:de )?([^¦;]{2,160}?)(?= ?(?:¦|;|$|\. ))/, function (m, t) { r.dx = limpia(t.slice(t.length - m[1].length)); return !!r.dx; });
    saca(/\b(?:de nombre|nombre|se llama) ?:? ?([a-z .'ñ-]{2,60}?)(?= ?(?:¦|,|;|$))/, function (m, t) { r.nombre = titulo(limpia(t.slice(t.length - m[1].length))); return !!r.nombre; });

    function limpia(s) {
      s = s.replace(/^[\s.,:;-]+|[\s,:;-]+$/g, "");
      var m; while ((m = RELLENO.exec(plano(s)))) s = m.index ? s.slice(0, m.index) : s.slice(m[0].length);
      return s.replace(/\s+/g, " ").trim();
    }
    /* Lo que quedo: el nombre es el primer trozo, o el que va pegado a la edad, si parece nombre; lo demas, el diagnostico */
    var pos = 0, trozos = [], rn = false;
    o.split(/([¦,;]+|\. )/).forEach(function (t) {
      var fin = pos + t.length, l = /^(?:[¦,;]+|\. )$/.test(t) ? "" : limpia(t), q;
      if (/^(?:rn|recien nacid[oa])$/.test(plano(l))) { rn = true; l = ""; }
      if (/^(?:paciente|pte|px|de|del|con|y|e|el|la|es|sr|sra|srta|don|dona)\.?$/.test(plano(l))) l = "";
      if (/[A-Za-zÀ-ÿ0-9]/.test(l)) {
        q = /^([^\d]{2,}?) (\d[\d.,\/]*(?: [A-Za-zñÑ%]{1,6})?)$/.exec(l); /* «Leo 5», sin decir si son años o meses: el numero se pregunta */
        if (q && pareceNombre(q[1])) { r.resto.push(q[2]); l = q[1]; }
        trozos.push({ t: l, primero: pos === 0 || primero < 0 || pos < primero, junto: iEdad >= 0 && fin <= iEdad && /^[¦,; ]*$/.test(o.slice(fin, iEdad)) });
      }
      pos = fin;
    });
    function pareceNombre(s) { var x = plano(s); return /^[a-zñ][a-zñ .'-]*$/.test(x) && x.split(" ").length <= 7 && !CLINICA.test(x); }
    if (!r.nombre) {
      var k = -1;
      trozos.forEach(function (x, n) { if (pareceNombre(x.t) && ((n === 0 && x.primero) || (x.junto && k < 0))) k = n; });
      if (k >= 0) { r.nombre = titulo(trozos.splice(k, 1)[0].t); if (/^(?:[A-Za-zñÑ]\.){1,4}[A-Za-zñÑ]$/.test(r.nombre)) r.nombre += "."; }
    }
    if (rn) r.nombre = r.nombre ? "RN " + r.nombre : "RN";
    var libres = [];
    trozos.forEach(function (x) { if (/[A-Za-zÀ-ÿ]{2}/.test(x.t) && !/^\d/.test(x.t) && !/\d{7}/.test(x.t)) libres.push(x.t); else r.resto.push(x.t); });
    if (libres.length) { if (!r.dx) r.dx = libres.join(", "); else r.resto = r.resto.concat(libres); }
    return r;
  }

  /* «Rosa del Carmen Pérez López» -> nombres y apellidos: los dos ultimos, con sus particulas; «María José Hernández» son dos nombres y un apellido */
  var SEGUNDOS = /^(?:jose|jesus|carlos|luis|antonio|manuel|guadalupe|fernanda|alejandr[ao]|isabel|elena|angel|angeles|eduardo|alberto|enrique|javier|miguel|francisco|daniel|david|andres|pablo|ignacio|ernesto|alfredo|arturo|ricardo|roberto|rafael|raul|sofia|lucia|teresa|carmen|luisa|cristina|patricia|laura|beatriz|victoria|valentina|camila|ximena|renata|paola|gabriel|emiliano|santiago|mateo|sebastian|leonardo|rosario|concepcion|del|de)$/;
  function separaNombre(s) {
    var w = String(s || "").trim().split(/\s+/).filter(Boolean), part = /^(?:de|del|la|las|los|y|e)$/i, i = w.length, n = 0;
    if (w.length < 2) return { nombres: w.join(" "), apellidos: "" };
    if (w.length === 3 && SEGUNDOS.test(plano(w[1])) && !part.test(w[1])) return { nombres: w[0] + " " + w[1], apellidos: w[2] };
    while (i > 1 && n < (w.length === 2 ? 1 : 2)) { i--; n++; while (i > 1 && part.test(w[i - 1])) i--; }
    return { nombres: w.slice(0, i).join(" "), apellidos: w.slice(i).join(" ") };
  }

  var UNI = { a: ["año", "años"], m: ["mes", "meses"], d: ["día", "días"] };
  /* Lo que se entendio, en palabras, para que el medico lo revise de un vistazo */
  function resumen(r) {
    var L = [];
    if (r.nombre) L.push(r.nombre);
    if (r.edad !== null) L.push(r.edad + " " + UNI[r.unidad][r.edad === 1 ? 0 : 1]);
    if (r.sexo) L.push(r.sexo === "F" ? "Femenino" : "Masculino");
    if (r.sdg) L.push(r.sdg + " SDG");
    if (r.g !== null) L.push("G" + r.g + " P" + r.p + (r.c !== null ? " C" + r.c : "") + (r.a !== null ? " A" + r.a : ""));
    if (r.peso !== null) L.push(r.peso + " kg");
    if (r.talla !== null) L.push(r.talla + " cm");
    if (r.cama) L.push(r.cama);
    if (r.expediente) L.push("Exp. " + r.expediente);
    if (r.alergias) L.push(r.alergias === "Negadas" ? "Niega alergias" : "Alergia: " + r.alergias);
    if (r.cr !== null) L.push("Cr " + r.cr);
    if (r.tfg !== null) L.push("TFG " + r.tfg);
    if (r.asa) L.push("ASA " + r.asa);
    if (r.dx) L.push("Dx: " + r.dx);
    return L;
  }

  /* ------------------------------------------------------------------ 2. En cada especialidad */
  var doc = root.document;
  var PLANTILLA_A = { modal: "modal-ficha", abre: "btn-new-patient", nuevo: "btn-ficha-nuevo", form: "ficha-form", foco: "ficha-nombre", fila: "[data-fid]", llave: "ra_v1_APP_active_ficha", lista: "ra_v1_APP_fichas", niega: "Niega", tabs: "calc urg more",
    c: { nombre: "ficha-nombre", fnac: "ficha-fnac", edad: "ficha-edad", euni: "ficha-euni", sexo: "ficha-sexo", peso: "ficha-peso", talla: "ficha-talla", cama: "ficha-folio", dx: "ficha-dx", alergias: "ficha-alergias", bl: "ficha-alergia-bl", sulfa: "ficha-alergia-sulfa",
      contraste: "ficha-reaccion", cr: "ficha-cr", sdg: "ficha-sdg", g: "ficha-g", p: "ficha-p", ces: "ficha-c", ab: "ficha-a" } };
  function con(base, o) { var r = {}, k; for (k in base) r[k] = base[k]; for (k in o) r[k] = o[k]; return r; }
  /* Que boton abre la ficha, cual la deja en blanco, donde va cada dato y en que pestañas estan sus escalas */
  var APPS = {
    mg: PLANTILLA_A, mi: PLANTILLA_A, cx: PLANTILLA_A, orl: PLANTILLA_A, oftalmo: PLANTILLA_A, derma: PLANTILLA_A,
    pedi: con(PLANTILLA_A, { lee: { pedi: true }, ej: "Mateo Ruiz 3 años 14.5 kg niega alergias crup leve" }),
    gyo: con(PLANTILLA_A, { lee: { gyo: true }, ej: "María López 28 años 38.4 SDG G2 P1 cama 3 niega alergias trabajo de parto" }),
    radio: con(PLANTILLA_A, { tabs: "calc rads cont lect more" }), uci: con(PLANTILLA_A, { tabs: "calc urg inf more" }),
    psiq: { modal: "modal-ficha", abre: "btn-px", nuevo: "btn-ficha-new", form: ".modal-section", foco: "ficha-ini", fila: "[data-ficha-id]", llave: "ra_v1_psiq_active_ficha", lista: "ra_v1_psiq_fichas", niega: "Negadas", tabs: "escalas urg mas",
      c: { ini: "ficha-ini", edad: "ficha-edad", sexo: "ficha-sexo", cama: "ficha-cama", alergias: "ficha-alergias", dx: "ficha-dx" } },
    geri: { modal: "modal-px", abre: "btn-px", nuevo: "btn-px-new", form: ".modal-section", foco: "px-in-ini", fila: "[data-px-sel]", llave: "ra_v1_geri_px_active", lista: "ra_v1_geri_px_list", niega: "Negadas", tabs: "vgi agudos mas",
      c: { ini: "px-in-ini", edad: "px-in-edad", sexo: "px-in-sexo", peso: "px-in-peso", tfg: "px-in-tfg", cama: "px-in-cama", alergias: "px-in-alergias", dx: "px-in-dx" } },
    urg: { modal: "modal-ficha", abre: "btn-open-ficha", nuevo: "btn-ficha-add", form: ".modal-intro", despues: true, foco: "ficha-initials", sel: "ficha-select", fila: ".btn-px-activate[data-px], .btn-px-edit[data-px]", dato: "data-px", llave: "ra_v1_urg_active_patient", lista: "ra_v1_urg_patients", niega: "Negadas", tabs: "motor choque guardia", fijo: "#crit-acls",
      c: { ini: "ficha-initials", edad: "ficha-age", sexo: "ficha-sex", peso: "ficha-weight", tfg: "ficha-egfr", cama: "ficha-bed", alergias: "ficha-allergies", dx: "ficha-dx" } },
    anest: { modal: "modal-ficha", abre: "btn-open-ficha", nuevo: "btn-ficha-new", form: ".grid-2", antes: true, foco: "f-ini", fila: "[data-sel-px]", llave: "anest_ficha_active_id", lista: "anest_fichas_v1", niega: "Negadas", ej: "Rosa Pérez 61 F 58 kg 155 cm ASA III alergia penicilina reducción de cadera",
      c: { ini: "f-ini", edad: "f-edad", sexo: "f-sexo", peso: "f-peso", talla: "f-talla", cr: "f-cr", asa: "f-asa", cama: "f-sala", alergias: "f-alergias", dx: "f-cx" } },
    tyo: { modal: "modal-ingreso", form: ".modal-section", antes: true, foco: "ni-nombre", niega: "", ej: "Rosa Pérez 61 F 58 kg cama 4 alergia penicilina fractura de cadera derecha",
      c: { nombre: "ni-nombre", edad: "ni-edad", euni: "ni-edad-unidad", sexo: "ni-sexo", peso: "ni-peso", talla: "ni-talla", cama: "ni-folio", estadoAlergia: "ni-alergia-estado", alergias: "ni-alergias", bl: "ni-alergia-betalact", dx: "ni-dx" } }
  };

  function $(id) { return doc.getElementById(id); }
  function avisa(el, tipos) { tipos.forEach(function (x) { var e; try { e = new Event(x, { bubbles: true }); } catch (_) { e = doc.createEvent("Event"); e.initEvent(x, true, false); } el.dispatchEvent(e); }); }
  function fijo(n, d) { var x = Math.pow(10, d); return String(Math.round(n * x) / x); }

  /* Del texto leido a los campos de esa app: {id: valor}. Lo que la app no tiene donde poner se dice en r.resto */
  function aCampos(cfg, r, hay) {
    var c = cfg.c, v = {}, niega = r.alergias === "Negadas", alg = plano(r.alergias);
    if (c.nombre) v[c.nombre] = r.nombre;
    if (c.ini) v[c.ini] = r.nombre ? iniciales(r.nombre) : "";
    if (c.fnac && r.fnac) v[c.fnac] = r.fnac;
    if (r.edad !== null) {
      if (c.euni && hay(c.euni)) {
        var u = r.unidad, n = r.edad, sel = $(c.euni);
        if (u === "d" && ![].some.call(sel.options, function (o) { return o.value === "d"; })) { u = "m"; n = Math.floor(n / 30.4375); }
        v[c.edad] = String(n); v[c.euni] = u;
      } else if (r.unidad === "a") v[c.edad] = String(r.edad);
      else if (r.unidad === "m" && r.edad >= 1) v[c.edad] = fijo(r.edad / 12, 1);
      else r.resto.push(r.edad + " " + UNI[r.unidad][r.edad === 1 ? 0 : 1]);
    }
    if (c.sexo) v[c.sexo] = r.sexo;
    [["peso", "peso"], ["talla", "talla"], ["cr", "cr"], ["tfg", "tfg"], ["g", "g"], ["p", "p"], ["ces", "c"], ["ab", "a"]].forEach(function (x) { if (r[x[1]] === null) return; if (c[x[0]] && hay(c[x[0]])) v[c[x[0]]] = String(r[x[1]]); else r.resto.push({ peso: "peso " + r.peso + " kg", talla: "talla " + r.talla + " cm", cr: "Cr " + r.cr, tfg: "TFG " + r.tfg }[x[0]] || ""); });
    if (r.sdg) { if (c.sdg && hay(c.sdg)) v[c.sdg] = r.sdg; else r.resto.push(r.sdg + " SDG"); }
    if (r.asa) { if (c.asa) v[c.asa] = r.asa; else r.resto.push("ASA " + r.asa); }
    if (c.cama) v[c.cama] = [r.cama, r.expediente ? "Exp. " + r.expediente : ""].filter(Boolean).join(" / ");
    if (c.estadoAlergia) { v[c.estadoAlergia] = niega ? "niega" : r.alergias ? "si" : ""; v[c.alergias] = niega ? "" : r.alergias; }
    else if (c.alergias) v[c.alergias] = niega ? cfg.niega : r.alergias;
    if (c.bl) v[c.bl] = !!r.betalactamico;
    if (c.sulfa) v[c.sulfa] = /sulf|trimetoprim|tmp/.test(alg);
    if (c.contraste) v[c.contraste] = /contraste/.test(alg);
    if (c.dx) v[c.dx] = r.dx;
    r.resto = r.resto.filter(Boolean);
    return v;
  }

  /* ---- Campos de numeros: teclado numerico y, al tocarlos, lo que hay queda seleccionado para escribir encima */
  function negativo(e) { var m = e.getAttribute("min"); return (m !== null && m !== "" && Number(m) < 0) || /^-/.test(e.getAttribute("value") || "") || /(^|[^\d])-\s?\d/.test(e.placeholder || "") || /(^|-)(be|bd|eb|rass|bal|esf|cil|eje|diff?|delta|tscore|zscore|z)(-|$)/i.test(e.id); }
  function teclado(e) { if (e && e.tagName === "INPUT" && e.type === "number" && !e.getAttribute("inputmode") && !negativo(e)) e.setAttribute("inputmode", "decimal"); }
  function numeros() {
    [].forEach.call(doc.querySelectorAll('input[type="number"]:not([inputmode])'), teclado);
    doc.addEventListener("pointerdown", function (ev) { teclado(ev.target); }, true); /* los que se dibujan despues */
    doc.addEventListener("focusin", function (ev) {
      var e = ev.target;
      if (!e || e.tagName !== "INPUT" || e.type !== "number" || e.readOnly || !e.value) return;
      setTimeout(function () { if (doc.activeElement === e) try { e.select(); } catch (_) {} }, 0);
    });
  }

  function montar(app) {
    var cfg = APPS[app];
    if (!cfg || !doc || !doc.body) return false;
    var modal = $(cfg.modal);
    if (!modal) return false;
    var hay = function (id) { return !!$(id); };
    var llave = cfg.llave ? cfg.llave.replace("APP", app) : "", dato = cfg.dato || (cfg.fila || "").slice(1, -1);
    function lee(k) { try { return root.localStorage.getItem(k) || ""; } catch (_) { return ""; } }
    function activo() { return lee(llave).replace(/^"|"$/g, ""); }
    /* ¿El paciente activo viene del Expediente? */
    function deExpediente() { var id = activo(), L; try { L = JSON.parse(lee((cfg.lista || "").replace("APP", app)) || "[]"); } catch (_) { L = []; } return !!id && Array.isArray(L) && L.some(function (f) { return f && f.id === id && f.rxPacienteId; }); }
    /* Vuelve a poner a un paciente con los controles de la propia app, para que ella sincronice sus datos */
    function reelige(id) {
      if (cfg.sel) { var s = $(cfg.sel); if (s) { s.value = id; if (s.value === id) avisa(s, ["change"]); } return; }
      [].some.call(cfg.fila ? modal.querySelectorAll(cfg.fila) : [], function (f) { if (f.getAttribute(dato) !== id) return false; f.click(); return true; });
    }
    function abierta() { return modal.classList.contains("open"); }

    /* ---- El renglon */
    var caja = doc.createElement("div");
    caja.className = "ra-cap"; caja.id = "ra-cap";
    caja.innerHTML = '<label class="ra-cap-l" for="ra-cap-t">Escríbelo todo junto</label><textarea id="ra-cap-t" rows="2" autocomplete="off" autocapitalize="sentences" spellcheck="false" enterkeyhint="done"></textarea><p class="ra-cap-r" id="ra-cap-r" role="status" aria-live="polite"></p>';
    var ancla = cfg.form.charAt(0) === "." ? modal.querySelector(cfg.form) : $(cfg.form);
    if (!ancla) return false;
    if (cfg.despues) ancla.parentNode.insertBefore(caja, ancla.nextSibling);
    else if (cfg.antes) ancla.parentNode.insertBefore(caja, ancla);
    else { var h = ancla.querySelector("h4"); ancla.insertBefore(caja, h ? h.nextSibling : ancla.firstChild); }
    var t = $("ra-cap-t"), res = $("ra-cap-r"), AYUDA = "Escribe o dicta con el micrófono de tu teclado: abajo se llena solo. Revísalo y guarda.";
    t.placeholder = cfg.ej || "Rosa Pérez 61 F 58 kg cama 4 alergia penicilina neumonía";
    res.textContent = AYUDA;
    function vacia() { t.value = ""; res.textContent = AYUDA; res.className = "ra-cap-r"; [].forEach.call(modal.querySelectorAll("[data-ra-auto], [data-ra-mano]"), function (e) { e.removeAttribute("data-ra-auto"); e.removeAttribute("data-ra-mano"); }); }
    var poniendo = false, reloj = 0;
    function pon(id, v) {
      var e = $(id);
      if (!e || e.getAttribute("data-ra-mano")) return; /* lo que el medico ya corrigio a mano no se toca */
      var casilla = e.type === "checkbox", tiene = casilla ? e.checked : e.value, vacio = casilla ? !v : v === "";
      if (vacio && !e.getAttribute("data-ra-auto")) return;
      if (tiene !== v) { poniendo = true; try { if (casilla) e.checked = v; else e.value = v; avisa(e, ["input", "change"]); } finally { poniendo = false; } }
      if (vacio) e.removeAttribute("data-ra-auto"); else e.setAttribute("data-ra-auto", "1");
    }
    function aplica() {
      var r = leer(t.value, cfg.lee), v = aCampos(cfg, r, hay), L = resumen(r), id;
      if (cfg.c.fnac && v[cfg.c.fnac]) pon(cfg.c.fnac, v[cfg.c.fnac]);
      if (cfg.c.estadoAlergia) pon(cfg.c.estadoAlergia, v[cfg.c.estadoAlergia]);
      for (id in v) if (id !== cfg.c.fnac && id !== cfg.c.estadoAlergia) pon(id, v[id]);
      res.textContent = L.length ? L.join(" · ") : AYUDA;
      res.className = "ra-cap-r" + (L.length ? " ya" : "");
      if (r.resto.length) { var s = doc.createElement("span"); s.className = "ra-cap-no"; s.textContent = "Esto no va en la ficha o no lo reconocí: " + r.resto.join(" · "); res.appendChild(s); }
    }
    t.addEventListener("input", function () { clearTimeout(reloj); reloj = setTimeout(aplica, 180); });
    t.addEventListener("keydown", function (ev) { if (ev.key === "Enter" && !ev.shiftKey && !ev.isComposing) { ev.preventDefault(); clearTimeout(reloj); aplica(); t.blur(); } });
    modal.addEventListener("input", function (ev) { var e = ev.target; if (poniendo || !e || e === t || !e.id) return; e.removeAttribute("data-ra-auto"); if (e.value || e.type === "checkbox") e.setAttribute("data-ra-mano", "1"); else e.removeAttribute("data-ra-mano"); });

    /* ---- Las escalas son de un paciente: al cambiar quedan como al abrir la app, y al volver recupera las suyas (solo en la memoria de esta pagina) */
    var tabs = (cfg.tabs || "").split(" ").filter(Boolean).map(function (x) { return "tab-" + x; }), memoria = {}, actual = activo(), pendiente = null;
    function enTabs(q, sirve) {
      var L = [];
      tabs.forEach(function (id) { var z = $(id); if (z) [].forEach.call(z.querySelectorAll(q), function (e) { if (!(cfg.fijo && e.closest(cfg.fijo)) && !e.closest(".modal-backdrop, .modal-bg") && sirve(e)) L.push(e); }); });
      return L;
    }
    function escalas() { return enTabs("input, select, textarea", function (e) { return !/^(quick|vision|vis-|hist|rol|sbar|cfg|inf-amt|inf-vol|inf-drug)/.test(e.id) && !/^(file|button|submit|hidden|search)$/.test(e.type); }); }
    function modos() { return enTabs(".seg", function (e) { return !/subnav|^mas-seg$/.test(e.id); }); } /* «Dosis → mL/h», «Por FUM»… */
    function cual(s) { return [].findIndex.call(s.querySelectorAll("button"), function (b) { return b.classList.contains("active"); }); }
    var deInicio = modos().map(function (s) { return [s, cual(s)]; });
    function ponModo(x) { if (x[1] >= 0 && doc.contains(x[0]) && cual(x[0]) !== x[1]) x[0].querySelectorAll("button")[x[1]].click(); }
    function deFabrica(e) {
      if (e.type === "checkbox" || e.type === "radio") return e.defaultChecked;
      if (e.tagName === "SELECT") { for (var i = 0; i < e.options.length; i++) if (e.options[i].defaultSelected) return e.options[i].value; return e.options.length ? e.options[0].value : ""; }
      return e.defaultValue;
    }
    function valor(e) { return e.type === "checkbox" || e.type === "radio" ? e.checked : e.value; }
    function escribe(e, v) { if (valor(e) === v) return; if (e.type === "checkbox" || e.type === "radio") e.checked = v; else e.value = v; avisa(e, ["input", "change"]); }
    function guardaEscalas(id) { if (id) memoria[id] = { m: modos().map(function (s) { return [s, cual(s)]; }), c: escalas().filter(function (e) { return valor(e) !== deFabrica(e); }).map(function (e) { return [e, valor(e)]; }) }; }
    function limpiaEscalas() { deInicio.forEach(ponModo); escalas().forEach(function (e) { escribe(e, deFabrica(e)); }); }
    function devuelveEscalas(id) {
      var x = memoria[id]; if (!x) return;
      delete memoria[id]; x.m.forEach(ponModo);
      x.c.forEach(function (y) { if (doc.contains(y[0]) && valor(y[0]) === deFabrica(y[0])) escribe(y[0], y[1]); });
    }
    function sale() { if (tabs.length && actual) { guardaEscalas(actual); limpiaEscalas(); } }
    function llega() { var id = activo(); if (id === actual) return; actual = id; if (id) devuelveEscalas(id); }

    /* Antes que la app: al tocar «Nuevo» o a otro paciente */
    function cambiaA(id) { if (id !== actual) sale(); setTimeout(function () { pendiente = null; llega(); ajusta(); }, 0); }
    if (llave) {
      doc.addEventListener("click", function (ev) {
        var n = ev.target.closest && ev.target.closest("#" + cfg.nuevo), f = !n && cfg.fila && ev.target.closest && ev.target.closest(cfg.fila);
        if (n) { if (!pendiente) pendiente = { antes: activo() }; sale(); actual = ""; vacia(); caja.classList.remove("hidden"); }
        else if (f) cambiaA(f.getAttribute(dato));
      }, true);
      if (cfg.sel) doc.addEventListener("change", function (ev) { if (ev.target && ev.target.id === cfg.sel) cambiaA(ev.target.value); }, true);
    }

    function ajusta() { caja.classList.toggle("hidden", !!(llave && activo() && !pendiente)); } /* al editar a alguien que ya existe, el renglon no sale */
    var estaba = abierta();
    new MutationObserver(function () {
      var ya = abierta();
      if (ya === estaba) return;
      estaba = ya;
      if (ya) { if (!pendiente) vacia(); ajusta(); return; }
      vacia();
      if (!pendiente) { if (llave) setTimeout(llega, 0); return; }
      var antes = pendiente.antes; pendiente = null;
      setTimeout(function () {
        var id = activo();
        if (!antes || (id && id !== antes)) { llega(); return; } /* se guardo al nuevo */
        reelige(antes); /* se arrepintio: regresa el que estaba, con su nota y sus escalas */
        setTimeout(function () { var n = $("btn-nota-recuperar") || $("btn-informe-recuperar"); if (n) n.click(); }, 30);
      }, 0);
    }).observe(modal, { attributes: true, attributeFilter: ["class"] });
    /* Si la app cambio de paciente por otro camino (borrarlo, fin de guardia, llego del Expediente), lo del que se fue tampoco se queda */
    function revisa() {
      var id = activo();
      if (pendiente || id === actual) return;
      if (actual) { limpiaEscalas(); actual = id; if (id) reelige(id); else memoria = {}; } else actual = id;
      ajusta();
    }
    if (llave && tabs.length) {
      ["pointerdown", "focusin"].forEach(function (x) { doc.addEventListener(x, revisa, true); }); /* antes de escribir: asi nunca borra lo recien escrito */
      doc.addEventListener("click", function () { setTimeout(revisa, 350); });
    }

    /* ---- El boton (+). TyO ya tiene el suyo */
    if (cfg.abre && !$("btn-fab-ingreso")) {
      var b = doc.createElement("button");
      b.type = "button"; b.id = "ra-mas"; b.className = "ra-mas no-print"; b.setAttribute("aria-label", "Nuevo paciente"); b.title = "Nuevo paciente"; b.setAttribute("aria-haspopup", "dialog");
      b.innerHTML = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 5v14M5 12h14"/></svg>';
      doc.body.appendChild(b);
      b.addEventListener("click", function () {
        $(cfg.abre).click();
        if (activo() || (($(cfg.foco) || {}).value || "")) $(cfg.nuevo).click();
        var va = function () { var m = modal.querySelector(".modal"); t.focus({ preventScroll: true }); if (m) m.scrollTop = 0; };
        va(); setTimeout(function () { if (abierta() && doc.activeElement !== t && !t.value) va(); }, 40); /* en el mismo toque: si no, el iPhone no abre el teclado */
      });
    }
    /* Dentro de la pagina principal con un paciente del Expediente, el (+) sobra: ya esta registrado alla */
    function mas() { var b = $("ra-mas"); if (!b) return; b.classList.toggle("hidden", root.parent !== root && deExpediente()); doc.documentElement.classList.toggle("ra-con-mas", !b.classList.contains("hidden")); }
    mas(); root.addEventListener("focus", mas); doc.addEventListener("click", function () { setTimeout(mas, 60); });
    root.addEventListener("hashchange", function () { setTimeout(function () { revisa(); mas(); }, 0); });
    ajusta();
    api.cambiaPaciente = function () { sale(); actual = ""; setTimeout(function () { llega(); mas(); }, 400); }; /* lo llama la pagina principal justo antes de mandar a otro paciente */
    api.limpiaEscalas = limpiaEscalas;
    return true;
  }

  var api = { version: VERSION, leer: leer, resumen: resumen, iniciales: iniciales, separaNombre: separaNombre, aCampos: aCampos, montar: montar, APPS: APPS };
  root.RACaptura = api;
  if (doc && doc.currentScript) {
    var app = doc.currentScript.getAttribute("data-ra-app") || "";
    var arranca = function () { try { numeros(); } catch (_) {} try { if (APPS[app]) montar(app); } catch (e) { if (root.console) root.console.warn("RACaptura: " + e.message); } };
    if (doc.readyState === "loading") doc.addEventListener("DOMContentLoaded", arranca); else arranca();
  }
})(typeof window !== "undefined" ? window : typeof globalThis !== "undefined" ? globalThis : this);
