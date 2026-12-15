/* Resident Study · modelos físicos para el lector.
   Las magnitudes del ejemplo son de laboratorio. No se almacenan datos del usuario. */
(() => {
  "use strict";

  const format = new Intl.NumberFormat("es-MX", { maximumFractionDigits: 4 });
  const n = valor => format.format(valor);
  const simuladores = {
    "bases-bio-barras": {
      titulo: "Ensaya una barra a tracción",
      instruccion: "Duplica el área. Después duplica también la longitud. ¿En qué momento vuelves a la rigidez inicial?",
      variables: [
        ["Fuerza", "N", 50, 500, 50, 200],
        ["Área", "mm²", 10, 60, 5, 20],
        ["Longitud", "mm", 50, 300, 25, 100]
      ],
      modelo: "Barra uniforme y elástica con módulo de 10 GPa. Acercamiento esquemático. No representa un implante.",
      evaluar([f, a, l]) {
        const k = 10000 * a / l;
        const d = f / k;
        const esfuerzo = f / a;
        const ancho = 105 + (l - 50) * .8;
        const espesor = Math.sqrt(a) * 9;
        const inicio = 240 - ancho / 2;
        const y = 68 - espesor / 2;
        const flecha = 18 + f / 10;
        return {
          grafica: `<rect x="${inicio}" y="${y}" width="${ancho}" height="${espesor}" rx="5" fill="#88c6ff"/>
            <path d="M${inicio-5} 68h-${flecha}m13 -10l-13 10 13 10M${485-inicio} 68h${flecha}m-13 -10l13 10 -13 10" stroke="#73e1c5" fill="none" stroke-width="4" />
            <text x="240" y="21">${n(f)} N</text>
            <text x="240" y="143">${n(l)} mm de longitud</text>`,
          resultados: [["Esfuerzo", n(esfuerzo) + " MPa"], ["Rigidez", n(k) + " N/mm"], ["Alargamiento", n(d) + " mm"], ["Deformación", n(d / l * 100) + " %"]],
          razon: "Dividir " + n(f) + " N entre " + n(a) + " mm² da " + n(esfuerzo) + " MPa. " +
            (k === 2000 ? "La barra tiene la rigidez de referencia." :
              "La rigidez es " + n(k / 2000) + " veces la inicial. Depende del área, de la longitud y del módulo.")
        };
      }
    },
    "bases-union-brecha": {
      titulo: "Acerca los fragmentos",
      instruccion: "Mantén el cierre en 0.2 mm y cambia la brecha de 2 a 4 mm. Anticipa qué pasará con el porcentaje.",
      variables: [["Brecha inicial", "mm", 1, 5, .5, 2], ["Cierre", "mm", .1, .8, .1, .2]],
      modelo: "Modelo geométrico unidimensional. Los resultados no establecen objetivos de reducción ni umbrales de consolidación.",
      evaluar([brecha, cierre]) {
        const porcent = 100 * cierre / brecha;
        const eje = 240 - 18 * brecha;
        const borde = 240 + 18 * brecha;
        const nuevo = borde - 36 * cierre;
        return {
          grafica: `<path d="M30 39H${eje}V102H30M${nuevo} 39H450V102H${nuevo}Z" fill="#f7e3be"/>
            <path d="M30 69H${eje}M${nuevo} 69H450" stroke="#ac774b" stroke-width="22"/>
            <path d="M${borde} 14V120" stroke="#ff9e89" stroke-dasharray="6 4" stroke-width="4"/>
            <path d="M${borde+39} 22H${nuevo}m11 -9l-11 9 11 9" stroke="#73e1c5" fill="none" stroke-width="4"/>
            <text x="240" y="144">Brecha actual de ${n(brecha - cierre)} mm</text>`,
          resultados: [["Cierre relativo", n(porcent) + " %"], ["Distancia restante", n(brecha-cierre) + " mm"]],
          razon: n(cierre) + " ÷ " + n(brecha) + " × 100 = " + n(porcent) + " %. La línea punteada indica dónde estaba el borde antes de aplicar la carga."
        };
      }
    },
    "bases-tejido-tiempo": {
      titulo: "Fluencia o relajación",
      instruccion: "Mueve el tiempo y cambia la variable que se mantiene fija. Observa la dirección de la curva.",
      variables: [["Tiempo", "s", 0, 60, 1, 15]],
      modos: ["Esfuerzo fijo", "Deformación fija"],
      modelo: "Valores relativos al inicio en dos modelos ilustrativos. La curva no describe un tejido concreto.",
      evaluar([t], modo) {
        const nivel = s => 100 + (modo ? -1 : 1) * 44 * (1 - Math.exp(-s / 16));
        const punto = s => (52 + 6 * s) + "," + (79 - 1.15 * (nivel(s) - 100));
        const linea = Array.from({length: 61}, (_, i) => punto(i)).join(" ");
        const [x, y] = punto(t).split(",");
        const variable = modo ? "Esfuerzo" : "Deformación";
        return {
          grafica: `<path d="M42 18V136H437M43 79H436" stroke="#698a97" fill="none" stroke-width="2"/>
            <polyline points="${linea}" stroke="#73e1c5" stroke-width="5" fill="none"/>
            <path d="M${x} ${y}V135" stroke="#ffcd79" stroke-width="3" stroke-dasharray="5 5"/>
            <circle cx="${x}" cy="${y}" r="8" fill="#ffcd79" stroke="#102630" stroke-width="2"/>
            <text x="${modo ? 304 : 181}" y="${modo ? 53 : 118}">${variable}</text>`,
          resultados: [[variable, n(Math.round(nivel(t))) + " % del inicio"], ["Fenómeno", modo ? "Relajación" : "Fluencia"]],
          razon: modo ? "La muestra permanece estirada a la misma longitud. Con el tiempo se necesita menos esfuerzo para mantenerla." :
            "Aunque el esfuerzo se mantiene, la deformación de la muestra aumenta con el tiempo."
        };
      }
    }
  };

  function montarModelo(lugar, modelo) {
    let modo = 0;
    const campos = modelo.variables.map(([nombre, unidad, min, max, paso, base], i) =>
      `<label class="lab-control"><span>${nombre}</span><b id="lab-v-${i}" aria-hidden="true"></b>
        <input type="range" min="${min}" max="${max}" step="${paso}" value="${base}" aria-label="${nombre}"></label>`).join("");
    const modos = (modelo.modos || []).map((etiqueta, i) => `<button type="button" data-modo="${i}">${etiqueta}</button>`).join("");
    lugar.innerHTML = `<p>${modelo.instruccion}</p>
      ${modos ? '<div class="lab-choice">' + modos + '</div>' : ""}
      <div class="lab-display">
        <svg viewBox="0 0 480 160" aria-hidden="true" focusable="false"></svg>
        <dl aria-live="polite" aria-atomic="true"></dl>
      </div><div class="lab-campos">${campos}</div>
      <p class="lab-razon"></p><button type="button" class="lab-reset">Volver al ejemplo</button>
      <p class="cfg-help">${modelo.modelo}</p>`;
    const entradas = Array.from(lugar.querySelectorAll("input"));
    const opciones = Array.from(lugar.querySelectorAll("[data-modo]"));
    function calcular() {
      const datos = entradas.map((input, i) => {
        const valor = input.valueAsNumber;
        const conUnidad = n(valor) + " " + modelo.variables[i][1];
        input.setAttribute("aria-valuetext", conUnidad);
        lugar.querySelector("#lab-v-" + i).textContent = conUnidad;
        return valor;
      });
      opciones.forEach((btn, i) => btn.setAttribute("aria-pressed", String(i === modo)));
      const { grafica, resultados, razon } = modelo.evaluar(datos, modo);
      lugar.querySelector("svg").innerHTML = grafica;
      lugar.querySelector("dl").innerHTML = resultados.map(([nombre, valor]) =>
        `<div><dt>${nombre}</dt><dd>${valor}</dd></div>`).join("");
      lugar.querySelector(".lab-razon").textContent = razon;
    }
    lugar.addEventListener("input", calcular);
    opciones.forEach((btn, i) => btn.addEventListener("click", () => { modo = i; calcular(); }));
    lugar.querySelector(".lab-reset").addEventListener("click", () => {
      entradas.forEach(input => { input.value = input.defaultValue; });
      modo = 0;
      calcular();
    });
    calcular();
  }

  // Casos cerrados para razonar con los ejemplos de las láminas. Sin captura de datos clínicos.
  const retos = {
    "bases-superior-mano": {
      titulo: "¿Qué nervio explorarías?",
      opciones: ["Mediano", "Cubital", "Radial"],
      ejemplos: [
        ["Al tocar el primer espacio dorsal hay menos sensibilidad. También cuesta extender los nudillos.", 2, "Compara la extensión de muñeca y pulgar. La zona dorsal y los extensores orientan al radial."],
        ["La persona no logra enfrentar las yemas del pulgar y el meñique. El tacto en el índice está disminuido.", 0, "La oposición verdadera y la sensibilidad del pulpejo del índice orientan al mediano."],
        ["El índice no se separa del dedo medio contra una resistencia ligera. También cambia el tacto del meñique.", 1, "Los interóseos dorsales y la sensibilidad cubital del meñique ayudan a comprobar ambas funciones."]
      ]
    },
    "bases-inferior-piecaido": {
      titulo: "Sigue la vía motora del pie",
      opciones: ["Fibular profundo", "Fibular común", "Fibular superficial"],
      ejemplos: [
        ["Tras compresión en el cuello del peroné se debilitan la eversión y la dorsiflexión. Se conserva la inversión. ¿Qué vía comparten?", 1, "La eversión y la dorsiflexión dependen de ramas que nacen del fibular común."],
        ["Cuesta elevar el dedo gordo y cambia la sensibilidad del primer espacio dorsal. La eversión se conserva.", 0, "La extensión del dedo gordo y el primer espacio dorsal orientan a la rama profunda."],
        ["Hay dificultad para la eversión y cambia el tacto en gran parte del dorso del pie, respetando el primer espacio. La dorsiflexión se conserva.", 2, "La rama superficial se relaciona con los eversores y gran parte del dorso del pie."]
      ]
    },
    "trauma-comp-presion": {
      titulo: "Calcula la diferencia de presiones",
      opciones: ["24 mmHg", "46 mmHg", "32 mmHg"],
      ejemplos: [
        ["La diastólica es de 78 mmHg y la presión del compartimento es de 32 mmHg. ¿Qué margen obtienes?", 1, "78 − 32 = 46 mmHg. En el siguiente ejemplo cambia únicamente la diastólica."],
        ["La diastólica desciende a 56 mmHg. La presión del compartimento sigue en 32 mmHg. ¿Qué margen queda?", 0, "56 − 32 = 24 mmHg. El margen cae al bajar la diastólica. La valoración quirúrgica urgente integra los hallazgos y la evolución."]
      ]
    },
    "trauma-ev-indice": {
      titulo: "Construye el índice paso a paso",
      opciones: ["90", "96", "120"],
      ejemplos: [
        ["La presión sistólica pedia es de 90 mmHg y la tibial posterior es de 96 mmHg. ¿Qué número va en el numerador?", 1, "Selecciona la sistólica más alta de ese tobillo. En este ejemplo es 96 mmHg."],
        ["Las presiones sistólicas de los brazos son de 116 y 120 mmHg. ¿Cuál es el denominador?", 2, "Usa la mayor sistólica braquial. El índice resulta de dividir 96 entre 120. El valor de 0.80 requiere estudio vascular urgente en este caso simulado."]
      ]
    }
  };

  function montarReto(lugar, reto) {
    let paso = 0;
    lugar.innerHTML = `<p class="lab-num"></p><p class="lab-caso" tabindex="-1"></p>
      <div class="lab-choice"></div><p class="lab-fb" role="status"></p>
      <button type="button" class="lab-next" hidden></button>`;
    const caso = lugar.querySelector(".lab-caso");
    const opciones = lugar.querySelector(".lab-choice");
    const respuesta = lugar.querySelector(".lab-fb");
    const siguiente = lugar.querySelector(".lab-next");
    function mostrar() {
      const [pregunta, valida, motivo] = reto.ejemplos[paso];
      lugar.querySelector(".lab-num").textContent = "Ejemplo " + (paso + 1) + " de " + reto.ejemplos.length;
      caso.textContent = pregunta;
      respuesta.textContent = "";
      opciones.replaceChildren();
      siguiente.hidden = true;
      reto.opciones.forEach((etiqueta, i) => {
        const boton = document.createElement("button");
        boton.type = "button";
        boton.textContent = etiqueta;
        boton.addEventListener("click", () => {
          for (const b of opciones.children) b.setAttribute("aria-pressed", String(b === boton));
          respuesta.textContent = (i === valida ? "Correcto. " : "La respuesta es " + reto.opciones[valida] + ". ") + motivo;
          siguiente.hidden = false;
          siguiente.textContent = paso + 1 === reto.ejemplos.length ? "Repetir práctica" : "Siguiente ejemplo";
        });
        opciones.append(boton);
      });
    }
    siguiente.addEventListener("click", () => {
      paso = (paso + 1) % reto.ejemplos.length;
      mostrar();
      caso.focus();
    });
    mostrar();
  }

  function activar(contenedor, secciones) {
    const indice = contenedor.querySelector("#lector-indice");
    secciones.forEach((s, i) => {
      const clave = s.figura?.archivo;
      const modelo = Object.hasOwn(simuladores, clave) && simuladores[clave];
      const reto = Object.hasOwn(retos, clave) && retos[clave];
      if (!modelo && !reto) return;
      const cont = contenedor.querySelector("#lectura-" + i);
      const nodo = document.createElement("aside");
      nodo.className = "study-lab no-print";
      nodo.id = "lab-" + i;
      nodo.tabIndex = -1;
      nodo.setAttribute("aria-labelledby", nodo.id + "-titulo");
      const nombre = (modelo || reto).titulo;
      nodo.innerHTML = '<h5 id="' + nodo.id + '-titulo"></h5><div></div>';
      nodo.querySelector("h5").textContent = nombre;
      const cuerpo = nodo.querySelector("div");
      if (modelo) montarModelo(cuerpo, modelo);
      else montarReto(cuerpo, reto);
      cont.append(nodo);
      if (indice) indice.add(new Option("Practicar · " + nombre, nodo.id), 1);
    });
  }
  window.RAStudyLabs = Object.freeze({ activar });
})();
