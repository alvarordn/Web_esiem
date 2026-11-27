// Live countdown to the event date in #countdown[data-target] (ISO 8601).
(function () {
  const root = document.getElementById('countdown');
  if (!root) return;
  const target = new Date(root.dataset.target).getTime();
  const units = {};
  root.querySelectorAll('[data-unit]').forEach((el) => { units[el.dataset.unit] = el; });
  const pad = (n) => String(n).padStart(2, '0');

  function tick() {
    const diff = target - Date.now();
    if (diff <= 0) {
      root.hidden = true;
      const done = document.getElementById('countdown-done');
      if (done) done.hidden = false;
      clearInterval(timer);
      return;
    }
    const s = Math.floor(diff / 1000);
    units.days.textContent = pad(Math.floor(s / 86400));
    units.hours.textContent = pad(Math.floor((s % 86400) / 3600));
    units.minutes.textContent = pad(Math.floor((s % 3600) / 60));
    units.seconds.textContent = pad(s % 60);
  }

  const timer = setInterval(tick, 1000);
  tick();
})();
