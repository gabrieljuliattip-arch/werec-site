(() => {
  // Menu mobile
  const toggle = document.querySelector('.menu-toggle');
  const nav = document.querySelector('.site-header nav');
  toggle?.addEventListener('click', () => {
    const open = nav.classList.toggle('open');
    toggle.setAttribute('aria-expanded', open);
  });

  // Submenus (clique/toque)
  document.querySelectorAll('.has-sub > button').forEach((btn) => {
    btn.addEventListener('click', (ev) => {
      ev.stopPropagation();
      const li = btn.parentElement;
      const open = !li.classList.contains('open');
      document.querySelectorAll('.has-sub.open').forEach((x) => { x.classList.remove('open'); x.firstElementChild.setAttribute('aria-expanded', 'false'); });
      li.classList.toggle('open', open);
      btn.setAttribute('aria-expanded', open);
    });
  });
  document.addEventListener('click', () => document.querySelectorAll('.has-sub.open').forEach((x) => x.classList.remove('open')));

  // YouTube leve: só carrega o player ao clicar
  document.querySelectorAll('.yt').forEach((el) => {
    el.addEventListener('click', () => {
      const f = document.createElement('iframe');
      f.src = `https://www.youtube-nocookie.com/embed/${el.dataset.id}?autoplay=1&rel=0`;
      f.allow = 'autoplay; encrypted-media; picture-in-picture; fullscreen';
      f.title = el.getAttribute('aria-label') || 'Vídeo';
      el.replaceChildren(f);
    }, { once: true });
  });

  // Lightbox das galerias
  const lb = document.querySelector('.lightbox');
  if (!lb) return;
  const lbImg = lb.querySelector('img');
  let list = [], idx = 0;
  const show = (i) => { idx = (i + list.length) % list.length; lbImg.src = list[idx].dataset.full; };
  document.querySelectorAll('.gallery').forEach((g) => {
    const items = [...g.querySelectorAll('.g-item')];
    items.forEach((a, i) => a.addEventListener('click', (ev) => {
      ev.preventDefault();
      list = items; show(i); lb.hidden = false; document.body.style.overflow = 'hidden';
      lb.querySelector('.lb-close').focus();
    }));
  });
  const close = () => { lb.hidden = true; lbImg.src = ''; document.body.style.overflow = ''; };
  lb.querySelector('.lb-close').addEventListener('click', close);
  lb.querySelector('.lb-prev').addEventListener('click', () => show(idx - 1));
  lb.querySelector('.lb-next').addEventListener('click', () => show(idx + 1));
  lb.addEventListener('click', (ev) => { if (ev.target === lb) close(); });
  document.addEventListener('keydown', (ev) => {
    if (lb.hidden) return;
    if (ev.key === 'Escape') close();
    if (ev.key === 'ArrowLeft') show(idx - 1);
    if (ev.key === 'ArrowRight') show(idx + 1);
  });
})();
