from html import escape
from pathlib import Path
from urllib.parse import quote

ROOT=Path(__file__).resolve().parents[1]
TEL='+74957246508'
EMAIL='info@mechelectron.ru'
SERVICE='mechelectron_oz@mail.ru'
MAP='https://yandex.ru/maps/?text='+quote('Москва, Кировоградский проезд, 3к2')
ROUTE='https://yandex.ru/maps/?mode=routes&rtext=~'+quote('Москва, Кировоградский проезд, 3к2')
VIDEOS='https://cloud.mail.ru/public/DqvM/rNwzDidyd'
FILES='https://cloud.mail.ru/public/4vym/bqCS16Sam'
PAGES={'catalog':'Каталог','about':'О компании','support':'Поддержка','partners':'Партнёрам','contacts':'Контакты'}

def icon(name):
    paths={
      'weight':'<rect x="3" y="5" width="18" height="15" rx="3"/><path d="M8 10a4 4 0 0 1 8 0m-4 0 2-2"/>',
      'pack':'<path d="M4 7 12 3l8 4v10l-8 4-8-4V7Zm0 0 8 4 8-4m-8 4v10m-4-16 8 4"/>',
      'scan':'<path d="M8 4H4v4m12-4h4v4M4 16v4h4m12-4v4h-4M7 9v6m4-6v6m3-6v6m3-6v6"/>',
      'phone':'<path d="M7.5 3.5h-3A1.5 1.5 0 0 0 3 5a16 16 0 0 0 16 16 1.5 1.5 0 0 0 1.5-1.5v-3l-5-2-2 2a12 12 0 0 1-6-6l2-2-2-5Z"/>',
      'mail':'<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3.5 6 8.5 7 8.5-7"/>',
      'pin':'<path d="M20 10c0 5-8 11-8 11s-8-6-8-11a8 8 0 1 1 16 0Z"/><circle cx="12" cy="10" r="2.5"/>',
      'cube':'<path d="m12 3 8 4.5v9L12 21l-8-4.5v-9L12 3Zm0 9 8-4.5M12 12 4 7.5m8 4.5v9"/>',
      'play':'<path d="m9 5 11 7-11 7V5Z" fill="currentColor" stroke="none"/>',
      'check':'<path d="m5 12 4 4L19 6"/>',
      'tool':'<path d="m13 7 4 4 4-4a6 6 0 0 1-7.5 7.5L7 21l-4-4 6.5-6.5A6 6 0 0 1 17 3l-4 4Z"/>',
      'menu':'<path d="M4 8h16M4 16h16"/>',
      'close':'<path d="m6 6 12 12M18 6 6 18"/>',
      'copy':'<rect x="8" y="8" width="12" height="12" rx="2"/><path d="M16 8V6a2 2 0 0 0-2-2H6a2 2 0 0 0-2 2v8a2 2 0 0 0 2 2h2"/>',
    }
    return '<svg aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.65" stroke-linecap="round" stroke-linejoin="round">'+paths[name]+'</svg>'

def logo():
    return '<span class="brand-mark" aria-hidden="true"><svg viewBox="0 0 40 40"><path d="M8 28V12h4.5L20 21l7.5-9H32v16h-5V19.6l-7 8-7-8V28Z" fill="currentColor"/></svg></span><span class="brand-name">МЕХЭЛЕКТРОН<span>–М</span></span>'

def button(href, title, mode='primary', extra=''):
    return f'<a class="button {mode}" href="{escape(href,quote=True)}" {extra}>{title}</a>'

def asset(base,name):
    return base+'assets/'+name

def photo(base,name,alt='',cls='',load='lazy'):
    return f'<img class="{cls}" src="{asset(base,name)}" alt="{alt}" loading="{load}" decoding="async">'

def linkset(base,active):
    return ''.join(f'<a href="{base}{url}/"'+(' aria-current="page"' if active==url else '')+f'>{name}</a>' for url,name in PAGES.items())

def shell(base, active, title, description, body):
    return f'''<!doctype html>
<html lang="ru" data-base="{base}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width,initial-scale=1">
  <meta name="description" content="{description}">
  <meta name="theme-color" content="#f5f7fb">
  <meta property="og:type" content="website">
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{description}">
  <link rel="icon" href="{asset(base,'mark.svg')}" type="image/svg+xml">
  <title>{title}</title>
</head>
<body data-page="{active}">
  <a class="skip" href="#content">К содержанию</a>
  <header class="site-header" id="top">
    <div class="header-inner wrap">
      <a class="brand" href="{base}" aria-label="Мехэлектрон-М, главная">{logo()}</a>
      <nav class="desktop-nav" aria-label="Основное меню">{linkset(base,active)}</nav>
      <a class="header-phone" href="tel:{TEL}" aria-label="Позвонить по номеру +7 (495) 724-65-08">{icon('phone')}<span>+7 (495) 724-65-08</span></a>
      <button class="menu-toggle" type="button" aria-expanded="false" aria-controls="mobile-menu">{icon('menu')}<span>Меню</span></button>
    </div>
    <div class="mobile-menu" id="mobile-menu" hidden>
      <nav class="wrap" aria-label="Меню">{linkset(base,active)}<a class="menu-phone" href="tel:{TEL}">+7 (495) 724-65-08</a></nav>
    </div>
  </header>
  <main id="content">{body}</main>
  <footer class="footer">
    <div class="wrap footer-grid">
      <div><a class="brand" href="{base}" aria-label="Мехэлектрон-М, главная">{logo()}</a><p>Весовое, торговое и упаковочное оборудование</p></div>
      <nav aria-label="Разделы сайта">{linkset(base,active)}<a href="{base}news/">Новости</a></nav>
      <div class="footer-contact"><a href="tel:{TEL}">+7 (495) 724-65-08</a><a href="mailto:{EMAIL}">{EMAIL}</a><span>Москва, Кировоградский проезд, 3, к. 2</span></div>
    </div>
    <div class="wrap footer-bottom"><span>© ООО «Мехэлектрон-М»</span><a href="#top">Наверх ↑</a></div>
  </footer>
  <script type="module" src="{base}app.js"></script>
</body>
</html>
'''

GROUPS=[
    ('scale','Весовое оборудование','От настольных весов до платформенных и крановых.','weight','platform.webp'),
    ('trade','Торгово-складское','Сканеры, принтеры этикеток и денежные ящики.','scan','trade.webp'),
    ('pack','Упаковочное','Запайщики, вакуумные упаковщики и мешкозашивочные машины.','pack','pack.webp'),
]
def directory(base):
    return ''.join(f'''<a href="{base}catalog/?group={key}" class="category category-{key}">
      <div class="category-visual">{photo(base,'covers/'+image)}<span class="category-icon">{icon(symbol)}</span></div>
      <div class="category-body"><h3>{name}</h3><p>{desc}</p><span class="text-link">Смотреть оборудование</span></div>
    </a>''' for key,name,desc,symbol,image in GROUPS)

def home(base):
    return f'''
<section class="hero">
  <div class="wrap hero-grid">
    <div class="hero-copy" data-enter>
      <p class="eyebrow"><span></span> Мехэлектрон-М</p>
      <h1>Весы для бизнеса</h1>
      <p class="hero-lead">Электронные весы, торговое и упаковочное оборудование для магазинов, складов и производства.</p>
      <div class="actions equal-actions">{button('catalog/','Смотреть каталог')}{button('#overview',icon('cube')+' Открыть 3D-обзор','outline-light','data-open-viewer')}</div>
    </div>
    <figure class="hero-art">
      <div class="hero-artwork">
        <div class="orbit orbit-one"></div><div class="orbit orbit-two"></div><div class="orbit orbit-three"></div>
        <div class="hero-halo"></div>
        <img class="hero-product" src="{asset(base,'models/crane.webp')}" width="1000" height="1000" alt="Крановые весы ВКМ-X с индикатором и грузовым крюком" fetchpriority="high">
      </div>
      <figcaption class="hero-art-label"><strong>ВКМ-X</strong><span>Крановые весы</span></figcaption>
    </figure>
    <div class="hero-foot"><span>Российская компания с 2008 года</span><a href="contacts/">Подбор оборудования</a></div>
  </div>
</section>
<section class="section wrap" id="directions">
  <div class="section-head"><div><p class="eyebrow">Каталог</p><h2>Оборудование под вашу задачу</h2></div>{button('catalog/','Весь каталог','outline')}</div>
  <div class="category-grid">{directory(base)}</div>
</section>
<section class="overview" id="overview">
  <div class="wrap overview-grid">
    <div class="overview-copy"><p class="eyebrow">Обзор оборудования</p><h2>Рассмотрите в 3D</h2>
      <div class="model-picker" role="group" aria-label="Выбор оборудования">
        <button type="button" data-model="crane" aria-pressed="true"><strong>ВКМ-X</strong><span>Крановые весы</span></button>
        <button type="button" data-model="platform" aria-pressed="false"><strong>ВЭТ-1-2С</strong><span>Платформенные весы</span></button>
        <button type="button" data-model="retail" aria-pressed="false"><strong>ВР4900-14</strong><span>Торговые весы</span></button>
      </div>
      <a class="text-link" id="model-details" href="catalog/?model=vkm-10">Подробнее о модели</a>
    </div>
    <div class="stage" id="model-stage">
      <img id="model-poster" src="{asset(base,'models/crane.webp')}" alt="Крановые весы ВКМ-X" loading="lazy" decoding="async">
      <div id="model-canvas" hidden></div>
      <button id="activate-model" type="button" class="button primary">{icon('cube')} Включить вращение</button>
      <div class="model-controls" id="model-controls" hidden role="group" aria-label="Управление 3D-моделью">
        <button type="button" data-camera="left" aria-label="Повернуть влево">←</button><button type="button" data-camera="right" aria-label="Повернуть вправо">→</button><button type="button" data-camera="zoomIn" aria-label="Приблизить">+</button><button type="button" data-camera="zoomOut" aria-label="Отдалить">−</button><button type="button" data-camera="reset" aria-label="Вернуть исходный вид">↺</button>
      </div>
      <p class="model-status" id="model-status" role="status"></p>
    </div>
  </div>
</section>
<section class="section company wrap" id="company">
  <div class="company-main"><p class="eyebrow">О компании</p><h2>На рынке весового оборудования с 2008 года</h2>
    <p>Поставляем электронные весы для торговли, общепита и промышленности. Помогаем подобрать модель, найти запчасти и обратиться в сервис.</p>
    {button('about/','О компании','outline')}
  </div>
  <div class="company-aside">
    <div>{icon('weight')}<strong>От фасовки до склада</strong><span>Торговые, товарные, платформенные и крановые весы.</span></div>
    <div>{icon('tool')}<strong>Гарантия и ремонт</strong><span>Консультации по эксплуатации, ремонту и запчастям.</span></div>
  </div>
</section>
<section class="wrap video-section">
  <div class="video-body"><p class="eyebrow">Видео</p><h2>Крановые весы в работе</h2><p>Посмотрите на корпус, дисплей и грузовой крюк вблизи.</p>{button('support/#videos','Все видео','outline-light')}</div>
  <div class="video-frame"><video controls playsinline preload="none" poster="{asset(base,'crane-video.webp')}" aria-label="Видео крановых весов"><source src="{asset(base,'crane-video.mp4')}" type="video/mp4"><a href="{VIDEOS}">Открыть видео</a></video></div>
</section>
{contact_cta(base)}
'''

def contact_cta(base):
    return f'''<section class="section wrap"><div class="contact-cta"><div><h2>Нужна помощь с выбором?</h2><p>Расскажите, что взвешиваете и где будет работать оборудование.</p></div><div class="actions">{button(base+'contacts/','Связаться с нами')}{button('tel:'+TEL,'Позвонить','outline-light')}</div></div></section>'''

def intro(name, copy, label=None):
    return f'<section class="page-intro"><div class="wrap">{f"<p class=eyebrow>{label}</p>" if label else ""}<h1>{name}</h1><p>{copy}</p></div></section>'

def catalog(base):
    return f'''
{intro('Каталог оборудования','Весы для торговли и производства, оборудование для маркировки и упаковки.')}
<section class="wrap catalog section">
  <div class="catalog-toolbar">
    <label class="search-label">Поиск по каталогу<input id="catalog-search" type="search" placeholder="Например, ВКМ-X или запайщик" autocomplete="off"></label>
    <label class="select-label">Тип оборудования<select id="catalog-kind"><option value="">Все типы</option></select></label>
  </div>
  <div class="filters" role="group" aria-label="Разделы каталога">
    <button type="button" data-filter="" aria-pressed="true">Весь каталог</button><button type="button" data-filter="scale" aria-pressed="false">Весы</button><button type="button" data-filter="trade" aria-pressed="false">Торговое</button><button type="button" data-filter="pack" aria-pressed="false">Упаковочное</button>
  </div>
  <p id="catalog-count" class="muted" role="status"></p>
  <div id="catalog-grid" class="product-grid"></div>
  <div id="catalog-empty" class="panel empty" hidden><h2>Ничего не нашли</h2><p>Попробуйте другое название или снимите фильтры.</p><button class="button outline" id="catalog-clear" type="button">Сбросить фильтры</button></div>
  <button class="button outline more" type="button" id="catalog-more" hidden>Показать ещё</button>
  <noscript><a href="https://mechelectron.ru/catalog/">Открыть каталог оборудования</a></noscript>
</section>
<dialog id="product-dialog" class="product-dialog" aria-label="Карточка оборудования"><div class="dialog-frame"><button class="dialog-close" type="button" aria-label="Закрыть карточку">{icon('close')}</button><div id="product-content"></div></div></dialog>
{contact_cta(base)}
'''

def product(base):
    return f'''
<div class="wrap product-page" id="product-page">
  <nav class="breadcrumbs" aria-label="Хлебные крошки"><a href="{base}catalog/">Каталог</a><a id="product-category" href="{base}catalog/" hidden></a></nav>
  <div id="product-detail"></div>
  <noscript><p>Откройте модель в <a href="https://mechelectron.ru/catalog/">каталоге производителя</a>.</p></noscript>
</div>
'''

def about(base):
    return f'''
{intro('О компании','«Мехэлектрон-М» поставляет электронные весы, торговое и упаковочное оборудование.')}
<section class="section wrap story">
  <div><p class="eyebrow">История</p><div class="year">2008</div><h2>Год основания</h2></div>
  <div><p>Компанию основал Борис Иванович Гальцов, кандидат технических наук. К тому времени у него было 30 лет опыта в разработке и производстве отечественных электронных весов.</p>
  <p>В каталоге есть оборудование для небольших магазинов, предприятий общепита, складов и промышленных площадок. На продукцию предоставляется гарантия. По вопросам ремонта и запчастей можно обратиться в сервис.</p>{button(base+'support/','Сервис и поддержка','outline')}</div>
</section>
<section class="section wrap"><div class="section-head"><h2>Что поставляем</h2></div><div class="category-grid">{directory(base)}</div></section>
{contact_cta(base)}
'''

def support(base):
    return f'''
{intro('Поддержка','Ремонт, запчасти и материалы по оборудованию.')}
<section class="section wrap support-grid">
  <article class="panel"><div class="section-icon">{icon('tool')}</div><h2>Ремонт и запчасти</h2><p>Сообщите модель, серийный номер и опишите неисправность. При необходимости приложите фото шильдика или видео.</p><a class="contact-value" href="tel:+79030079734">+7 (903) 007-97-34</a><a class="text-link" href="mailto:{SERVICE}">{SERVICE}</a></article>
  <article class="panel"><div class="section-icon">{icon('check')}</div><h2>Документы</h2><p>Паспорта и характеристики доступны в карточках оборудования. Фото и другие материалы собраны отдельно.</p><div class="actions">{button(base+'catalog/','Найти модель')}{button(FILES,'Материалы','outline')}</div></article>
</section>
<section class="wrap video-section" id="videos"><div class="video-body"><p class="eyebrow">Видео</p><h2>Обзоры весов</h2><p>Видео крановых, торговых и настольных весов.</p>{button(VIDEOS,'Открыть все видео','outline-light')}</div><div class="video-frame"><video controls playsinline preload="none" poster="{asset(base,'crane-video.webp')}" aria-label="Видео крановых весов"><source src="{asset(base,'crane-video.mp4')}" type="video/mp4"></video></div></section>
<section class="section wrap faq"><h2>Частые вопросы</h2>
  <details><summary>Что указать при обращении в сервис?</summary><p>Укажите модель и серийный номер, опишите проблему и оставьте телефон для связи. Если есть сообщение об ошибке, добавьте его текст или фото.</p></details>
  <details><summary>Где найти характеристики и документы?</summary><p>Найдите модель в <a href="{base}catalog/">каталоге</a>. Ссылка «Характеристики и документы» ведёт на страницу производителя.</p></details>
  <details><summary>Как узнать условия гарантии?</summary><p>Проверьте паспорт оборудования или обратитесь в сервис по номеру <a href="tel:+79030079734">+7 (903) 007-97-34</a>.</p></details>
</section>
'''

def partners(base):
    return f'''
{intro('Партнёрам','Оборудование для дилеров и компаний, которые комплектуют магазины, склады и производства.')}
<section class="section wrap support-grid">
 <article class="panel"><div class="section-icon">{icon('pack')}</div><h2>Запросить условия поставки</h2><p>Укажите компанию, город, интересующие модели и объём закупки. По этим данным можно обсудить ассортимент и условия.</p>{button(base+'contacts/?topic=partner','Связаться по партнёрству')}</article>
 <article class="panel"><div class="section-icon">{icon('check')}</div><h2>Материалы для каталога</h2><p>Фотографии и материалы по весам, сканерам, принтерам, денежным ящикам и упаковочному оборудованию.</p>{button(FILES,'Открыть материалы','outline')}</article>
</section>
<section class="section wrap"><div class="section-head"><h2>Направления поставок</h2></div><div class="category-grid">{directory(base)}</div></section>
'''

def contacts(base):
    numbers=['+7 (903) 687-17-58','+7 (905) 714-53-61','+7 (968) 055-09-19','+7 (903) 505-58-33']
    extra=''.join(f'<a href="tel:+{"".join(c for c in n if c.isdigit())}">{n}</a>' for n in numbers)
    return f'''
{intro('Контакты','Подбор оборудования, поставки и сервис.')}
<section class="section wrap contacts-grid">
 <div class="contact-list">
  <article class="panel contact-panel"><div class="section-icon">{icon('phone')}</div><div><h2>Подбор и поставка</h2><a class="contact-value" href="tel:{TEL}">+7 (495) 724-65-08</a><div class="copy-row"><a href="mailto:{EMAIL}">{EMAIL}</a><button type="button" class="icon-button" data-copy="{EMAIL}" aria-label="Скопировать почту отдела продаж">{icon('copy')}</button></div><details><summary>Дополнительные телефоны</summary><div class="extra-phones">{extra}</div></details></div></article>
  <article class="panel contact-panel"><div class="section-icon">{icon('tool')}</div><div><h2>Ремонт и запчасти</h2><a class="contact-value" href="tel:+79030079734">+7 (903) 007-97-34</a><div class="copy-row"><a href="mailto:{SERVICE}">{SERVICE}</a><button type="button" class="icon-button" data-copy="{SERVICE}" aria-label="Скопировать почту сервиса">{icon('copy')}</button></div></div></article>
  <article class="panel contact-panel"><div class="section-icon">{icon('pin')}</div><div><h2>Офис в Москве</h2><address>Кировоградский проезд, дом 3, корпус 2</address><p>Пн–пт, 09:00–18:30</p><div class="actions">{button(ROUTE,'Построить маршрут','outline')}{button(MAP,'На карте','plain')}</div></div></article>
 </div>
 <div class="panel form-panel" id="request">
  <h2>Написать нам</h2><p>Выберите тему и опишите задачу. Письмо откроется в вашей почте.</p>
  <form id="contact-form">
   <label>Тема<select name="topic" required><option value="sales">Подбор и поставка оборудования</option><option value="service">Ремонт и запчасти</option><option value="partner">Партнёрство</option></select></label>
   <div class="form-pair"><label>Имя<input name="name" autocomplete="name" maxlength="80" required></label><label>Ваш email<input name="email" type="email" autocomplete="email" maxlength="120" required></label></div>
   <label>Сообщение<textarea name="message" rows="5" maxlength="1500" placeholder="Модель или задача, для которой нужно оборудование" required></textarea></label>
   <button type="submit" class="button primary">{icon('mail')} Подготовить письмо</button>
   <div id="contact-result" class="contact-result" hidden><p>Письмо готово.</p><a id="open-email" class="text-link" href="mailto:{EMAIL}">Открыть почту</a><button id="copy-message" type="button" class="button outline">Скопировать текст</button></div>
  </form>
 </div>
 <p class="toast" id="toast" role="status" hidden></p>
</section>
'''

def news(base):
    articles=[
      ('24 ноября 2026','Весовые терминалы с интерфейсом RS232','novie_postupleniya_24112026'),
      ('13 октября 2026','Крановые весы ВКМ-X на 15 тонн','novie_postupleniya_13102026'),
      ('19 сентября 2026','Крановые весы ВКМ-IX на 15 тонн','novie_postupleniya_16092026'),
    ]
    rows=''.join(f'<article class="panel"><p class="eyebrow">{date}</p><h2>{title}</h2><a class="text-link" href="https://mechelectron.ru/news/{slug}/">Подробнее</a></article>' for date,title,slug in articles)
    return intro('Новости','Новые модели и поступления оборудования.')+f'<section class="section wrap support-grid">{rows}</section>'

pages={'home':('Мехэлектрон-М — весы и оборудование для бизнеса','Электронные весы, торговое и упаковочное оборудование. Мехэлектрон-М, Москва.',home),
       'news':('Новости — Мехэлектрон-М','Новые модели и поступления оборудования.',news),
       'product':('Карточка оборудования — Мехэлектрон-М','Характеристики и наличие оборудования.',product),
       'catalog':('Каталог оборудования — Мехэлектрон-М','Каталог весов, торгового, складского и упаковочного оборудования.',catalog),
       'about':('О компании — Мехэлектрон-М','История и направления работы компании Мехэлектрон-М.',about),
       'support':('Поддержка и ремонт — Мехэлектрон-М','Ремонт, запчасти, документация и видеообзоры оборудования.',support),
       'partners':('Партнёрам — Мехэлектрон-М','Поставки, сотрудничество и материалы для дилеров.',partners),
       'contacts':('Контакты — Мехэлектрон-М','Телефоны отдела продаж и сервиса, электронная почта и офис в Москве.',contacts)}
for slug,(title,description,render) in pages.items():
    base = './' if slug=='home' else '../'
    path=ROOT/'index.html' if slug=='home' else ROOT/slug/'index.html'
    path.parent.mkdir(exist_ok=True)
    path.write_text(shell(base,slug,title,description,render(base)),encoding='utf-8')
