// Horizontal galleries: the arrow buttons [data-gallery-scroll="<id>"][data-step="±1"] scroll by about one photo.
document.querySelectorAll('[data-gallery-scroll]').forEach((button) => {
  button.addEventListener('click', () => {
    const track = document.getElementById(button.dataset.galleryScroll);
    if (!track) return;
    const card = track.firstElementChild;
    const step = card ? card.getBoundingClientRect().width + 20 : 360;
    track.scrollBy({ left: Number(button.dataset.step) * step, behavior: 'smooth' });
  });
});
