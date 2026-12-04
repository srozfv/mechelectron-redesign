const models = {
  crane: { name: 'Весы крановые ВКМ-X', id: 'vkm-10', camera: [-3.2,1.2,7.4] },
  platform: { name: 'Платформенные весы ВЭТ-1-2С', id: 'vet-1-2c', camera: [3.7,3.8,5.2] },
  retail: { name: 'Торговые весы ВР4900-14', id: 'vr4900-14', camera: [3.2,3.3,5.1] },
};

export function mountOverview(asset) {
  const panel = document.querySelector('#model-stage');
  const poster = document.querySelector('#model-poster');
  const host = document.querySelector('#model-canvas');
  const controls = document.querySelector('#model-controls');
  const activate = document.querySelector('#activate-model');
  const status = document.querySelector('#model-status');
  const details = document.querySelector('#model-details');
  const buttons = [...document.querySelectorAll('[data-model]')];
  let model = 'crane';
  let viewer;
  let currentRequest = 0;
  let interactive = false;
  let pending = false;

  function modelAsset(key, extension) {
    const revision = key === 'crane' ? '?v=vkm-x-original' : '';
    return asset('assets/models/' + key + extension + revision);
  }

  async function showModel() {
    const request = ++currentRequest;
    const selection = model;
    panel.classList.remove('is-interactive');
    host.hidden = true;
    controls.hidden = true;
    status.textContent = 'Загружаем модель…';

    try {
      const loaded = await viewer.load(modelAsset(selection,'.glb'), models[selection].camera);
      if (request !== currentRequest || !loaded) return;
      host.hidden = false;
      panel.classList.add('is-interactive');
      controls.hidden = false;
      status.textContent = '';
      viewer.resize();
    } catch {
      if (request !== currentRequest) return;
      status.textContent = 'Модель не загрузилась. Попробуйте ещё раз.';
      interactive = false;
      activate.hidden = false;
    }
  }

  function select(key) {
    if (!Object.hasOwn(models,key) || model === key) return;
    model = key;
    buttons.forEach((button) => button.setAttribute('aria-pressed', String(button.dataset.model === model)));
    poster.src = modelAsset(model,'.webp');
    poster.alt = models[model].name;
    details.href = 'catalog/?model=' + models[model].id;
    if (interactive) showModel();
    else if (!pending) status.textContent = '';
  }
  buttons.forEach((button) => button.addEventListener('click', () => select(button.dataset.model)));

  async function start() {
    if (interactive || pending) return;
    pending = true;
    activate.disabled = true;
    status.textContent = 'Загружаем 3D-обзор…';
    try {
      if (!viewer) {
        const probe = document.createElement('canvas');
        if (probe.getContext('webgl2')) {
          probe.getContext('webgl2').getExtension('WEBGL_lose_context')?.loseContext();
          try {
            const { createViewer } = await import('./viewer.js');
            viewer = createViewer(host);
          } catch {
            host.replaceChildren();
          }
        }
        if (!viewer) {
          const { createSpinViewer } = await import('./spin-viewer.js');
          viewer = createSpinViewer(host);
        }
      }
      interactive = true;
      activate.hidden = true;
      await showModel();
    } catch {
      status.textContent = '3D-просмотр недоступен на этом устройстве.';
    } finally {
      activate.disabled = false;
      pending = false;
    }
  }
  activate.addEventListener('click', start);
  document.querySelector('[data-open-viewer]').addEventListener('click', start);
  controls.addEventListener('click', (event) => {
    const button = event.target.closest('[data-camera]');
    if (button) viewer?.move(button.dataset.camera);
  });
  const selected = new URLSearchParams(location.search).get('model');
  if (selected) select(selected);
}
