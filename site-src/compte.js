// Page « Mon compte » : connexion Firebase (même compte que l'appli) + lecture du statut Pro.
// Aucune donnée personnelle n'est stockée par le site ; le mot de passe n'est jamais lu hors du formulaire.
import { initializeApp } from 'https://www.gstatic.com/firebasejs/10.14.1/firebase-app.js';
import { getAuth, onAuthStateChanged, signInWithEmailAndPassword, signOut, sendPasswordResetEmail, createUserWithEmailAndPassword, sendEmailVerification } from 'https://www.gstatic.com/firebasejs/10.14.1/firebase-auth.js';

// Configuration Firebase web : publique par conception (comme dans l'appli). La sécurité vient des règles Firestore.
const app = initializeApp({ apiKey: 'AIzaSyAUM-FEpjonFHdt5XBJhNZjOsMhAcyfqlo', authDomain: 'mtb-explorer.firebaseapp.com', projectId: 'mtb-explorer' });
const auth = getAuth(app);
const $ = (i) => document.getElementById(i);
const say = (t) => { $('msg').textContent = t; };
const ERR = {
  'auth/invalid-credential': 'Adresse ou mot de passe incorrect.', 'auth/invalid-email': 'Adresse e-mail invalide.',
  'auth/too-many-requests': 'Trop d’essais. Réessaie dans quelques minutes.', 'auth/network-request-failed': 'Pas de connexion Internet.',
  'auth/user-disabled': 'Ce compte est désactivé.', 'auth/email-already-in-use': 'Un compte existe déjà avec cette adresse : utilise « Se connecter ».',
  'auth/weak-password': 'Mot de passe trop court (8 caractères minimum, avec un chiffre).',
};

$('f').addEventListener('submit', async (e) => {
  e.preventDefault(); say('Connexion…');
  try { await signInWithEmailAndPassword(auth, $('em').value.trim(), $('pw').value); $('pw').value = ''; say(''); }
  catch (err) { say(ERR[err.code] || 'Connexion impossible. Réessaie.'); }
});
$('reset').addEventListener('click', async () => {
  const em = $('em').value.trim(); if (!em) return say('Saisis d’abord ton adresse e-mail.');
  try { await sendPasswordResetEmail(auth, em); } catch (err) { /* même message dans tous les cas */ }
  say('Si un compte existe avec cette adresse, un e-mail de réinitialisation vient d’être envoyé.');
});
$('signup').addEventListener('click', async () => {
  const em = $('em').value.trim(), pw = $('pw').value;
  if (!em || !pw) return say('Saisis ton adresse e-mail et choisis un mot de passe.');
  if (!$('age16') || !$('age16').checked) return say('Coche la case : tu as 16 ans ou plus et tu acceptes les Conditions et la politique de confidentialité.');
  if (pw.length < 8 || !/[0-9]/.test(pw)) return say('Mot de passe : 8 caractères minimum, avec au moins un chiffre.');
  say('Création du compte…');
  try {
    const c = await createUserWithEmailAndPassword(auth, em, pw); $('pw').value = '';
    try { await sendEmailVerification(c.user); } catch (err) { /* renvoi possible plus tard */ }
    say('');
  } catch (err) { say(ERR[err.code] || 'Création impossible. Réessaie.'); }
});
$('bye').addEventListener('click', () => signOut(auth));

async function proStatus(user) {
  const api = window.MTBE_PRO_API;
  if (!api) return { state: 'unknown' };
  try {
    const r = await fetch(api, { headers: { Authorization: 'Bearer ' + (await user.getIdToken()) } });
    if (!r.ok) return { state: 'unknown' };
    const j = await r.json();
    return { state: j.beta && j.tester === false ? 'closed' : j.pro ? 'pro' : 'free', verified: j.emailVerified !== false, beta: !!j.beta, expiresAt: j.expiresAt, willRenew: j.willRenew, trial: j.trial };
  } catch { return { state: 'unknown' }; }
}
function label(s) {
  if (s.state === 'pro') {
    if (s.beta) return 'Bêta : tout est ouvert sur ton compte, comme dans l’appli.';
    const end = s.expiresAt ? new Date(s.expiresAt).toLocaleDateString('fr-FR') : '';
    return (s.trial ? 'Essai Pro' : 'MTB Explorer Pro') + (end ? (s.willRenew ? ' · renouvelé le ' : ' · se termine le ') + end : '') + ' : tout est ouvert.';
  }
  if (s.state === 'closed') return s.verified ? 'Ton compte n’est pas inscrit à la bêta : l’accès est réservé aux testeurs inscrits.' : 'Vérifie ton adresse e-mail (clique sur le lien reçu par e-mail, pense aux courriers indésirables), puis déconnecte-toi et reconnecte-toi. L’accès est réservé aux testeurs inscrits à la bêta.';
  if (s.state === 'free') return 'Version gratuite. Passe à Pro depuis l’appli pour tout ouvrir.';
  return 'Statut de l’abonnement indisponible pour l’instant. Pendant la bêta, tout est ouvert.';
}
onAuthStateChanged(auth, async (u) => {
  $('out').hidden = !!u; $('in').hidden = !u;
  if (!u) return;
  $('who').textContent = u.email || 'Mon compte'; $('st').textContent = 'Vérification de ton abonnement…';
  const s = await proStatus(u);
  $('st').textContent = label(s);
  $('open').hidden = s.state === 'closed';
  $('join').hidden = s.state !== 'closed';
});
