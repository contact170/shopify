// Moteur de rendu image par image : met en pause toutes les animations CSS
// et expose seek(t) (secondes). Ouvrir la page avec ?play pour une lecture en temps réel.
(function(){
  let anims = [], compteurs = [];
  const fr = (v, dec) => { const [e, d] = v.toFixed(dec).split('.'); return e.replace(/\B(?=(\d{3})+(?!\d))/g, '\u00a0') + (d ? ',' + d : ''); };
  const easeOut = x => 1 - Math.pow(1 - x, 4);
  window.motionInit = function(){
    document.querySelectorAll('.sc').forEach(s => {
      const [a, b] = s.dataset.t.split('-').map(Number);
      s.style.setProperty('--t0', a + 's'); s.style.setProperty('--t1', b + 's'); s.style.setProperty('--dur', (b - a) + 's');
      s._t0 = a;
    });
    compteurs = [...document.querySelectorAll('[data-compte]')].map(el => {
      const sc = el.closest('.sc');
      return {el, de: +(el.dataset.de || 0), a: +el.dataset.compte, t: (sc ? sc._t0 : 0) + +(el.dataset.at || 0),
        d: +(el.dataset.duree || 1.4), dec: +(el.dataset.dec || 0), suf: el.dataset.suf || ''};
    });
    void getComputedStyle(document.body).opacity;
    anims = document.getAnimations();
    anims.forEach(a => a.pause());
    window.seek(0);
    return +document.body.dataset.dur;
  };
  window.seek = function(t){
    for (const a of anims) a.currentTime = t * 1000;
    for (const c of compteurs){
      const x = Math.min(1, Math.max(0, (t - c.t) / c.d));
      c.el.innerHTML = (fr(c.de + (c.a - c.de) * easeOut(x), c.dec) + c.suf).replace(/\u00a0/g, '<i class="sep"></i>');
    }
    if (window.onSeek) window.onSeek(t);
  };
  window.addEventListener('load', async () => {
    await document.fonts.ready;
    if (!new URLSearchParams(location.search).has('play')) return;
    const dur = motionInit(), t0 = performance.now();
    const boucle = () => { seek(((performance.now() - t0) / 1000) % dur); requestAnimationFrame(boucle); };
    boucle();
  });
})();
// Icônes (traits) et neige animée
(function(){
  const P = {
    check:'<path d="M5 12.5l4.5 4.5L19 7.5"/>',
    bouclier:'<path d="M12 3l7.5 3v5.6c0 4.6-3.1 7.9-7.5 9.4-4.4-1.5-7.5-4.8-7.5-9.4V6z"/><path d="M8.6 12.2l2.4 2.4 4.6-4.8"/>',
    camion:'<path d="M2.5 6.5h11v9.5h-11zM13.5 9.5h4.2l3.3 3.4V16h-7.5"/><circle cx="6.5" cy="17.4" r="1.9"/><circle cx="17" cy="17.4" r="1.9"/>',
    horloge:'<circle cx="12" cy="12" r="9"/><path d="M12 7v5.2l3.4 2"/>',
    carte:'<rect x="2.5" y="5.5" width="19" height="13" rx="2.5"/><path d="M2.5 10h19M6.5 14.5h4"/>',
    euro:'<path d="M17.5 6.6A7 7 0 1 0 17.5 17.4M4 10.2h9M4 13.8h9"/>',
    outil:'<path d="M14.7 6.3a4 4 0 0 0-5.4 5.2L3.8 17a1.6 1.6 0 0 0 2.3 2.3l5.5-5.5a4 4 0 0 0 5.2-5.4l-2.5 2.5-2.1-.5-.5-2.1z"/>',
    tel:'<rect x="6.5" y="2.5" width="11" height="19" rx="2.6"/><path d="M10.5 18.5h3"/>',
    cloche:'<path d="M6 16.5V11a6 6 0 0 1 12 0v5.5l1.5 1.5h-15zM10 20.5a2.2 2.2 0 0 0 4 0"/>',
    maison:'<path d="M3.5 11 12 4l8.5 7M6 9.5V20h12V9.5"/><path d="M10 20v-5h4v5"/>',
    batterie:'<rect x="2.5" y="7" width="17" height="10" rx="2"/><path d="M21.5 10.5v3"/><path d="M5.5 10h6v4h-6z" fill="currentColor"/>',
    antenne:'<path d="M12 11v10M8.5 21h7"/><circle cx="12" cy="9" r="1.6"/><path d="M8.3 5.3a5.2 5.2 0 0 0 0 7.4M15.7 5.3a5.2 5.2 0 0 1 0 7.4M5.6 2.6a9 9 0 0 0 0 12.8M18.4 2.6a9 9 0 0 1 0 12.8"/>',
    son:'<path d="M4 9.5h3.5L12.5 5v14l-5-4.5H4z"/><path d="M15.5 9a4 4 0 0 1 0 6M18 6.5a7.5 7.5 0 0 1 0 11"/>',
    patte:'<ellipse cx="12" cy="15.5" rx="4.2" ry="3.6"/><circle cx="6.2" cy="10.6" r="1.9"/><circle cx="17.8" cy="10.6" r="1.9"/><circle cx="9.3" cy="6.4" r="1.9"/><circle cx="14.7" cy="6.4" r="1.9"/>',
    fumee:'<path d="M5 17.5c0-2 1.7-3.4 3.6-3.1.4-2.3 2.4-3.9 4.7-3.7 2.2.2 3.9 2 4 4.2a3 3 0 0 1-.6 5.9H7.6A2.6 2.6 0 0 1 5 17.5z"/><path d="M9 7.5c0-1.6 1.3-2 1.3-3.5M13.5 7c0-1.6 1.3-2 1.3-3.5"/>',
    soleil:'<circle cx="12" cy="12" r="4"/><path d="M12 2.5v2.2M12 19.3v2.2M2.5 12h2.2M19.3 12h2.2M5.3 5.3l1.6 1.6M17.1 17.1l1.6 1.6M5.3 18.7l1.6-1.6M17.1 6.9l1.6-1.6"/>',
    oeil:'<path d="M2.5 12S6 5.5 12 5.5 21.5 12 21.5 12 18 18.5 12 18.5 2.5 12 2.5 12z"/><circle cx="12" cy="12" r="3"/>',
    cadenas:'<rect x="4.5" y="10.5" width="15" height="10.5" rx="2.4"/><path d="M8 10.5V7.8a4 4 0 0 1 8 0v2.7"/>',
    etoile:'<path d="M12 3.2l2.7 5.6 6.1.8-4.5 4.2 1.1 6.1L12 17l-5.4 2.9 1.1-6.1-4.5-4.2 6.1-.8z" fill="currentColor" stroke="none"/>',
    retour:'<path d="M4 9h11a5 5 0 0 1 0 10H8"/><path d="M8 5 4 9l4 4"/>',
    france:'<path d="M12 2.8l2.6 1.6 3.4-.6.6 3.3 2.6 2.1-1.6 3 .9 3.4-3.2 1.2-1.8 3-3.4-.9-3.3 1-1.6-3.1-3.2-1.4 1-3.3-1.5-3 2.7-2 .8-3.3 3.4.7z"/>',
    plus:'<path d="M12 5v14M5 12h14"/>',
    bulle:'<path d="M4 5.5h16v10.5H10l-4.5 3.5V16H4z"/><path d="M8 9.5h8M8 12.5h5"/>',
    wifi:'<path d="M2.5 9a14 14 0 0 1 19 0M5.5 12.3a9.5 9.5 0 0 1 13 0M8.6 15.6a5 5 0 0 1 6.8 0"/><circle cx="12" cy="19" r="1.2" fill="currentColor"/>',
    eclair:'<path d="M13 2.5 5 13.5h6l-1 8 8-11h-6z"/>'
  };
  window.ICO = n => `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">${P[n] || ''}</svg>`;
  window.neigeAnimee = function(el, n = 120){
    let s = 11; const r = () => (s = (s * 16807) % 2147483647, (s - 1) / 2147483646); let h = '';
    for (let i = 0; i < n; i++){
      const t = 1.5 + r() * r() * 6.5, v = 9 + (7 - t) * 1.6 + r() * 4;
      h += `<i style="left:${(r()*1920).toFixed(0)}px;width:${t.toFixed(1)}px;height:${t.toFixed(1)}px;opacity:${(.15 + r()*.6).toFixed(2)};${t > 5.5 ? 'filter:blur(1.6px);' : ''}--v:${v.toFixed(1)}s;--r:-${(r()*v).toFixed(2)}s;--dx:${((r()-.5)*240).toFixed(0)}px"></i>`;
    }
    el.innerHTML = h;
  };
  document.addEventListener('DOMContentLoaded', () => {
    document.querySelectorAll('[data-ico]').forEach(el => el.innerHTML = ICO(el.dataset.ico));
    document.querySelectorAll('[data-neige-v]').forEach(el => neigeAnimee(el, +el.dataset.neigeV || 120));
    document.querySelectorAll('.guirlande[data-guirlande]').forEach(el => el.classList.add('vive'));
  });
})();
