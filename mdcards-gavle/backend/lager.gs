/**
 * MDcards – lager i molnet (Google Apps Script).
 * Sparar antal, pris och "kommer snart" per produkt. Ingen kod eller hemlighet ligger i filen:
 * personalens PIN sparas under Projektinställningar → Skriptegenskaper som PIN.
 *
 * Driftsätt: Distribuera → Ny distribution → Webbapp, kör som: jag, åtkomst: alla.
 * Klistra in webbappens adress i assets/lager-config.js (MD_LAGER_URL).
 */
const PROPS = PropertiesService.getScriptProperties();

function doGet() {
  return svar({ lager: JSON.parse(PROPS.getProperty('LAGER') || '{}'), andrad: PROPS.getProperty('ANDRAD') || null });
}

function doPost(e) {
  const cache = CacheService.getScriptCache();
  const fel = +(cache.get('fel') || 0);
  if (fel >= 5) return svar({ fel: 'For manga felaktiga forsok. Vanta 10 minuter.' });

  let b;
  try { b = JSON.parse(e.postData.contents); } catch (x) { return svar({ fel: 'Ogiltig data' }); }

  const pin = PROPS.getProperty('PIN');
  if (!pin || String(b.pin) !== pin) {
    cache.put('fel', String(fel + 1), 600);
    return svar({ fel: 'Fel kod' });
  }
  if (b.bara_logga_in) return svar({ ok: true });

  const ren = {};
  Object.keys(b.lager || {}).slice(0, 300).forEach(function (id) {
    if (!/^[a-z0-9-]{1,40}$/.test(id)) return;
    const v = b.lager[id] || {};
    const antal = Math.max(0, Math.min(9999, parseInt(v.antal, 10) || 0));
    const pris = v.pris === null || v.pris === '' || v.pris === undefined ? null : Math.max(0, Math.min(1000000, parseInt(v.pris, 10) || 0));
    ren[id] = { antal: antal, pris: pris, kommer: !!v.kommer };
  });

  const lock = LockService.getScriptLock();
  lock.waitLock(10000);
  try {
    PROPS.setProperty('LAGER', JSON.stringify(ren));
    PROPS.setProperty('ANDRAD', new Date().toISOString());
  } finally { lock.releaseLock(); }
  return svar({ ok: true });
}

function svar(o) {
  return ContentService.createTextOutput(JSON.stringify(o)).setMimeType(ContentService.MimeType.JSON);
}
