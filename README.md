# Success Media: reactive home page preview

**Live preview:** https://alphashaik.github.io/success-media-website/

A redesigned home page for [successmedia.co.za](https://www.successmedia.co.za/). Everything on it responds to the cursor:

- a liquid aurora background (WebGL) that ripples as the cursor moves over it
- a custom gold cursor with labels, magnetic buttons, and 3D tilt cards
- a lens intro, a cursor-steered marquee, expanding panels, count-up stats and a drag carousel

## Files

- `index.html`: the home page (one file, with three.js loaded from a CDN)
- The ink-reveal preview page and the storyboards were removed from the published site. ink-reveal.html is kept on the `ink-reveal-preview` branch.
- `assets/`: the logo, the phone mockup and client logos

## Run locally

```bash
python3 -m http.server 8123
```

Then open http://localhost:8123.
