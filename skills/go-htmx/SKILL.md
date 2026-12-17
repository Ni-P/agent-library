---
name: go-htmx
description: "Serve HTMX fragments and full pages from Go handlers with consistent history and cache behavior."
---

# Serve HTMX fragments from Go

1. Trace target, swap mode, history behavior and the full-page URL. Identify how the server distinguishes fragment requests.
2. Share validation and authorization across both paths. Render only the expected fragment for swaps and vary cache entries when responses depend on HX-Request.
3. Exercise direct navigation, swap, browser history and expired sessions. Check focus, IDs and error rendering.

## Acceptance check

A full reload returns a complete page and a swap preserves surrounding controls. Report the observed result and remaining gaps.

[Reference](https://htmx.org/docs/) · Check the module version and target environment.
