// Click-to-enlarge for any [data-lightbox="<image url>"] (optional data-caption), shown in <dialog id="lightbox">
// (templates/includes/lightbox.html). Triggers sharing data-lightbox-group="<name>" can be browsed with the
// arrow buttons and the ← / → keys. Delegated, so it also works for content rendered later (e.g. panel.js).
(function () {
  const dialog = document.getElementById('lightbox');
  if (!dialog) return;
  const img = document.getElementById('lightbox-img');
  const caption = document.getElementById('lightbox-caption');
  const counter = document.getElementById('lightbox-counter');
  const arrows = dialog.querySelectorAll('[data-lightbox-step]');
  let group = [];
  let index = 0;

  function show(i) {
    index = (i + group.length) % group.length; // wraps around
    const trigger = group[index];
    img.src = trigger.dataset.lightbox;
    img.alt = trigger.dataset.caption || '';
    caption.textContent = trigger.dataset.caption || '';
    counter.textContent = `${index + 1} / ${group.length}`;
  }

  document.addEventListener('click', (event) => {
    const trigger = event.target.closest('[data-lightbox]');
    if (!trigger) return;
    event.preventDefault(); // links keep an href as a no-JS fallback
    const name = trigger.dataset.lightboxGroup;
    group = name ? [...document.querySelectorAll('[data-lightbox-group]')].filter((el) => el.dataset.lightboxGroup === name) : [trigger];
    const multiple = group.length > 1;
    arrows.forEach((arrow) => { arrow.hidden = !multiple; });
    counter.hidden = !multiple;
    show(group.indexOf(trigger));
    dialog.showModal();
  });

  arrows.forEach((arrow) => arrow.addEventListener('click', () => show(index + Number(arrow.dataset.lightboxStep))));
  dialog.addEventListener('keydown', (event) => {
    if (group.length < 2) return;
    if (event.key === 'ArrowLeft') show(index - 1);
    if (event.key === 'ArrowRight') show(index + 1);
  });

  // Close with the × button or by clicking the backdrop (outside the image); Esc is handled by <dialog>.
  dialog.addEventListener('click', (event) => {
    if (event.target === dialog || event.target.closest('[data-lightbox-close]')) dialog.close();
  });
})();
