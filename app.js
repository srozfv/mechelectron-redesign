import '@fontsource-variable/manrope';
import './style.css';

const menuToggle = document.querySelector('.menu-toggle');
const mobileMenu = document.querySelector('.mobile-menu');
const menuBreakpoint = matchMedia('(max-width: 860px)');

function setMenu(open) {
  mobileMenu.hidden = !open;
  menuToggle.setAttribute('aria-expanded', String(open));
  menuToggle.lastElementChild.textContent = open ? 'Закрыть' : 'Меню';
}
menuToggle.addEventListener('click', () => setMenu(mobileMenu.hidden));
document.addEventListener('keydown', (event) => {
  if (event.key === 'Escape' && !mobileMenu.hidden) {
    setMenu(false);
    menuToggle.focus();
  }
});
menuBreakpoint.addEventListener('change', () => setMenu(false));

const base = document.documentElement.dataset.base;
const asset = (path) => new URL(base + path, location.href).href;
const page = document.body.dataset.page;

if (page === 'home') {
  import('./overview.js').then(({ mountOverview }) => mountOverview(asset));
}
if (page === 'catalog') {
  import('./catalog.js').then(({ mountCatalog }) => mountCatalog(asset, base));
}
if (page === 'product') {
  import('./product.js').then(({ mountProduct }) => mountProduct(asset, base));
}
if (page === 'contacts') {
  const toast = document.querySelector('#toast');
  const contactForm = document.querySelector('#contact-form');
  const result = document.querySelector('#contact-result');
  const openEmail = document.querySelector('#open-email');
  const copyMessage = document.querySelector('#copy-message');
  const query = new URLSearchParams(location.search);
  const topics = {
    sales: { email: 'info@mechelectron.ru', title: 'Подбор и поставка оборудования' },
    service: { email: 'mechelectron_oz@mail.ru', title: 'Ремонт и запчасти' },
    partner: { email: 'info@mechelectron.ru', title: 'Партнёрство' },
  };
  if (Object.hasOwn(topics, query.get('topic'))) contactForm.elements.topic.value = query.get('topic');
  const model = query.get('model');
  if (model) contactForm.elements.message.value = 'Интересует модель: ' + model.slice(0, 100) + '\n';
  let toastTimer;
  let messageText = '';

  function announce(message) {
    clearTimeout(toastTimer);
    toast.textContent = message;
    toast.hidden = false;
    toastTimer = setTimeout(() => { toast.hidden = true; }, 2500);
  }
  async function copy(text) {
    try {
      await navigator.clipboard.writeText(text);
      announce('Скопировано');
    } catch {
      announce('Не удалось скопировать. Выделите текст вручную.');
    }
  }
  document.querySelectorAll('[data-copy]').forEach((button) => {
    button.addEventListener('click', () => copy(button.dataset.copy));
  });
  contactForm.addEventListener('input', () => { result.hidden = true; });
  contactForm.addEventListener('submit', (event) => {
    event.preventDefault();
    const data = new FormData(contactForm);
    const { email, title } = topics[data.get('topic')];
    messageText = [data.get('message').trim(), '', 'Имя: ' + data.get('name').trim(), 'Email: ' + data.get('email')].join('\r\n');
    openEmail.href = 'mailto:' + email + '?subject=' + encodeURIComponent(title) + '&body=' + encodeURIComponent(messageText);
    result.hidden = false;
    openEmail.focus();
  });
  copyMessage.addEventListener('click', () => copy(messageText));
}
