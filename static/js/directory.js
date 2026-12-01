// «Empresas confirmadas»: client-side sector and specialty filters + live text search; clicking a card opens its ficha (<dialog>).
(function () {
  const companies = JSON.parse(document.getElementById('companies-data').textContent);
  const grid = document.getElementById('company-grid');
  const search = document.getElementById('company-search');
  const sector = document.getElementById('sector-filter');
  const specialty = document.getElementById('specialty-filter');
  const count = document.getElementById('result-count');
  const empty = document.getElementById('no-results');
  const modal = document.getElementById('company-modal');

  const normalize = (text) => (text || '').normalize('NFD').replace(/[̀-ͯ]/g, '').toLowerCase();
  const safeUrl = (url) => (/^https?:\/\//i.test(url || '') ? url : '');
  const el = (tag, className, text) => {
    const node = document.createElement(tag);
    if (className) node.className = className;
    if (text) node.textContent = text;
    return node;
  };

  function logo(company, big) {
    if (company.logo) {
      const img = el('img', big ? 'max-h-24 max-w-full object-contain' : 'max-h-10 max-w-[9rem] object-contain');
      img.src = company.logo;
      img.alt = company.name;
      img.loading = 'lazy';
      return img;
    }
    return el('span', `font-extrabold text-azul text-center ${big ? 'text-2xl' : 'text-sm'}`, company.name);
  }

  function card(company, index) {
    const button = el('button', 'card p-6 text-left flex flex-col justify-between group hover:shadow-md transition-shadow cursor-pointer');
    button.type = 'button';
    button.dataset.index = index;

    const top = el('div');
    const logoBox = el('div', 'h-14 w-fit px-3 mb-4 rounded-xl bg-slate-50 border border-slate-100 flex items-center justify-center');
    logoBox.appendChild(logo(company, false));
    top.append(logoBox, el('p', 'kicker', company.sectorLabel),
      el('h3', 'text-lg text-slate-800 mt-0.5 group-hover:text-rojo transition-colors', company.name),
      el('p', 'text-xs text-slate-600 mt-2 line-clamp-2 leading-relaxed', company.summary || 'Empresa participante en el encuentro.'));

    const foot = el('div', 'mt-5 pt-4 border-t border-slate-100 flex items-center justify-between text-xs');
    foot.append(el('span', 'text-slate-500 font-medium', company.advert ? '📣 Convocatoria destacada' : '📍 Stand expositor'),
      el('span', 'font-bold text-grad-red-navy', 'Ver ficha →'));
    button.append(top, foot);
    return button;
  }

  function render() {
    const query = normalize(search.value.trim());
    const visible = companies
      .map((company, index) => ({ company, index }))
      .filter(({ company: c }) => (!sector.value || c.sector === sector.value) &&
        (!specialty.value || c.specialties.includes(specialty.value)) &&
        (!query || normalize(`${c.name} ${c.summary} ${c.sectorLabel} ${c.specialtyLabels.join(' ')}`).includes(query)));
    grid.replaceChildren(...visible.map(({ company, index }) => card(company, index)));
    empty.hidden = visible.length > 0;
    count.textContent = visible.length;
  }

  function open(company) {
    modal.querySelector('#cm-logo').replaceChildren(logo(company, true));
    modal.querySelector('#cm-sector').textContent = company.sectorLabel;
    modal.querySelector('#cm-name').textContent = company.name;
    modal.querySelector('#cm-desc').textContent = company.summary || 'Empresa participante en el encuentro.';
    const chips = company.specialtyLabels.map((label) => el('li', 'px-3 py-1 rounded-full bg-azul/5 border border-azul/15 text-xs font-semibold text-azul', label));
    modal.querySelector('#cm-specialties').replaceChildren(...chips);
    modal.querySelector('#cm-specialties-box').hidden = !chips.length;
    const web = modal.querySelector('#cm-web');
    web.href = safeUrl(company.website) || '#';
    web.hidden = !safeUrl(company.website);

    const adBox = modal.querySelector('#cm-ad-box');
    const adImg = modal.querySelector('#cm-ad-img');
    adBox.hidden = !company.advert;
    if (company.advert) {
      modal.querySelector('#cm-ad-link').href = company.advert;
      adImg.hidden = !company.advertIsImage;
      adImg.src = company.advertIsImage ? company.advert : '';
      adImg.alt = `Anuncio de ${company.name}`;
    }
    modal.showModal();
  }

  grid.addEventListener('click', (event) => {
    const button = event.target.closest('[data-index]');
    if (button) open(companies[Number(button.dataset.index)]);
  });
  modal.querySelector('[data-close]').addEventListener('click', () => modal.close());
  modal.addEventListener('click', (event) => { if (event.target === modal) modal.close(); });  // backdrop
  search.addEventListener('input', render);
  sector.addEventListener('change', render);
  specialty.addEventListener('change', render);
  render();
})();
