// Home page: photo carousel of past editions (previous, current and next photo; arrows and dots; the centre one enlarges).
(function () {
  const root = document.getElementById('carousel');
  if (!root) return;
  const images = JSON.parse(document.getElementById('carousel-data').textContent);
  let current = 1;
  const slot = (name) => root.querySelector(`[data-slot="${name}"]`);
  const dots = root.querySelectorAll('[data-carousel-dot]');

  function render() {
    const total = images.length;
    slot('prev').src = images[(current - 1 + total) % total].src;
    slot('next').src = images[(current + 1) % total].src;
    slot('curr').src = images[current].src;
    slot('curr').alt = images[current].alt;
    dots.forEach((dot, i) => {
      const active = i === current;
      dot.className = `carousel-dot h-2 rounded-full transition-all ${active ? 'w-6 grad-red-navy' : 'w-2 bg-slate-300 hover:bg-slate-400'}`;
      dot.setAttribute('aria-current', String(active));
    });
  }
  const move = (step) => { current = (current + step + images.length) % images.length; render(); };
  root.querySelectorAll('[data-carousel="prev"]').forEach((b) => b.addEventListener('click', () => move(-1)));
  root.querySelectorAll('[data-carousel="next"]').forEach((b) => b.addEventListener('click', () => move(1)));
  dots.forEach((dot) => dot.addEventListener('click', () => { current = Number(dot.dataset.carouselDot); render(); }));
  // Clicking the centre photo enlarges it in the shared lightbox, browsable through every carousel photo.
  const zoomTriggers = root.querySelectorAll('[data-lightbox-group="inicio"]');
  root.querySelector('[data-carousel-zoom]').addEventListener('click', () => zoomTriggers[current].click());
  images.forEach((image) => { new Image().src = image.src; });  // preload, so rotating doesn't flash
})();
