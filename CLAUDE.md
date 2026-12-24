# KNUST Islamic Centre (KIC) 3D tour

> The live website is `public/`. The editable project is `source/`; paths and commands below are relative to `source/`. After building, copy `source/site/kic-tour/public` over `public/`. Vercel deploys every push to `main`.

Static three.js r160 site. Owner: Sarkwah. No framework or bundler; keep plain scripts.

## Commands
- Preview: `cd web && python3 -m http.server 8000`
- After editing build/model.py or lib.py: `python tools/build.py draft` (fast, noisier light), `final` before release
- After editing only web/: `python tools/build.py site`
- `site/` is generated. Never edit it by hand.

## How it fits together
- `build/model.py` creates geometry with helpers from `build/lib.py` (`wall`, `box`, `hpoly`, `flight`, `rail`, `window`, `dec`). It is exec'd by export.py, so all names are global: don't reuse B0, G0, U0, H, FP, FL, V.
- `build/export.py` packs a light atlas, runs `build/bake.c` (path tracer), writes `web/scene.json`, `web/scene.bin`, `web/light.webp`, `web/gmask.png`. `tools/pack.py` turns scene.bin into `web/geometry.json`, which the page loads.
- `web/tour.js` renders, walks, collides and draws the map. `web/people.js` builds the characters.

## Coordinates (metres)
- World: -z is the Qibla, +z the road side, +x is right when facing the mosque from the road. Hall: x -9..9, z 0..24.
- Floors: ground y 0 (G0), upper 3.8 (U0), basement -3.4 (B0).
- The entrance side is turned 30 degrees from the hall. Use `FP(s, w)`: s metres along the facade from its left corner, w metres inwards (negative is towards the road).
- `wall(A, B, y0, y1, t, ops)`: A is on the left when seen from outside. Openings are `(s0, s1, y0, y1, 'rect'|'arch', passable)`.
- Ground height is defined three times and must stay identical: `H` in model.py, `Hn` in export.py, `gy` in tour.js (JS and GLSL).

## When a room or place moves, update all of these
1. build/model.py: walls, floor (`rect` / `hpoly(..., walk=True)`), doors, lights, furniture
2. web/tour.js: `PLACES`, `planSVG` (map shapes) and the basement room names in `where()`

A gap between two walkable floor polygons blocks the visitor, so floors must touch at doorways.

## Facts to keep
- Basement from the lobby: right side Imam's office, GMSA office, library; straight ahead conference room; left Muslicom's office.
- Manager's office: small cubicle beside stair 1 at the entrance, left side (exact size and position still approximate).
- Sisters' prayer area: its doors are at the front (road) end of both side walls, not the middle.
- Washroom side is the same on all three floors: ablution door on the corridor wall, then a recess with the washroom door and the restricted-access door, next to stair 2.
- Brothers' hall has two rows of two pillars: one under the edge of the sisters' floor, carrying it; one near the dome, floor to roof.
- Mihrab: wide deep curve (3.2 m opening) with a patterned cream and red mat lying inside it and a small pale mat on top. The mat pattern is an estimate.
- Minbar: right of the mihrab, stairs climb from the mihrab side; inside are a chair and a small stand with a microphone.
- Windows from the halls onto the corridors and forecourt are real see-through glass (`openwin`); only outward-facing windows use the greenery picture.
- Characters stay modestly dressed; legs must never show through robes while walking.
- Calligraphy textures are cut from photos: never mirror, crop mid-word, redraw or generate them.
- Washrooms, switch room, store, restricted room and roof stay closed, for privacy and safety.
- Approximate: basement room sizes and furniture, parking bays, road, neighbouring buildings.
