# -*- coding: utf-8 -*-
"""/citas/ (Consultorio Lite, página pública) · abre en el primer día con horario libre.

Un solo cambio, complemento del Recetario v1.44 (el médico ya elige sus días y horario): la página abría siempre en el
siguiente día entre semana; si el médico solo consulta sábados, el paciente veía «sin horarios» y tenía que adivinar.
Ahora:
  - Al abrir, busca día por día (hasta 3 semanas, desde hoy) el primero con un horario libre y lo muestra.
  - Si el día elegido no tiene horarios libres, lo dice claro («Tu médico no da consulta este día» / «Ya no quedan
    horarios libres este día») y ofrece «Buscar el siguiente día con horario».
  - Hoy no ofrece horas que ya pasaron, y el calendario no deja elegir días pasados.
Si el paciente cambia la fecha mientras se busca, gana su elección. La nube no cambia (no expone los días del médico;
se consulta la misma ruta pública de horarios). Sin datos clínicos; sin claves nuevas.

Uso:  python herramientas/parches/patch_citas_dia_libre.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _inicio_minimal import Doc

d = Doc("citas/index.html")

d.rep('''      function nextWeekdayYmd() {
        var d = new Date();
        while (d.getDay() === 0 || d.getDay() === 6) d.setDate(d.getDate() + 1);
        return d.getFullYear() + "-" + String(d.getMonth() + 1).padStart(2, "0") + "-" + String(d.getDate()).padStart(2, "0");
      }
      $("citas-date").value = nextWeekdayYmd();
''', '''      /* 15 dic 2026 · El médico elige sus días y horario (Recetario v1.44): la página abre en el primer día con un horario
         libre (busca hasta 3 semanas desde hoy) en vez del siguiente día entre semana; hoy no ofrece horas que ya pasaron. */
      var DIAS_BUSQUEDA = 21;
      var busqueda = 0;
      function ymdLocal(d) {
        return d.getFullYear() + "-" + String(d.getMonth() + 1).padStart(2, "0") + "-" + String(d.getDate()).padStart(2, "0");
      }
      function sumarDias(ymd, n) {
        var p = String(ymd).split("-").map(Number);
        return ymdLocal(new Date(p[0], p[1] - 1, p[2] + n));
      }
      function horaPasada(ymd, hora) {
        var ahora = new Date(), hoy = ymdLocal(ahora);
        if (ymd !== hoy) return ymd < hoy;
        var hm = String(hora || "").split(":").map(Number);
        return hm[0] * 60 + (hm[1] || 0) <= ahora.getHours() * 60 + ahora.getMinutes();
      }
      function horariosLibres(res, ymd) {
        return ((res && res.slots) || []).filter(function (s) { return s.available && !horaPasada(ymd, s.hora); });
      }
      $("citas-date").value = ymdLocal(new Date());
      $("citas-date").min = ymdLocal(new Date());
''', 1)

ini = "      function loadSlots() {\n"
fin = '      $("citas-date").addEventListener("change", loadSlots);\n'
assert d.txt.count(ini) == 1 and d.txt.count(fin) == 1, "marcadores de loadSlots"
i = d.txt.index(ini)
j = d.txt.index(fin)
viejo = d.txt[i:j]
for marca in ("Sin horarios de atención para esta fecha. Prueba otro día hábil.", "b.disabled = !s.available;", 'showAlert(err.message || "No se pudo cargar la agenda.", "danger");'):
    assert marca in viejo, "no se encontró en loadSlots: " + marca
d.txt = d.txt[:i] + '''      function sinCliente() {
        if (!slug || !client) {
          $("doc-meta").textContent = slug
            ? "Usa el enlace público oficial compartido por tu médico (?doc=...)."
            : "Abre esta página desde el enlace público compartido por tu médico (?doc=...).";
          $("sec-booking-form").classList.add("hidden");
          return true;
        }
        $("sec-booking-form").classList.remove("hidden");
        showAlert("", "");
        return false;
      }
      function pintarPerfil(res) {
        var p = (res && res.profile) || {};
        $("doc-name").textContent = p.displayName || "Consultorio médico";
        $("doc-meta").textContent = (p.specialty || "") + (p.locationText ? " · " + p.locationText : "") + " · Consulta de " + (p.slotMinutes || 30) + " min";
      }
      function errorAgenda(err) {
        $("doc-meta").textContent = "Consultorio no disponible.";
        showAlert((err && err.message) || "No se pudo cargar la agenda.", "danger");
      }
      function avisoSinHorario(texto, desdeYmd) {
        var host = $("citas-slots");
        host.textContent = "";
        var emptyP = document.createElement("p");
        emptyP.className = "muted";
        emptyP.style.gridColumn = "1 / -1";
        emptyP.textContent = texto;
        host.appendChild(emptyP);
        if (!desdeYmd) return;
        var sig = document.createElement("button");
        sig.type = "button";
        sig.className = "btn";
        sig.id = "btn-citas-siguiente";
        sig.style.gridColumn = "1 / -1";
        sig.textContent = "Buscar el siguiente día con horario";
        sig.addEventListener("click", function () { buscarDiaConHorario(desdeYmd); });
        host.appendChild(sig);
      }
      function pintarSlots(res, ymd) {
        pintarPerfil(res);
        selectedHora = "";
        var host = $("citas-slots");
        host.textContent = "";
        var list = (res && res.slots) || [];
        if (!horariosLibres(res, ymd).length) {
          avisoSinHorario(list.length ? "Ya no quedan horarios libres este día." : "Tu médico no da consulta este día.", sumarDias(ymd, 1));
          return;
        }
        list.forEach(function (s) {
          var b = document.createElement("button");
          b.type = "button";
          b.className = "slot-btn";
          b.textContent = s.hora;
          b.disabled = !s.available || horaPasada(ymd, s.hora);
          b.addEventListener("click", function () {
            selectedHora = s.hora;
            var all = host.querySelectorAll(".slot-btn");
            for (var i = 0; i < all.length; i++) all[i].classList.remove("active");
            b.classList.add("active");
          });
          host.appendChild(b);
        });
      }

      function loadSlots() {
        var gen = ++busqueda;
        selectedHora = "";
        $("citas-slots").textContent = "";
        if (sinCliente()) return;
        var ymd = $("citas-date").value;
        client.getPublicSlots(slug, ymd).then(function (res) {
          if (gen === busqueda) pintarSlots(res, ymd);
        }, function (err) { if (gen === busqueda) errorAgenda(err); });
      }

      // Recorre día por día desde «desde» (nunca antes de hoy) hasta hallar un horario libre, máximo DIAS_BUSQUEDA días.
      function buscarDiaConHorario(desde) {
        var gen = ++busqueda;
        selectedHora = "";
        $("citas-slots").textContent = "";
        if (sinCliente()) return;
        var hoy = ymdLocal(new Date());
        var inicio = desde && desde > hoy ? desde : hoy;
        var paso = function (k) {
          var ymd = sumarDias(inicio, k);
          client.getPublicSlots(slug, ymd).then(function (res) {
            if (gen !== busqueda) return;
            if (horariosLibres(res, ymd).length) { $("citas-date").value = ymd; pintarSlots(res, ymd); return; }
            if (k + 1 < DIAS_BUSQUEDA) { paso(k + 1); return; }
            pintarPerfil(res);
            $("citas-date").value = inicio;
            avisoSinHorario("No hay horarios libres en las próximas 3 semanas. Elige otra fecha o comunícate con el consultorio.", sumarDias(inicio, DIAS_BUSQUEDA));
          }, function (err) { if (gen === busqueda) errorAgenda(err); });
        };
        paso(0);
      }

''' + d.txt[j:]

d.rep('''      $("btn-citas-nueva").addEventListener("click", function () {
        $("sec-booking-done").classList.add("hidden");
        loadSlots();
      });

      loadSlots();
    })();''', '''      $("btn-citas-nueva").addEventListener("click", function () {
        $("sec-booking-done").classList.add("hidden");
        loadSlots();
      });

      buscarDiaConHorario($("citas-date").value);
    })();''', 1)
d.save()
