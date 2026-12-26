![Peak Hour, Duende Mini, Luthier's Bench and Patternfield side by side](images/instruments.webp)

# MIDI Instruments

Five instruments that run in your browser. Plug in a MIDI keyboard, or play with the mouse and computer keys.

### [Open the instruments](https://nrico.github.io/midi-instruments/)

| Instrument | What you do with it |
|---|---|
| [**Luthier's Bench**](https://nrico.github.io/midi-instruments/luthiers-bench/) | Choose what strikes, what rings and the body it rings through. A physical-modeling synth. |
| [**Duende Mini**](https://nrico.github.io/midi-instruments/duende-mini/) | Play over a flamenco groove. Palmas, cajón, bass and guitar stay locked to the compás. |
| [**Peak Hour**](https://nrico.github.io/midi-instruments/peak-hour/) | Mix a dance track live: bring parts in, build, and drop. |
| [**Pattern Loom**](https://nrico.github.io/midi-instruments/pattern-loom/) | Weave step patterns together. The chord you hold decides what they play. |
| [**Patternfield**](https://nrico.github.io/midi-instruments/patternfield/) | Play 3D shapes and patterns from the keys. It makes pictures instead of sound, and has flashing effects. |

## What you need

- **Chrome or Edge on a computer** for MIDI. Say yes when the browser asks. Other browsers can still play with mouse, touch and computer keys.
- **A MIDI keyboard, if you have one.** These were made around a Novation Launchkey Mini MK3: its pads light up and its eight knobs line up with the ones on screen. Keys on other MIDI keyboards should play too. In Luthier's Bench, **Learn** connects a knob from any controller.
- **Headphones or speakers.** Start quiet.

The front page has a small keyboard that checks whether your MIDI keyboard is getting through.

## Run it yourself

Browsers want a real address before they allow MIDI, so serve the folder:

```bash
python3 -m http.server 8000 --bind 127.0.0.1 --directory docs
```

Then open http://localhost:8000. Each instrument is one HTML file in `docs/`, with no build step. Duende Mini is the exception: change it in `duende-mini-source/`, then run `python3 duende-mini-source/build.py`.

Lettering comes from Google Fonts. Patternfield loads [three.js](https://threejs.org) from jsDelivr.

## Licences

Duende Mini uses recordings and rhythm tables from [A Compás](https://acompas.org) ([source](https://gitlab.com/acompas/acompas)), © 2014–2023 Olivier Ricordeau and Jérémie Sieffert, with jaleos recorded by Aziz Andry. It's shared under the same licence, [AGPL-3.0](duende-mini-source/LICENSE). That covers `duende-mini-source/` and `docs/duende-mini/`.

Everything else is [MIT](LICENSE).
