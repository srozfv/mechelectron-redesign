import items from './catalog-data.json';

export const products = new Map(items.map((item) => [item.id, item]));

const modelInformation = {
  'vkm-10': { model: 'crane', description: 'Крановые электронные весы для взвешивания подвешенных грузов.' },
  'vet-1-2c': { model: 'platform', description: 'Напольные весы со стальной платформой и выносным светодиодным индикатором. Работают от сети и аккумулятора.' },
  'vr4900-14': { model: 'retail', description: 'Торговые весы с дисплеями массы, цены и стоимости.' },
};
const salesEmail = 'info@mechelectron.ru';
const salesPhone = '+74957246508';

export function productImage(item, asset) {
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

function availability(item, trigger) {
  const panel = document.createElement('section');
  panel.className = 'availability';
  panel.id = 'product-availability';
  panel.hidden = true;
  panel.innerHTML = `
    <h3 id="availability-title" tabindex="-1">Запрос наличия</h3>
    <p>Уточните наличие и срок поставки у отдела продаж.</p>
    <div class="availability-fields">
      <label>Количество <input type="number" inputmode="numeric" min="1" step="1" placeholder="Например, 2"></label>
      <label>Комментарий <input type="text" maxlength="300" placeholder="Например, город доставки"></label>
    </div>
  `;
  panel.setAttribute('aria-labelledby','availability-title');
  const heading = panel.querySelector('h3');
  const [quantity, comment] = panel.querySelectorAll('input');
  const actions = document.createElement('div');
  actions.className = 'availability-actions equal-actions';
  const email = makeLink('mailto:' + salesEmail,'Открыть письмо','primary');
  actions.append(email,makeLink('tel:' + salesPhone,'Позвонить','outline'));
  panel.append(actions);

  function syncEmail() {
    const subject = 'Наличие: ' + item.name;
    const message = ['Здравствуйте! Подскажите, пожалуйста, наличие и срок поставки.',
      '', 'Модель: ' + item.name];
    if (quantity.value && quantity.validity.valid) message.push('Количество: ' + quantity.value);
    if (comment.value.trim()) message.push('Комментарий: ' + comment.value.trim());
    email.href = 'mailto:' + salesEmail + '?subject=' + encodeURIComponent(subject) +
      '&body=' + encodeURIComponent(message.join('\r\n'));
  }
  syncEmail();
  panel.addEventListener('input',syncEmail);
  email.addEventListener('click', (event) => {
    if (!quantity.reportValidity()) event.preventDefault();
  });
  trigger.setAttribute('aria-controls',panel.id);
  trigger.setAttribute('aria-expanded','false');
  trigger.addEventListener('click', () => {
    const open = panel.hidden;
    panel.hidden = !open;
    trigger.setAttribute('aria-expanded',String(open));
    if (open) {
      heading.focus({preventScroll:true});
      panel.scrollIntoView({block:'nearest'});
    }
  });
  return panel;
}

export function renderProduct(item, asset, base, full = false) {
  const info = modelInformation[item.id];
  const section = document.createElement('article');
  section.className = full ? 'product-detail' : 'dialog-product';
  const image = productImage(item,asset);
  image.alt = item.name;
  image.loading = 'eager';

  const main = document.createElement('div');
  main.className = 'product-summary';
  const label = document.createElement('p');
  label.className = 'eyebrow';
  label.textContent = item.kind;
  const title = document.createElement(full ? 'h1' : 'h2');
  title.textContent = item.name;
  main.append(label,title);
  if (info) {
    const description = document.createElement('p');
    description.textContent = info.description;
    main.append(description);
  }

  const actions = document.createElement('div');
  actions.className = 'product-actions equal-actions';
  const request = document.createElement('button');
  request.type = 'button';
  request.className = 'button primary';
  request.textContent = 'Уточнить наличие';
  actions.append(request);
  actions.append(full
    ? makeLink(item.url,'Документы производителя','outline')
    : makeLink(base+'product/?model='+encodeURIComponent(item.id),'Характеристики и документы','outline'));
  if (info) actions.append(makeLink(base+'?model='+info.model+'#overview','Посмотреть в 3D','outline'));
  main.append(actions,availability(item,request));
  section.append(image,main);
  return section;
}

export function mountProduct(asset, base) {
  const id = new URLSearchParams(location.search).get('model');
  const item = products.get(id);
  const target = document.querySelector('#product-detail');
  if (!item) {
    const heading = document.createElement('h1');
    heading.textContent = 'Модель не найдена';
    heading.className = 'missing-product';
    target.append(heading,makeLink(base+'catalog/','К каталогу','primary'));
    return;
  }
  document.title = item.name + ' — Мехэлектрон-М';
  const category = document.querySelector('#product-category');
  category.href = base+'catalog/?group='+encodeURIComponent(item.group)+'&kind='+encodeURIComponent(item.kind);
  category.textContent = item.kind;
  category.hidden = false;
  target.append(renderProduct(item,asset,base,true));

  import('./product-details.json').then(({ default: details }) => {
    if (!Object.hasOwn(details,id)) return;
    const section = document.createElement('section');
    section.className = 'product-specs';
    const title = document.createElement('h2');
    title.textContent = 'Характеристики';
    const specs = document.createElement('dl');
    for (const [label, value] of Object.entries(details[id])) {
      const row = document.createElement('div');
      const term = document.createElement('dt');
      const desc = document.createElement('dd');
      term.textContent = label;
      desc.textContent = value;
      row.append(term,desc);
      specs.append(row);
    }
    section.append(title,specs);
    target.append(section);
  });
}
