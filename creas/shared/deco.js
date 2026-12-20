// Décors partagés : format (?f=45|916|169), guirlande, neige, nœud. Aléatoire déterministe.
(function(){
  const q = new URLSearchParams(location.search);
  const f = q.get('f') || document.body.dataset.f || '45';
  document.body.classList.add('f' + f);
  window.FORMAT = f;
  let seed = 7;
  const rnd = () => (seed = (seed * 16807) % 2147483647, (seed - 1) / 2147483646);
  window.rnd = rnd;

  window.guirlande = function(el, opts = {}){
    const W = el.clientWidth || 1080, sag = opts.sag || 26, y0 = opts.y || 18, n = opts.n || Math.round(W / 62);
    const cols = ['#ffd84d','#ff4d5e','#4ade80','#60a5fa','#fff4c2'];
    let d = '', bulbs = '';
    const seg = W / (n);
    for (let i = 0; i < n; i++){
      const x0 = i * seg, x1 = (i + 1) * seg;
      d += (i === 0 ? `M${x0},${y0}` : '') + ` Q${(x0+x1)/2},${y0 + sag} ${x1},${y0}`;
      const bx = (x0 + x1) / 2, by = y0 + sag / 2 + 2;
      const c = cols[i % cols.length];
      bulbs += `<g transform="translate(${bx},${by})"><circle r="22" fill="${c}" opacity=".22" filter="url(#flou)"/><rect x="-4" y="-6" width="8" height="7" rx="1.5" fill="#2a3355"/><ellipse cx="0" cy="8" rx="6.5" ry="9" fill="${c}"/><ellipse cx="-2" cy="5" rx="2" ry="3" fill="#fff" opacity=".55"/></g>`;
    }
    el.innerHTML = `<svg width="${W}" height="${y0 + sag + 60}" viewBox="0 0 ${W} ${y0 + sag + 60}"><defs><filter id="flou" x="-2" y="-2" width="5" height="5"><feGaussianBlur stdDeviation="7"/></filter></defs><path d="${d}" fill="none" stroke="#1d2547" stroke-width="2.5"/>${bulbs}</svg>`;
  };

  window.neige = function(el, n = 90){
    const W = el.clientWidth, H = el.clientHeight; let h = '';
    for (let i = 0; i < n; i++){
      const s = 1.5 + rnd() * rnd() * 6, o = .12 + rnd() * .55, b = s > 5 ? 1.5 : 0;
      h += `<i style="left:${(rnd()*W).toFixed(1)}px;top:${(rnd()*H).toFixed(1)}px;width:${s.toFixed(1)}px;height:${s.toFixed(1)}px;opacity:${o.toFixed(2)};filter:blur(${b}px)"></i>`;
    }
    el.innerHTML = h;
  };

  // Nœud rouge (SVG) pour poser sur une carte
  window.NOEUD = `<svg viewBox="0 0 200 120" xmlns="http://www.w3.org/2000/svg"><defs><linearGradient id="r1" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ff3b55"/><stop offset="1" stop-color="#a50d26"/></linearGradient><linearGradient id="r2" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#e0243f"/><stop offset="1" stop-color="#8f0b21"/></linearGradient></defs>
  <path d="M100 58 C70 20 18 8 14 34 C10 60 62 66 100 60Z" fill="url(#r1)"/><path d="M100 58 C130 20 182 8 186 34 C190 60 138 66 100 60Z" fill="url(#r1)"/>
  <path d="M96 62 L64 116 L80 110 L88 120 L102 64Z" fill="url(#r2)"/><path d="M104 62 L136 116 L120 110 L112 120 L98 64Z" fill="url(#r2)"/>
  <path d="M40 30 C55 26 80 40 96 54" stroke="#ff8a9a" stroke-width="3" fill="none" opacity=".5"/><path d="M160 30 C145 26 120 40 104 54" stroke="#ff8a9a" stroke-width="3" fill="none" opacity=".5"/>
  <ellipse cx="100" cy="58" rx="16" ry="14" fill="#c8102e"/><ellipse cx="96" cy="54" rx="6" ry="4" fill="#ff6b7d" opacity=".6"/></svg>`;

  window.addEventListener('DOMContentLoaded', () => {
    document.querySelectorAll('[data-guirlande]').forEach(el => guirlande(el, {y: +el.dataset.y || 18}));
    document.querySelectorAll('[data-neige]').forEach(el => neige(el, +el.dataset.neige || 90));
    document.querySelectorAll('[data-noeud]').forEach(el => el.innerHTML = NOEUD);
  });
})();
