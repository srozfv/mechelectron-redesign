import items from './catalog-data.json';

const featured = ['vkm-10','vet-1-2c','vr4900-14','pfs','vet-2c','RP422','vkm-8','psf'];
const modelInformation = {
  'vkm-10': { model: 'crane', description: 'Крановые электронные весы для взвешивания подвешенных грузов.' },
  'vet-1-2c': { model: 'platform', description: 'Напольные весы со стальной платформой и выносным светодиодным индикатором. Работают от сети и аккумулятора.' },
  'vr4900-14': { model: 'retail', description: 'Торговые весы с дисплеями массы, цены и стоимости.' },
};
const order = new Map(featured.map((id,index) => [id,index]));
const sorted = [...items].sort((a,b) => (order.get(a.id) ?? featured.length) - (order.get(b.id) ?? featured.length) || a.name.localeCompare(b.name,'ru'));
const byId = new Map(sorted.map((item) => [item.id,item]));
const normalize = (text) => text.toLowerCase().replaceAll('ё','е').replace(/[^a-zа-я0-9]+/g,' ');
const altNormalize = (text) => normalize(text).replace(/[abcekmhoptxy]/g, (char) => ({ a:'а',b:'в',c:'с',e:'е',k:'к',m:'м',h:'н',o:'о',p:'р',t:'т',x:'х',y:'у' })[char] ?? char);

function productImage(item, asset) {
  const image = new Image();
  image.src = item.image.startsWith('https:') ? item.image : asset(item.image);
  image.alt = '';
  image.width = 380;
  image.height = 290;
  image.loading = 'lazy';
  image.decoding = 'async';
  return image;
}
function makeLink(href, title, mode) {
  const link = document.createElement('a');
  link.href = href;
  link.className = 'button ' + mode;
  link.textContent = title;
  return link;
}

export function mountCatalog(asset, base) {
  const PAGE_SIZE = 24;
  const grid = document.querySelector('#catalog-grid');
  const input = document.querySelector('#catalog-search');
  const select = document.querySelector('#catalog-kind');
  const count = document.querySelector('#catalog-count');
  const more = document.querySelector('#catalog-more');
  const empty = document.querySelector('#catalog-empty');
  const dialog = document.querySelector('#product-dialog');
  const content = document.querySelector('#product-content');
  const filters = [...document.querySelectorAll('[data-filter]')];
  let group = '';
  let limit = PAGE_SIZE;
  let match = [];
  let previousFocus;
  let syncingDialog = false;

  function syncURL() {
    const query = new URLSearchParams();
    if (group) query.set('group',group);
    if (select.value) query.set('kind',select.value);
    if (input.value.trim()) query.set('q',input.value.trim());
    if (dialog.open) query.set('model',dialog.dataset.model);
    history.replaceState(null,'',location.pathname + (query.size ? '?' + query : ''));
  }

  function refreshTypes() {
    const previous = select.value;
    const types = [...new Set(sorted.filter((item) => !group || item.group === group).map((item) => item.kind))].sort((a,b) => a.localeCompare(b,'ru'));
    select.replaceChildren(new Option('Все типы',''), ...types.map((kind) => new Option(kind,kind)));
    if (types.includes(previous)) select.value = previous;
    filters.forEach((filter) => filter.setAttribute('aria-pressed',String(filter.dataset.filter === group)));
  }

  function makeCard(item) {
    const button = document.createElement('button');
    button.type = 'button';
    button.className = 'product-card';
    button.dataset.id = item.id;
    const desc = document.createElement('span');
    const category = document.createElement('small');
    category.textContent = item.kind;
    const name = document.createElement('strong');
    name.textContent = item.name;
    desc.append(category,name);
    button.append(productImage(item,asset),desc);
    return button;
  }
  function refresh(reset = true) {
    if (reset) {
      limit = PAGE_SIZE;
      grid.replaceChildren();
    }
    const terms = altNormalize(input.value).trim().split(/\s+/).filter(Boolean);
    match = sorted.filter((item) => {
      const search = altNormalize(item.name + ' ' + item.kind + ' ' + item.id);
      return (!group || item.group === group) && (!select.value || item.kind === select.value) && terms.every((term) => search.includes(term));
    });
    grid.append(...match.slice(grid.childElementCount,limit).map(makeCard));
    count.textContent = 'Позиций в каталоге: ' + match.length;
    empty.hidden = match.length !== 0;
    more.hidden = limit >= match.length;
    syncURL();
  }
  function openProduct(id) {
    const item = byId.get(id);
    if (!item) return;
    previousFocus = document.activeElement;
    const info = modelInformation[id];
    const section = document.createElement('article');
    section.className = 'dialog-product';
    const image = productImage(item,asset);
    image.alt = item.name;
    image.loading = 'eager';
    const main = document.createElement('div');
    const label = document.createElement('p');
    label.className = 'eyebrow';
    label.textContent = item.kind;
    const title = document.createElement('h2');
    title.textContent = item.name;
    main.append(label,title);
    if (info) {
      const description = document.createElement('p');
      description.textContent = info.description;
      main.append(description);
    }
    const actions = document.createElement('div');
    actions.className = 'actions';
    actions.append(
      makeLink(base+'contacts/?model='+encodeURIComponent(item.name)+'#request','Уточнить наличие','primary'),
      makeLink(item.url,'Характеристики и документы','outline'),
    );
    if (info) actions.append(makeLink(base+'?model='+info.model+'#overview','Посмотреть в 3D','plain'));
    main.append(actions);
    section.append(image,main);
    content.replaceChildren(section);
    dialog.dataset.model = id;
    if (!dialog.open) dialog.showModal();
    syncURL();
  }
  function loadURL() {
    const query = new URLSearchParams(location.search);
    const desired = query.get('model');
    group = ['scale','trade','pack'].includes(query.get('group')) ? query.get('group') : '';
    refreshTypes();
    const kind = query.get('kind');
    if ([...select.options].some((option) => option.value === kind)) select.value = kind;
    else select.value = '';
    input.value = query.get('q') ?? '';
    if (desired && byId.has(desired)) openProduct(desired);
    else if (dialog.open) {
      syncingDialog = true;
      dialog.close();
    }
    refresh();
  }
  input.addEventListener('input', () => refresh());
  select.addEventListener('change', () => refresh());
  filters.forEach((filter) => filter.addEventListener('click', () => {
    group = filter.dataset.filter;
    select.value = '';
    refreshTypes();
    refresh();
  }));
  more.addEventListener('click', () => {
    const firstNewCard = grid.childElementCount;
    limit += PAGE_SIZE;
    refresh(false);
    grid.children[firstNewCard]?.focus();
  });
  document.querySelector('#catalog-clear').addEventListener('click', () => {
    group = '';
    input.value = '';
    select.value = '';
    refreshTypes();
    refresh();
    input.focus();
  });
  grid.addEventListener('click', (event) => {
    const card = event.target.closest('[data-id]');
    if (card) openProduct(card.dataset.id);
  });
  dialog.querySelector('.dialog-close').addEventListener('click', () => dialog.close());
  dialog.addEventListener('click', (event) => { if (event.target === dialog) dialog.close(); });
  dialog.addEventListener('close', () => {
    if (!syncingDialog) syncURL();
    syncingDialog = false;
    (previousFocus && previousFocus !== document.body && previousFocus.isConnected ? previousFocus : input).focus();
  });
  window.addEventListener('popstate',loadURL);
  loadURL();
}
