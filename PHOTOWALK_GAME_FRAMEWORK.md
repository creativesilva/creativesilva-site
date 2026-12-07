# Photo Walk Game Framework (LOCKED 2026-12-07)

A reusable dice game for photo walks. Students throw a real 3D physics die in the student store (`reserve.html`), each throw picks a concept, and they finish with a saveable Capture List. First game: **Blind Roll** (Photography 2-A, Period 4).

**To make a new game, change one JSON file on the server.** No store code changes. See `pvhs-dashboard/games/README.md`.

## Pieces

| Piece | Where | Job |
|---|---|---|
| Game definition | `pvhs-dashboard/games/<id>.json` | All content: rounds, options, die colors, settings, tips, periods, second chances, open or closed |
| Server | `pvhs-dashboard/server.py` (`/api/camera/dice`, `/api/camera/dice_admin`) | Rolls the die, saves it before answering, enforces second chances, teacher list and reset |
| Store screen | `reserve.html` (Photo Walk Game block) | Rounds scroller, legend, tray, result, second chance, Capture List, Save to Photos |
| 3D die | `js/pwgame/dice3d.min.js` (source `tools/pwgame/src/dice3d.js`) | three.js + cannon-es physics die |
| Sound | `js/pwgame/sfx.min.js` (source `tools/pwgame/src/sfx.js`) | Web Audio: dice impacts, rattle, whoosh, chime, fanfare, mute |
| Confetti | `js/pwgame/confetti.browser.js` | canvas-confetti, on the final reveal |
| Teacher view | `camera-manager.html` (Attendance, game button) | Every student's rolls, second chance tag, reset |

## How a throw works

1. Student holds the button or the tray: the die shakes with a rattle sound, and the store asks the server for the roll right away (hides network delay).
2. Student lets go: the engine runs the whole physics throw instantly, records every frame, sees which face landed up, and turns the die's skin so the **server's number** is the face that lands up. Then it plays the recorded throw: real tumbling, wall bounces, impact sounds.
3. The matching option lights up, a chime plays, and the round tile pops. After the last round: confetti, fanfare, Capture List.

## Rules

- The server is the only judge. The browser never decides a number.
- One die per round. With 3 options per round, faces 1-2, 3-4, 5-6 keep the odds even.
- Second chances: tap a finished round tile. One per student by default (`rerolls`).
- Phones: round tiles are a sideways scroller that slides to the current round. Wide screens: 3 tiles across, Capture List 3 across at 1000px and up, 1 stacked column below.
- Respects reduced motion (no tumbling) and the phone's silent switch. Mute is remembered.

## Rebuilding the engine

Only needed if `tools/pwgame/src/` changes:

```
cd tools/pwgame && npm install && npm run build
```

Outputs `js/pwgame/dice3d.min.js`, `js/pwgame/sfx.min.js`, the sounds, and confetti. Bump the `?v=` on the two `import()` lines in `reserve.html` after a rebuild.

## Licenses

three.js (MIT), cannon-es (MIT), dice impact sounds from @3d-dice/dice-box-threejs (MIT), canvas-confetti (ISC). Whoosh, chime, and fanfare are synthesized in code.
