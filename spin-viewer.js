export function createSpinViewer(container) {
  const canvas = document.createElement('canvas');
  canvas.style.touchAction = 'pan-y';
  const context = canvas.getContext('2d');
  if (!context) throw new Error('Canvas unavailable');
  container.append(canvas);

  const frameCount = 12;
  const frameSize = 420;
  const cache = new Map();
  let activeImage;
  let request = 0;
  let angle = 0;
  let zoom = 1;
  let pointer;

  function draw() {
    context.clearRect(0,0,canvas.width,canvas.height);
    if (!activeImage) return;
    const frame = ((Math.round(angle) % frameCount) + frameCount) % frameCount;
    const size = Math.min(canvas.width,canvas.height) * zoom;
    const left = (canvas.width - size) / 2;
    const top = (canvas.height - size) / 2;
    context.drawImage(activeImage, frame % 4 * frameSize, Math.floor(frame / 4) * frameSize,
      frameSize, frameSize, left, top, size, size);
  }
  function resize() {
    if (!container.clientWidth || !container.clientHeight) return;
    const ratio = Math.min(devicePixelRatio || 1, 1.65);
    canvas.width = container.clientWidth * ratio;
    canvas.height = container.clientHeight * ratio;
    draw();
  }
  new ResizeObserver(resize).observe(container);

  async function load(url) {
    const id = ++request;
    const atlas = new URL(url);
    atlas.pathname = atlas.pathname.replace(/\.glb$/, '-spin.webp');
    const path = atlas.href;
    if (!cache.has(path)) {
      const image = new Image();
      image.src = path;
      cache.set(path,image.decode().then(() => image).catch((error) => {
        cache.delete(path);
        throw error;
      }));
    }
    const image = await cache.get(path);
    if (id !== request) return false;
    activeImage = image;
    angle = 0;
    zoom = 1;
    draw();
    return true;
  }
  function move(direction) {
    if (direction === 'reset') { angle = 0; zoom = 1; }
    if (direction === 'left') angle -= 1;
    if (direction === 'right') angle += 1;
    if (direction === 'zoomIn') zoom = Math.min(1.75,zoom * 1.2);
    if (direction === 'zoomOut') zoom = Math.max(.65,zoom / 1.2);
    draw();
  }

  canvas.addEventListener('pointerdown', (event) => {
    if (!event.isPrimary || event.button !== 0) return;
    pointer = { id: event.pointerId, x: event.clientX, angle };
    canvas.setPointerCapture(event.pointerId);
  });
  canvas.addEventListener('pointermove', (event) => {
    if (pointer?.id !== event.pointerId) return;
    angle = pointer.angle + (event.clientX - pointer.x) * frameCount / Math.max(200,canvas.clientWidth);
    draw();
  });
  ['pointerup','pointercancel','lostpointercapture'].forEach((name) => {
    canvas.addEventListener(name, () => { pointer = undefined; });
  });
  return { load, resize, move };
}
