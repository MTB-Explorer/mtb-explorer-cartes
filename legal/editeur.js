// Coordonnées de l'éditeur de MTB Explorer, reprises par toutes les pages publiques
// (confidentialité, suppression de compte, assistance).
// À COMPLÉTER par seb : tant qu'un champ est vide, les pages affichent « [à compléter] ».
// Doit rester identique à EDITOR dans src/legal.js de l'appli.
window.EDITEUR = {
  nom: 'MTB Explorer (pseudo de l\'éditeur)', // pseudo public, choisi par seb le 20/12 ; nom légal à ajouter après création de la micro-entreprise
  email: 'MTBExplorer13@gmail.com',  // adresse de contact publique (questions, demandes RGPD, suppression)
  ville: '',  // facultatif
};
(function () {
  var E = window.EDITEUR, TODO = '[à compléter]';
  function fill() {
    document.querySelectorAll('[data-ed]').forEach(function (el) {
      var k = el.getAttribute('data-ed'), v = (E[k] || '').trim();
      if (k === 'email' && v) { // nœuds DOM, jamais innerHTML (audit sécurité 16/12/2026)
        var a = document.createElement('a'); a.setAttribute('href', 'mailto:' + v.replace(/[^A-Za-z0-9.@+_-]/g, '')); a.textContent = v;
        el.textContent = ''; el.appendChild(a);
      }
      else if (v) { el.textContent = (k === 'ville' ? ', ' : '') + v; }
      else if (k !== 'ville') { el.textContent = TODO; el.className += ' todo'; }
    });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', fill); else fill();
})();
