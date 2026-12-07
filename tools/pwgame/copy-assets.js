// Copies the licensed third-party runtime files the game needs into /js/pwgame/ (served from creativesilva.com).
const fs = require('fs'), path = require('path');
const out = path.join(__dirname, '../../js/pwgame');
const snd = path.join(out, 'sounds'); fs.mkdirSync(snd, { recursive: true });
const src = path.join(__dirname, 'node_modules/@3d-dice/dice-box-threejs/public/sounds');
for (let n = 1; n <= 7; n++) fs.copyFileSync(path.join(src, 'surfaces/surface_wood_tray' + n + '.mp3'), path.join(snd, 'surface_wood_tray' + n + '.mp3'));
for (let n = 1; n <= 8; n++) fs.copyFileSync(path.join(src, 'dicehit/dicehit_plastic' + n + '.mp3'), path.join(snd, 'dicehit_plastic' + n + '.mp3'));
fs.copyFileSync(path.join(__dirname, 'node_modules/canvas-confetti/dist/confetti.browser.js'), path.join(out, 'confetti.browser.js'));
console.log('assets copied');
