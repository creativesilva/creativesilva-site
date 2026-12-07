// Photo Walk Game: sound. Web Audio only (low delay on iPhone and iPad). Dice impact samples come from
// @3d-dice/dice-box-threejs (MIT). Everything else (whoosh, chime, fanfare, ticks) is synthesized here,
// so there are no extra files to license. Respects the phone's silent switch. Mute is remembered.
const KEY = 'pwgame-muted';

export function createSfx(base) {
  let ctx = null, out = null, verb = null, loading = null;
  let muted = false;
  try { muted = localStorage.getItem(KEY) === '1'; } catch (e) {}
  const buf = { tray: [], hit: [] };

  function load() {
    if (loading || !ctx) return loading;
    const get = (u) => fetch(base + u).then(r => r.arrayBuffer()).then(a => new Promise((ok, no) => ctx.decodeAudioData(a, ok, no))).catch(() => null);
    const tray = [1, 2, 3, 4, 5, 6, 7].map(n => get('surface_wood_tray' + n + '.mp3'));
    const hit = [1, 2, 3, 4, 5, 6, 7, 8].map(n => get('dicehit_plastic' + n + '.mp3'));
    loading = Promise.all([Promise.all(tray), Promise.all(hit)]).then(([a, b]) => { buf.tray = a.filter(Boolean); buf.hit = b.filter(Boolean); });
    return loading;
  }
  function makeVerb() {        // short airy tail for the chimes
    const len = ctx.sampleRate * 1.6, ir = ctx.createBuffer(2, len, ctx.sampleRate);
    for (let c = 0; c < 2; c++) { const d = ir.getChannelData(c); for (let i = 0; i < len; i++) d[i] = (Math.random() * 2 - 1) * Math.pow(1 - i / len, 3); }
    const cv = ctx.createConvolver(); cv.buffer = ir; const g = ctx.createGain(); g.gain.value = 0.28; cv.connect(g); g.connect(out); return cv;
  }
  // Call from a tap or press: browsers only allow sound after the user touches the page.
  function unlock() {
    if (!ctx) {
      const AC = window.AudioContext || window.webkitAudioContext; if (!AC) return;
      ctx = new AC(); out = ctx.createGain(); out.gain.value = muted ? 0 : 0.9;
      const comp = ctx.createDynamicsCompressor(); out.connect(comp); comp.connect(ctx.destination);
      verb = makeVerb(); load();
    }
    if (ctx.state !== 'running') ctx.resume();
    // iPhone and iPad: playing a tiny silent sound inside the tap is what actually switches audio on
    try { const b = ctx.createBuffer(1, 1, 22050), s = ctx.createBufferSource(); s.buffer = b; s.connect(ctx.destination); s.start(0); } catch (e) {}
  }
  const ok = () => ctx && !muted;
  function sample(b, vol, rate) {
    if (!ok() || !b) return;
    api.plays++;
    const s = ctx.createBufferSource(), g = ctx.createGain(); s.buffer = b; s.playbackRate.value = rate || 1;
    g.gain.value = vol; s.connect(g); g.connect(out); s.start();
  }
  const pick = (a) => a[Math.floor(Math.random() * a.length)];
  function tone(freq, t, dur, vol, type, wet) {
    api.plays++;
    const o = ctx.createOscillator(), g = ctx.createGain(); o.type = type || 'sine'; o.frequency.value = freq;
    g.gain.setValueAtTime(0.0001, t); g.gain.exponentialRampToValueAtTime(vol, t + 0.012); g.gain.exponentialRampToValueAtTime(0.0001, t + dur);
    o.connect(g); g.connect(out); if (wet && verb) g.connect(verb); o.start(t); o.stop(t + dur + 0.05);
  }
  function noise(dur) {
    const b = ctx.createBuffer(1, ctx.sampleRate * dur, ctx.sampleRate), d = b.getChannelData(0);
    for (let i = 0; i < d.length; i++) d[i] = Math.random() * 2 - 1;
    const s = ctx.createBufferSource(); s.buffer = b; return s;
  }

  const api = {
    unlock,
    get muted() { return muted; },
    get running() { return !!ctx && ctx.state === 'running'; },
    plays: 0,
    setMuted(m) {
      muted = !!m; try { localStorage.setItem(KEY, muted ? '1' : '0'); } catch (e) {}
      if (out) out.gain.setTargetAtTime(muted ? 0 : 0.9, ctx.currentTime, 0.02);
    },
    // die hitting the tray: louder and brighter the harder it lands
    impact(v) { const k = Math.min(1, v / 9); sample(pick(buf.tray), 0.12 + k * 0.85, 0.94 + Math.random() * 0.12); },
    // die rattling in a cupped hand while the student holds to shake
    rattle() { sample(pick(buf.hit), 0.16 + Math.random() * 0.14, 1.05 + Math.random() * 0.25); },
    whoosh() {
      if (!ok()) return; const t = ctx.currentTime, s = noise(0.45), f = ctx.createBiquadFilter(), g = ctx.createGain();
      f.type = 'bandpass'; f.Q.value = 1.4; f.frequency.setValueAtTime(380, t); f.frequency.exponentialRampToValueAtTime(2600, t + 0.32);
      g.gain.setValueAtTime(0.0001, t); g.gain.exponentialRampToValueAtTime(0.32, t + 0.08); g.gain.exponentialRampToValueAtTime(0.0001, t + 0.42);
      s.connect(f); f.connect(g); g.connect(out); s.start(t);
    },
    tick() { if (!ok()) return; tone(1900, ctx.currentTime, 0.05, 0.12, 'triangle'); },
    // result reveal: bright two-note bell
    chime() {
      if (!ok()) return; const t = ctx.currentTime + 0.02;
      tone(1046.5, t, 1.1, 0.22, 'sine', true); tone(2093, t, 0.6, 0.05, 'sine', true);
      tone(1568, t + 0.11, 1.3, 0.2, 'sine', true); tone(3136, t + 0.11, 0.5, 0.04, 'sine', true);
    },
    // all rounds done: rising arpeggio and a held chord
    fanfare() {
      if (!ok()) return; const t = ctx.currentTime + 0.03;
      [523.25, 659.25, 783.99, 1046.5].forEach((f, i) => tone(f, t + i * 0.09, 0.5, 0.16, 'triangle', true));
      [523.25, 783.99, 1046.5, 1318.5].forEach(f => tone(f, t + 0.42, 1.8, 0.09, 'sine', true));
      tone(2637, t + 0.42, 0.9, 0.03, 'sine', true);
    },
  };
  return api;
}
