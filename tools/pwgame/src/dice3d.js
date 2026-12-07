// Photo Walk Game: 3D dice stage (three.js + cannon-es). Built to /js/pwgame/dice3d.min.js by tools/pwgame.
//
// How a "fair but predetermined" throw works: the SERVER decides the number. We then run the full physics
// throw instantly (off screen), record every frame, and see which face ended on top. A fixed rotation is
// applied to the die's skin so the server's number is the face that lands up. The motion is real physics,
// played back exactly, so the die tumbles, bounces off the walls, and settles naturally on the right number.
import * as THREE from 'three';
import { RoundedBoxGeometry } from 'three/examples/jsm/geometries/RoundedBoxGeometry.js';
import { RoomEnvironment } from 'three/examples/jsm/environments/RoomEnvironment.js';
import * as CANNON from 'cannon-es';

// BoxGeometry material order is +x, -x, +y, -y, +z, -z. Opposite faces add to 7, like a real die.
const FACE_VALUES = [3, 4, 1, 6, 2, 5];
const FACE_NORMALS = [
  new THREE.Vector3(1, 0, 0), new THREE.Vector3(-1, 0, 0),
  new THREE.Vector3(0, 1, 0), new THREE.Vector3(0, -1, 0),
  new THREE.Vector3(0, 0, 1), new THREE.Vector3(0, 0, -1),
];
const PIPS = {
  1: [[.5, .5]],
  2: [[.27, .27], [.73, .73]],
  3: [[.27, .27], [.5, .5], [.73, .73]],
  4: [[.27, .27], [.73, .27], [.27, .73], [.73, .73]],
  5: [[.27, .27], [.73, .27], [.5, .5], [.27, .73], [.73, .73]],
  6: [[.28, .25], [.72, .25], [.28, .5], [.72, .5], [.28, .75], [.72, .75]],
};
const STEP = 1 / 60;

export function webglOK() {
  try { const c = document.createElement('canvas'); return !!(c.getContext('webgl2') || c.getContext('webgl')); }
  catch (e) { return false; }
}

function shade(hex, amt) {
  const c = new THREE.Color(hex); const hsl = {}; c.getHSL(hsl);
  c.setHSL(hsl.h, hsl.s, Math.max(0, Math.min(1, hsl.l + amt))); return '#' + c.getHexString();
}

// One face texture: resin color with a soft center glow, and pips drawn as carved dimples.
function faceCanvas(value, body, pip, S) {
  const cv = document.createElement('canvas'); cv.width = cv.height = S; const x = cv.getContext('2d');
  const g = x.createRadialGradient(S * .42, S * .38, S * .05, S * .5, S * .5, S * .75);
  g.addColorStop(0, shade(body, .07)); g.addColorStop(1, shade(body, -.06));
  x.fillStyle = g; x.fillRect(0, 0, S, S);
  const r = S * (value === 1 ? .12 : .092);
  PIPS[value].forEach(([u, v]) => {
    const cx = u * S, cy = v * S;
    x.beginPath(); x.arc(cx, cy, r, 0, Math.PI * 2); x.fillStyle = pip; x.fill();
    // inner shadow on the upper left, light on the lower right: reads as a hole cut into the die
    const s = x.createRadialGradient(cx + r * .35, cy + r * .35, r * .1, cx, cy, r);
    s.addColorStop(0, 'rgba(255,255,255,0)'); s.addColorStop(.72, 'rgba(0,0,0,0.05)'); s.addColorStop(1, 'rgba(0,0,0,0.42)');
    x.beginPath(); x.arc(cx, cy, r, 0, Math.PI * 2); x.fillStyle = s; x.fill();
    x.beginPath(); x.arc(cx, cy, r * 1.04, Math.PI * .15, Math.PI * .85);
    x.strokeStyle = 'rgba(255,255,255,0.28)'; x.lineWidth = S * .006; x.stroke();
  });
  return cv;
}
function bumpCanvas(value, S) {
  const cv = document.createElement('canvas'); cv.width = cv.height = S; const x = cv.getContext('2d');
  x.fillStyle = '#fff'; x.fillRect(0, 0, S, S);
  const r = S * (value === 1 ? .12 : .092);
  PIPS[value].forEach(([u, v]) => {
    const g = x.createRadialGradient(u * S, v * S, 0, u * S, v * S, r * 1.08);
    g.addColorStop(0, '#000'); g.addColorStop(.8, '#222'); g.addColorStop(1, '#fff');
    x.fillStyle = g; x.beginPath(); x.arc(u * S, v * S, r * 1.08, 0, Math.PI * 2); x.fill();
  });
  return cv;
}

export function createDiceStage(host, opts = {}) {
  const onImpact = opts.onImpact || (() => {});
  const onRattle = opts.onRattle || (() => {});
  const reduce = !!(window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches);
  const S = (window.devicePixelRatio || 1) > 1.5 ? 512 : 256;

  // ---------- renderer, scene, camera, light ----------
  const renderer = new THREE.WebGLRenderer({ antialias: true, alpha: true, powerPreference: 'high-performance' });
  renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2));
  renderer.outputColorSpace = THREE.SRGBColorSpace;
  renderer.toneMapping = THREE.ACESFilmicToneMapping; renderer.toneMappingExposure = 0.95;
  renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFSoftShadowMap;
  renderer.domElement.className = 'pw-canvas';
  host.appendChild(renderer.domElement);

  const scene = new THREE.Scene();
  const pmrem = new THREE.PMREMGenerator(renderer);
  scene.environment = pmrem.fromScene(new RoomEnvironment(), 0.04).texture;
  scene.environmentIntensity = 0.45;
  const camera = new THREE.PerspectiveCamera(30, 1, 0.1, 100);

  const key = new THREE.DirectionalLight(0xffffff, 1.7);
  key.position.set(-3.5, 10, 4); key.castShadow = true;
  key.shadow.mapSize.set(1024, 1024); key.shadow.bias = -0.0004; key.shadow.normalBias = 0.02;
  Object.assign(key.shadow.camera, { left: -7, right: 7, top: 7, bottom: -7, near: 1, far: 30 });
  scene.add(key);
  const rim = new THREE.DirectionalLight(0x3ff0e0, 0.9); rim.position.set(5, 3, -6); scene.add(rim);
  scene.add(new THREE.HemisphereLight(0xcfeeff, 0x0a1430, 0.35));

  const floor = new THREE.Mesh(new THREE.PlaneGeometry(60, 60), new THREE.ShadowMaterial({ opacity: 0.5 }));
  floor.rotation.x = -Math.PI / 2; floor.receiveShadow = true; scene.add(floor);

  // glow ring that blooms under the die when it lands
  const ringMat = new THREE.MeshBasicMaterial({ color: 0x3ff0e0, transparent: true, opacity: 0, blending: THREE.AdditiveBlending, depthWrite: false });
  const ring = new THREE.Mesh(new THREE.RingGeometry(0.62, 0.95, 64), ringMat);
  ring.rotation.x = -Math.PI / 2; ring.position.y = 0.01; scene.add(ring);

  // ---------- the die ----------
  const geo = new RoundedBoxGeometry(1, 1, 1, 6, 0.15);
  const bumps = FACE_VALUES.map(v => { const t = new THREE.CanvasTexture(bumpCanvas(v, S)); t.anisotropy = 4; return t; });
  const mats = FACE_VALUES.map((v, i) => new THREE.MeshPhysicalMaterial({
    roughness: 0.38, metalness: 0, clearcoat: 0.8, clearcoatRoughness: 0.16, bumpMap: bumps[i], bumpScale: 2.2,
  }));
  const die = new THREE.Mesh(geo, mats); die.castShadow = true; scene.add(die);
  const skin = new THREE.Quaternion();          // correction so the server's number lands on top
  let colorKey = '';
  function setColor(body = '#0fb5ae', pip = '#ffffff') {
    const k = body + pip; if (k === colorKey) return; colorKey = k;
    FACE_VALUES.forEach((v, i) => {
      const t = new THREE.CanvasTexture(faceCanvas(v, body, pip, S));
      t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 4;
      if (mats[i].map) mats[i].map.dispose();
      mats[i].map = t; mats[i].needsUpdate = true;
    });
    ringMat.color.set(body);
  }

  // ---------- physics ----------
  const world = new CANNON.World({ gravity: new CANNON.Vec3(0, -38, 0) });
  world.allowSleep = true;
  const mFloor = new CANNON.Material('floor'), mWall = new CANNON.Material('wall'), mDie = new CANNON.Material('die');
  world.addContactMaterial(new CANNON.ContactMaterial(mFloor, mDie, { friction: 0.32, restitution: 0.32 }));
  world.addContactMaterial(new CANNON.ContactMaterial(mWall, mDie, { friction: 0.05, restitution: 0.55 }));
  const ground = new CANNON.Body({ mass: 0, material: mFloor, shape: new CANNON.Plane() });
  ground.quaternion.setFromEuler(-Math.PI / 2, 0, 0); world.addBody(ground);
  const walls = [0, 1, 2, 3].map(() => { const b = new CANNON.Body({ mass: 0, material: mWall, shape: new CANNON.Plane() }); world.addBody(b); return b; });
  const body = new CANNON.Body({ mass: 1, material: mDie, shape: new CANNON.Box(new CANNON.Vec3(0.5, 0.5, 0.5)),
    linearDamping: 0.06, angularDamping: 0.08, sleepSpeedLimit: 0.15, sleepTimeLimit: 0.25 });
  world.addBody(body);
  let lastImpact = -99;
  body.addEventListener('collide', e => {
    const v = Math.abs(e.contact.getImpactVelocityAlongNormal());
    if (v > 0.6 && rec && rec.frame - lastImpact > 3) { rec.impacts.push({ f: rec.frame, v }); lastImpact = rec.frame; }
  });

  // visible tray bounds on the floor, from the camera view (so the die never leaves the frame)
  const B = { x: 3, z: 2.5 };
  function layout() {
    const w = host.clientWidth || 320, h = host.clientHeight || 320;
    renderer.setSize(w, h, false);
    camera.aspect = w / h;
    const aim = 5.0;                                // world units across the shorter side of the tray
    const vfov = THREE.MathUtils.degToRad(camera.fov);
    const needH = (camera.aspect < 1 ? aim / camera.aspect : aim);
    const dist = (needH / 2) / Math.tan(vfov / 2) + 0.6;
    const tilt = THREE.MathUtils.degToRad(22);
    camera.position.set(0, Math.cos(tilt) * dist, Math.sin(tilt) * dist);
    camera.lookAt(0, 0, 0); camera.updateProjectionMatrix();
    // project the four screen corners onto the floor and keep the inner rectangle
    const ray = new THREE.Raycaster(), pts = [], plane = new THREE.Plane(new THREE.Vector3(0, 1, 0), 0), hit = new THREE.Vector3();
    [[-1, -1], [1, -1], [1, 1], [-1, 1]].forEach(([u, v]) => { ray.setFromCamera(new THREE.Vector2(u, v), camera); if (ray.ray.intersectPlane(plane, hit)) pts.push(hit.clone()); });
    if (pts.length === 4) {
      B.x = Math.min(Math.abs(pts[2].x), Math.abs(pts[3].x), Math.abs(pts[0].x), Math.abs(pts[1].x)) - 0.75;
      B.zFar = Math.max(pts[2].z, pts[3].z) + 1.0;      // top of screen (negative z)
      B.zNear = Math.min(pts[0].z, pts[1].z) - 0.75;     // bottom of screen (positive z)
    } else { B.x = 3; B.zFar = -2.5; B.zNear = 2.5; }
    walls[0].position.set(B.x, 0, 0); walls[0].quaternion.setFromEuler(0, -Math.PI / 2, 0);
    walls[1].position.set(-B.x, 0, 0); walls[1].quaternion.setFromEuler(0, Math.PI / 2, 0);
    walls[2].position.set(0, 0, B.zFar); walls[2].quaternion.setFromEuler(0, 0, 0);
    walls[3].position.set(0, 0, B.zNear); walls[3].quaternion.setFromEuler(0, Math.PI, 0);
    draw();
  }
  const ro = new ResizeObserver(layout); ro.observe(host);

  // ---------- simulation (record), then playback ----------
  let rec = null;
  function upFace(q) {
    let best = 0, bi = 0; const n = new THREE.Vector3();
    FACE_NORMALS.forEach((fn, i) => { n.copy(fn).applyQuaternion(q); if (n.y > best) { best = n.y; bi = i; } });
    return { i: bi, dot: best };
  }
  function simulate(target, from) {
    for (let tries = 0; tries < 12; tries++) {
      rec = { frames: [], impacts: [], frame: 0 }; lastImpact = -99;
      body.wakeUp(); body.velocity.setZero(); body.angularVelocity.setZero();
      const r = (a, b) => a + Math.random() * (b - a);
      body.position.set(from ? from.x : r(-1, 1), from ? from.y : 1.6, from ? from.z : B.zNear - 0.2);
      if (from && from.q) body.quaternion.set(from.q.x, from.q.y, from.q.z, from.q.w);
      else body.quaternion.setFromEuler(r(0, 6.3), r(0, 6.3), r(0, 6.3));
      const span = Math.max(2, B.zNear - B.zFar);
      body.velocity.set(r(-2.5, 2.5), r(3, 5), -r(6.5, 9.5) * span / 5);
      body.angularVelocity.set(r(-22, 22), r(-14, 14), r(-22, 22));
      let still = 0;
      for (let f = 0; f < 60 * 7; f++) {
        world.step(STEP); rec.frame = f;
        rec.frames.push([body.position.x, body.position.y, body.position.z, body.quaternion.x, body.quaternion.y, body.quaternion.z, body.quaternion.w]);
        if (body.velocity.length() < 0.05 && body.angularVelocity.length() < 0.05) { if (++still > 12) break; } else still = 0;
        if (body.sleepState === CANNON.Body.SLEEPING && f > 30) break;
      }
      const L = rec.frames[rec.frames.length - 1];
      const q = new THREE.Quaternion(L[3], L[4], L[5], L[6]);
      const up = upFace(q);
      if (up.dot < 0.96 || Math.abs(L[0]) > B.x + 0.1) continue;     // cocked against a wall: throw again
      const ti = FACE_VALUES.indexOf(target);
      skin.setFromUnitVectors(FACE_NORMALS[ti], FACE_NORMALS[up.i]);
      return rec;
    }
    return rec;
  }

  // ---------- render loop ----------
  let mode = 'idle', t0 = 0, playback = null, shakeQ = new THREE.Quaternion(), raf = 0, alive = true, ringT = -1;
  const tmpQ = new THREE.Quaternion(), tmpE = new THREE.Euler();
  function draw() { renderer.render(scene, camera); }
  function tick(now) {
    if (!alive) return;
    raf = requestAnimationFrame(tick);
    if (document.hidden) return;
    const t = now / 1000;
    if (mode === 'idle') {
      die.position.set(0, 1.05 + Math.sin(t * 2) * 0.12, 0.2);
      tmpE.set(t * 0.35, t * 0.6, Math.sin(t * 0.8) * 0.25); die.quaternion.setFromEuler(tmpE).multiply(skin);
    } else if (mode === 'shake') {
      const k = (now - t0) / 1000;
      die.position.set(Math.sin(k * 31) * 0.22, 1.5 + Math.abs(Math.sin(k * 23)) * 0.35, B.zNear - 0.6 + Math.cos(k * 27) * 0.15);
      tmpE.set(Math.random() * 0.5 - .25, Math.random() * 0.5 - .25, Math.random() * 0.5 - .25);
      shakeQ.multiply(tmpQ.setFromEuler(tmpE)); die.quaternion.copy(shakeQ);
      if (now - (tick._r || 0) > 85 + Math.random() * 60) { tick._r = now; onRattle(); }
    } else if (mode === 'play' && playback) {
      const fr = Math.max(0, (now - t0) / 1000 / STEP), i = Math.floor(fr), F = playback.frames;
      while (playback.next < playback.impacts.length && playback.impacts[playback.next].f <= i) onImpact(playback.impacts[playback.next++].v);
      if (i >= F.length - 1) {
        const L = F[F.length - 1];
        die.position.set(L[0], L[1], L[2]); die.quaternion.set(L[3], L[4], L[5], L[6]).multiply(skin);
        mode = 'landed'; ringT = now; ring.position.x = L[0]; ring.position.z = L[2];
        const done = playback.done; playback = null; done && done();
      } else {
        const a = F[i], b = F[i + 1], u = fr - i;
        die.position.set(a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u, a[2] + (b[2] - a[2]) * u);
        die.quaternion.set(a[3], a[4], a[5], a[6]).slerp(tmpQ.set(b[3], b[4], b[5], b[6]), u).multiply(skin);
      }
    }
    if (ringT > 0) {      // land flourish: ring blooms and fades, die pops
      const k = (now - ringT) / 900;
      if (k >= 1) { ringT = -1; ringMat.opacity = 0; die.scale.setScalar(1); }
      else {
        const e = 1 - Math.pow(1 - k, 3);
        ring.scale.setScalar(0.8 + e * 1.1); ringMat.opacity = 0.75 * (1 - k);
        die.scale.setScalar(1 + Math.sin(Math.min(k * 3, 1) * Math.PI) * 0.07);
      }
    }
    draw();
  }

  layout(); setColor();
  raf = requestAnimationFrame(tick);

  return {
    setColor,
    idle(body, pip) { if (body) setColor(body, pip); mode = 'idle'; ringT = -1; ringMat.opacity = 0; die.scale.setScalar(1); },
    shake() { mode = 'shake'; t0 = performance.now(); shakeQ.copy(die.quaternion); },
    // land the die on `value` (1-6). Resolves when it settles.
    throwTo(value) {
      return new Promise(resolve => {
        const from = mode === 'shake' ? { x: die.position.x, y: die.position.y, z: die.position.z, q: die.quaternion.clone() } : null;
        if (reduce) {
          skin.identity(); const ti = FACE_VALUES.indexOf(value);
          skin.setFromUnitVectors(FACE_NORMALS[ti], new THREE.Vector3(0, 1, 0));
          die.position.set(0, 0.5, 0); die.quaternion.copy(skin); mode = 'landed'; ringT = performance.now(); resolve(value); return;
        }
        const r = simulate(value, from);
        playback = { frames: r.frames, impacts: r.impacts, next: 0, done: () => resolve(value) };
        mode = 'play'; t0 = performance.now();
      });
    },
    // show a resting die with `value` up (for coming back to a finished round)
    rest(value, body, pip) {
      if (body) setColor(body, pip);
      const ti = FACE_VALUES.indexOf(value); skin.setFromUnitVectors(FACE_NORMALS[ti], new THREE.Vector3(0, 1, 0));
      die.position.set(0, 0.5, 0); die.quaternion.copy(skin); mode = 'landed';
    },
    dispose() {
      alive = false; cancelAnimationFrame(raf); ro.disconnect();
      geo.dispose(); mats.forEach(m => { m.map && m.map.dispose(); m.dispose(); }); bumps.forEach(b => b.dispose());
      pmrem.dispose(); renderer.dispose(); renderer.domElement.remove();
    },
  };
}
