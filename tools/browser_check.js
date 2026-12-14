// Browser check. Serve site/ locally, paste this into the console, then run: await check()
// Taps the centre of every lamp in both views and steps through every photo.
// Run it at 1280x800 and 390x844. Expect wrongCard, broken and covers to be empty.
// python's http.server lets the browser cache the page: add ?v=N to the URL after each build.
window.check = async () => {
  const wrongCard = [], broken = [], covers = new Set(), colours = {};
  let lamps = 0, photos = 0;
  for (const view of ['uzak', 'paris']) {
    document.querySelector(`[data-g=${view}]`).click();
    await new Promise(r => setTimeout(r, 60));
    for (const m of [...document.querySelectorAll('.m')]) {
      const id = m.dataset.id, c = m.querySelector('.cek'), r = c.getBoundingClientRect();
      const at = {bubbles: true, clientX: r.x + r.width / 2, clientY: r.y + r.height / 2, pointerId: 1, button: 0, pointerType: 'touch'};
      const el = document.elementFromPoint(at.clientX, at.clientY);
      if (!el?.closest('.m')) { wrongCard.push(id + ' is covered'); continue; }
      el.dispatchEvent(new PointerEvent('pointerdown', at)); el.dispatchEvent(new PointerEvent('pointerup', at)); lamps++;
      const open = document.querySelector('.m.on')?.dataset.id, card = document.querySelector('#kart');
      if (open !== id) wrongCard.push(`${id} opens ${open}`);
      if (view === 'paris') (colours[c.getAttribute('stroke') + (c.hasAttribute('stroke-dasharray') ? ' dashed' : '')] ??= []).push(id);
      const count = card.querySelector('.gez span'), n = count ? +count.textContent.split('/')[1] : 1;
      for (let i = 0; i < n; i++) {
        const img = card.querySelector('img');
        if (img) { photos++; await img.decode().catch(() => broken.push('photo ' + id)); }
        if (/undefined|null|NaN/.test(card.innerText)) broken.push('text ' + id);
        const k = card.getBoundingClientRect();
        for (const b of document.querySelectorAll('.alt button,.alt select,.ust a')) {
          const q = b.getBoundingClientRect();
          if (q.width && q.left < k.right && q.right > k.left && q.top < k.bottom && q.bottom > k.top) covers.add(id);
        }
        if (count) card.querySelector('[data-y="1"]').click();
      }
      card.querySelector('#kapat').click();
    }
  }
  return {width: innerWidth, pageWidth: document.documentElement.scrollWidth, lamps, photos, wrongCard, broken, covers: [...covers], colours};
};
