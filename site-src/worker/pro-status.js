// Cloudflare Worker (offre gratuite) : dit au site si un compte MTB Explorer est abonné Pro.
// Le site envoie le jeton de connexion Firebase ; le Worker le vérifie, puis interroge RevenueCat avec la clé SECRÈTE
// (jamais dans le navigateur ni dans le dépôt : secret du Worker `RC_SECRET`, saisi par seb dans Cloudflare).
// Variables : RC_SECRET (secret), ALLOWED_ORIGINS ("https://mtbexplorer.fr,https://mtb-explorer.github.io"),
//             OPEN_BETA ("1" tant que la vente n'est pas ouverte : tout compte connecté est « Pro »).
const PROJECT = 'mtb-explorer';
const JWKS = 'https://www.googleapis.com/service_accounts/v1/jwk/securetoken@system.gserviceaccount.com';
const b64 = (s) => Uint8Array.from(atob(s.replace(/-/g, '+').replace(/_/g, '/')), (c) => c.charCodeAt(0));
const json = (o, status, h) => new Response(JSON.stringify(o), { status, headers: { 'content-type': 'application/json', 'cache-control': 'no-store', ...h } });

export async function verifyFirebaseToken(token, fetchJwks = () => fetch(JWKS).then((r) => r.json()), now = Date.now()) {
  const [h, p, s] = String(token || '').split('.');
  if (!h || !p || !s) throw new Error('format');
  const head = JSON.parse(new TextDecoder().decode(b64(h)));
  const pay = JSON.parse(new TextDecoder().decode(b64(p)));
  if (head.alg !== 'RS256' || !head.kid) throw new Error('alg');
  const jwk = ((await fetchJwks()).keys || []).find((k) => k.kid === head.kid);
  if (!jwk) throw new Error('kid');
  const key = await crypto.subtle.importKey('jwk', jwk, { name: 'RSASSA-PKCS1-v1_5', hash: 'SHA-256' }, false, ['verify']);
  const ok = await crypto.subtle.verify('RSASSA-PKCS1-v1_5', key, b64(s), new TextEncoder().encode(h + '.' + p));
  const t = Math.floor(now / 1000);
  if (!ok || pay.aud !== PROJECT || pay.iss !== 'https://securetoken.google.com/' + PROJECT || !pay.sub || pay.exp <= t || pay.iat > t + 60) throw new Error('claims');
  return pay;
}

// Testeur de la bêta = ligne testeursIphone/<e-mail> (lisible par son propriétaire seul, règle Firestore existante) ou compte admins/<uid>.
// Lecture faite AVEC le jeton de la personne : les règles Firestore décident, le Worker n'a aucun droit propre. E-mail vérifié exigé.
export async function isBetaTester(pay, token, fetcher = fetch) {
  const base = 'https://firestore.googleapis.com/v1/projects/' + PROJECT + '/databases/(default)/documents/';
  const get = async (path) => (await fetcher(base + path, { headers: { Authorization: 'Bearer ' + token } })).status === 200;
  if (await get('admins/' + encodeURIComponent(pay.sub))) return true;
  const email = String(pay.email || '').toLowerCase();
  if (!email || pay.email_verified !== true) return false;
  return get('testeursIphone/' + encodeURIComponent(email));
}

export async function proFromRevenueCat(uid, secret, fetcher = fetch, now = Date.now()) {
  const r = await fetcher('https://api.revenuecat.com/v1/subscribers/' + encodeURIComponent(uid), { headers: { Authorization: 'Bearer ' + secret } });
  if (!r.ok) throw new Error('rc ' + r.status);
  const e = ((await r.json()).subscriber?.entitlements || {}).pro;
  if (!e) return { pro: false };
  const end = e.expires_date ? Date.parse(e.expires_date) : null;
  if (end !== null && end < now) return { pro: false };
  return { pro: true, expiresAt: e.expires_date || null };
}

export default {
  async fetch(req, env) {
    const origin = req.headers.get('origin') || '';
    const allowed = String(env.ALLOWED_ORIGINS || '').split(',').map((x) => x.trim()).filter(Boolean);
    const cors = allowed.includes(origin) ? { 'access-control-allow-origin': origin, vary: 'origin', 'access-control-allow-headers': 'authorization' } : { vary: 'origin' };
    if (req.method === 'OPTIONS') return new Response(null, { status: 204, headers: cors });
    if (req.method !== 'GET') return json({ error: 'method' }, 405, cors);
    if (origin && !allowed.includes(origin)) return json({ error: 'origin' }, 403, cors);
    const token = (req.headers.get('authorization') || '').replace(/^Bearer /, '');
    let pay;
    try { pay = await verifyFirebaseToken(token); }
    catch { return json({ error: 'auth' }, 401, cors); }
    if (env.OPEN_BETA === '1') {
      // Bêta fermée : seuls les testeurs inscrits ont accès (et alors tout est ouvert).
      try { return json((await isBetaTester(pay, token)) ? { pro: true, beta: true, tester: true } : { pro: false, beta: true, tester: false, emailVerified: pay.email_verified === true }, 200, cors); }
      catch { return json({ error: 'unavailable' }, 503, cors); }
    }
    try { return json(await proFromRevenueCat(pay.sub, env.RC_SECRET), 200, cors); }
    catch { return json({ error: 'unavailable' }, 503, cors); }
  },
};
