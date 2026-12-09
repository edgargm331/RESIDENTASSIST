"""Parche idempotente para actualizar Hub index.html de v0.27 a v0.28:
- Integra core/ra-vault-idb-1.0.js (IndexedDB cifrada granular AES-GCM 256 + WebAuthn PRF) en #cl-panel-vault
- Actualiza tarjeta ENARM Assist a v1.15 (1,708 reactivos aprobados / 547 casos / 0 pendientes)
- Sube version visible de Hub a v0.28 manteniendo 0 red y 0 escrituras de almacenamiento al cargar
Uso: python herramientas/parches/patch_hub_v0.28.py
"""
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
HTML_PATH = ROOT / "index.html"


def rep(src: str, old: str, new: str, count: int = 1) -> str:
    n = src.count(old)
    if n != count:
        raise AssertionError(f"Se esperaba count={count} para fragmento {old[:70]!r}, encontrado={n}")
    return src.replace(old, new, count)


def main() -> int:
    html = HTML_PATH.read_text(encoding="utf-8")

    if "ra-vault-idb-1.0.js" in html and "btn-cl-idb-migrate" in html and "v0.28" in html:
        print("Hub ya esta en v0.28")
        return 0

    # 1. Version v0.27 -> v0.28
    html = rep(
        html,
        '<h1><span class="brand-name">Resident Assist</span> <span class="ver-pill">v0.27</span></h1>',
        '<h1><span class="brand-name">Resident Assist</span> <span class="ver-pill">v0.28</span></h1>',
        1
    )
    html = rep(
        html,
        '<div class="foot-brand">Resident Assist · <span style="font-family:var(--mono);font-size:13px;color:var(--gold-text)">v0.27</span></div>',
        '<div class="foot-brand">Resident Assist · <span style="font-family:var(--mono);font-size:13px;color:var(--gold-text)">v0.28</span></div>',
        1
    )

    # 2. Incluir core/ra-vault-idb-1.0.js junto a ra-e2ee-1.0.js
    html = rep(
        html,
        '  <script src="./core/ra-e2ee-1.0.js"></script>\n',
        '  <script src="./core/ra-e2ee-1.0.js"></script>\n  <script src="./core/ra-vault-idb-1.0.js"></script>\n',
        1
    )

    # 3. Tarjeta ENARM Assist v1.15 (1,708 reactivos aprobados)
    html = rep(
        html,
        """          appName: "ENARM Assist",
          version: "v1.14",""",
        """          appName: "ENARM Assist",
          version: "v1.15",""",
        1
    )
    html = rep(
        html,
        '          tags: ["Base aprobada 280 · Vol. 1–5 Beta", "Plan · Simulacros · SRS", "75 pruebas"],',
        '          tags: ["1,708 reactivos aprobados", "Plan · Simulacros · SRS", "75 pruebas"],',
        1
    )

    # 4. Seccion IndexedDB + WebAuthn PRF en #cl-panel-vault
    old_vault_sync = """        <div class="modal-section">
          <h4>Sincronización cifrada multi-dispositivo</h4>
          <div class="btn-row">
            <button type="button" class="btn btn-primary btn-sm" id="btn-cl-sync-now">Sincronizar todo ahora</button>
          </div>
          <div id="cl-sync-status" class="alert" style="margin-top:10px"></div>
        </div>
      </div>"""
    new_vault_sync = """        <div class="modal-section">
          <h4>Sincronización cifrada multi-dispositivo</h4>
          <div class="btn-row">
            <button type="button" class="btn btn-primary btn-sm" id="btn-cl-sync-now">Sincronizar todo ahora</button>
          </div>
          <div id="cl-sync-status" class="alert" style="margin-top:10px"></div>
        </div>
        <div class="modal-section">
          <h4>Bóveda local granular (IndexedDB AES-GCM + Biométrico PRF)</h4>
          <p class="cfg-help">Resguarda progreso SM-2 y clínica en IndexedDB cifrado por registro (sin tokens) y permite asociar Passkey WebAuthn PRF cuando tu dispositivo lo soporte.</p>
          <div class="btn-row">
            <button type="button" class="btn btn-secondary btn-sm" id="btn-cl-idb-migrate">Migrar progreso a IndexedDB cifrado</button>
            <button type="button" class="btn btn-secondary btn-sm" id="btn-cl-idb-bio-enroll">Activar desbloqueo biométrico PRF</button>
            <button type="button" class="btn btn-danger btn-sm" id="btn-cl-idb-clear">Purgar IndexedDB local</button>
          </div>
          <div id="cl-idb-status" class="alert" style="margin-top:8px"></div>
        </div>
      </div>"""
    html = rep(html, old_vault_sync, new_vault_sync, 1)

    # 5. Handlers RAVaultIDB bajo demanda (sin tocar IndexedDB al arrancar)
    old_sync_end = """            setCloudStatus("cl-sync-status", e.message, "danger");
          }
        });
      }
      if ($("btn-cl-load-plans")) {"""
    new_sync_end = """            setCloudStatus("cl-sync-status", e.message, "danger");
          }
        });
      }
      let localIdbVault = null;
      let localIdbDek = null;
      function getIdbVault() {
        if (!window.RAVaultIDB) throw new Error("Módulo RAVaultIDB no disponible.");
        if (!localIdbVault) localIdbVault = window.RAVaultIDB.createVault();
        return localIdbVault;
      }
      async function ensureIdbDek() {
        if (cloudDek) return cloudDek;
        if (localIdbDek) return localIdbDek;
        const pass = ($("cl-vault-pass") && $("cl-vault-pass").value) || "";
        if (pass.length < 8) {
          throw new Error("Desbloquea tu bóveda E2EE o escribe una frase maestra de al menos 8 caracteres arriba.");
        }
        if (!window.RAE2EE) throw new Error("Módulo RAE2EE no disponible.");
        const created = await window.RAE2EE.createKeyBundle(pass);
        localIdbDek = created && (created.key ? created : (created.dek || created));
        return localIdbDek;
      }
      if ($("btn-cl-idb-migrate")) {
        $("btn-cl-idb-migrate").addEventListener("click", async () => {
          try {
            const dek = await ensureIdbDek();
            const vault = getIdbVault();
            const res = await vault.migrateFromLocalStorage(localStorage, dek, dek.vaultId || "local");
            const st = await vault.getStats();
            setCloudStatus("cl-idb-status", "IndexedDB cifrado actualizado: " + res.migrated + " registro(s) migrados · total en bóveda local: " + st.totalRecords + ".", "ok");
          } catch (e) {
            setCloudStatus("cl-idb-status", (e && e.message) || "No se pudo migrar a IndexedDB.", "danger");
          }
        });
      }
      if ($("btn-cl-idb-bio-enroll")) {
        $("btn-cl-idb-bio-enroll").addEventListener("click", async () => {
          try {
            const vault = getIdbVault();
            if (!window.RAVaultIDB.isBiometricPrfSupported()) {
              throw new Error("Tu navegador actual no expone WebAuthn PRF para desbloqueo biométrico.");
            }
            const rawDek = window.crypto.getRandomValues(new Uint8Array(32));
            await vault.enrollBiometricUnlock(rawDek, {});
            setCloudStatus("cl-idb-status", "Desbloqueo biométrico WebAuthn PRF registrado en IndexedDB.", "ok");
          } catch (e) {
            setCloudStatus("cl-idb-status", (e && e.message) || "No se pudo activar el desbloqueo biométrico PRF.", "danger");
          }
        });
      }
      if ($("btn-cl-idb-clear")) {
        $("btn-cl-idb-clear").addEventListener("click", async () => {
          try {
            const vault = getIdbVault();
            await vault.clearVault();
            const st = await vault.getStats();
            setCloudStatus("cl-idb-status", "Bóveda IndexedDB local purgada (" + st.totalRecords + " registros).", "ok");
          } catch (e) {
            setCloudStatus("cl-idb-status", (e && e.message) || "No se pudo purgar IndexedDB.", "danger");
          }
        });
      }
      if ($("btn-cl-load-plans")) {"""
    html = rep(html, old_sync_end, new_sync_end, 1)

    HTML_PATH.write_text(html, encoding="utf-8")
    print("OK: Hub actualizado a v0.28 en", HTML_PATH)
    return 0


if __name__ == "__main__":
    sys.exit(main())
