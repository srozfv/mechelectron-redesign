import * as THREE from 'three';
import { OrbitControls } from 'three/addons/controls/OrbitControls.js';
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';
import { RoomEnvironment } from 'three/addons/environments/RoomEnvironment.js';

export function createViewer(container) {
  const renderer = new THREE.WebGLRenderer({ alpha: true, antialias: true, powerPreference: 'low-power' });
  renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 1.65));
  renderer.toneMapping = THREE.ACESFilmicToneMapping;
  renderer.toneMappingExposure = 1.22;
  const scene = new THREE.Scene();
  const camera = new THREE.PerspectiveCamera(33, 1, .05, 100);
  const room = new RoomEnvironment();
  const pmrem = new THREE.PMREMGenerator(renderer);
  scene.environment = pmrem.fromScene(room, .04).texture;
  room.dispose();
  pmrem.dispose();

  const key = new THREE.DirectionalLight(0xffe6d3, 2.4);
  key.position.set(1,4,4);
  const fill = new THREE.DirectionalLight(0x9bc4ff, 1.7);
  fill.position.set(-4,1.5,-1);
  scene.add(key,fill);

  container.append(renderer.domElement);
  const controls = new OrbitControls(camera, renderer.domElement);
  controls.enablePan = false;
  controls.enableZoom = true;
  controls.minPolarAngle = .19;
  controls.maxPolarAngle = Math.PI - .19;
  controls.minDistance = 2.7;
  controls.maxDistance = 13;
  controls.rotateSpeed = .62;
  controls.zoomSpeed = .7;

  let current;
  let loadId = 0;
  const loader = new GLTFLoader();
  const cache = new Map();
  const render = () => renderer.render(scene, camera);
  controls.addEventListener('change',render);
  // Preserve page scrolling for wheel input and one-finger vertical swipes.
  renderer.domElement.addEventListener('wheel', (event) => {
    if (!event.ctrlKey && !event.metaKey) event.stopImmediatePropagation();
  }, {capture: true, passive: true});
  renderer.domElement.style.touchAction = 'pan-y';
  const restore = new THREE.Vector3();

  function resize() {
    const width = container.clientWidth;
    const height = container.clientHeight;
    if (!width || !height) return;
    renderer.setSize(width,height,false);
    camera.aspect = width / height;
    camera.updateProjectionMatrix();
    render();
  }
  new ResizeObserver(resize).observe(container);

  async function load(url, startView) {
    const id = ++loadId;
    if (!cache.has(url)) {
      cache.set(url,loader.loadAsync(url).catch((error) => {
        cache.delete(url);
        throw error;
      }));
    }
    const { scene: model } = await cache.get(url);
    if (id !== loadId) return false;
    if (current) scene.remove(current);
    current = model;
    const bounds = new THREE.Box3().setFromObject(current);
    const center = bounds.getCenter(new THREE.Vector3());
    // Each asset keeps its original mesh scale. Recenter the orbit on its bounds.
    controls.target.copy(center);
    restore.fromArray(startView).add(center);
    camera.position.copy(restore);
    scene.add(current);
    controls.update();
    render();
    return true;
  }

  function move(direction) {
    if (!current) return;
    if (direction === 'reset') {
      camera.position.copy(restore);
    } else {
      const offset = camera.position.clone().sub(controls.target);
      const orbit = new THREE.Spherical().setFromVector3(offset);
      if (direction === 'left') orbit.theta -= .34;
      if (direction === 'right') orbit.theta += .34;
      if (direction === 'zoomIn') orbit.radius /= 1.18;
      if (direction === 'zoomOut') orbit.radius *= 1.18;
      orbit.radius = THREE.MathUtils.clamp(orbit.radius, controls.minDistance, controls.maxDistance);
      camera.position.copy(controls.target).add(offset.setFromSpherical(orbit));
    }
    controls.update();
    render();
  }
  return { load, resize, move };
}
