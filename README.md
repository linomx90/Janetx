# Janetx Online App v0.1

This is the static online version of Janetx. It runs fully in the browser.

## Files

- `index.html` — the full app: HTML, CSS, and JavaScript in one file.

## What it does

- Analyzes a logic statement.
- Detects ethical harm-prevention rules.
- Blocks harmful statements from being preserved as identity rules.
- Preserves family, science/math, emotion, adaptation, and interpretation rules.
- Saves memory in the browser using localStorage.
- Exports memory as Markdown or JSON.
- Imports previous Janetx JSON exports.
- Runs a built-in app simulation.

## Fastest online deployment

1. Keep `index.html` inside this folder.
2. Upload this folder to a static hosting service.
3. Share the public URL.

## Important limitation

This version uses browser JavaScript. It does not use the Python backend. That makes it very easy to publish online, but the next serious version should connect to a hosted Python API so the online app and Python engine share the exact same source of truth.
