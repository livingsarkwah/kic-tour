# KIC tour: editable source

## Set up once

- Mac: install Python 3 and run `xcode-select --install`.
- Windows: use WSL (Ubuntu) and open this folder in VS Code through its WSL extension.
- Linux or WSL: `sudo apt install python3-venv gcc`.

```
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## See it

`cd web && python3 -m http.server 8000`, then open http://localhost:8000

## Change it

| To change | Edit | Then run |
|---|---|---|
| Text, buttons, colours | `web/index.html` | reload the page |
| Walking, camera, map, places | `web/tour.js` | reload the page |
| Characters | `web/people.js` | reload the page |
| Walls, rooms, road, furniture | `build/model.py` | `python tools/build.py draft` |

When you're happy: `python tools/build.py final`. For text or code changes only: `python tools/build.py site`.
The finished website is written to `site/kic-tour`, with hosting instructions in its README.
