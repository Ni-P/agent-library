---
name: nuxt-seo
description: "Implement Nuxt page titles, canonical URLs, social metadata and indexability. Skip general marketing copy."
---

# Verify server-rendered metadata

1. Map public URL variants, indexable pages, locale strategy and authoritative origin. Inspect rendered source before changing head configuration.
2. Use reactive useSeoMeta values and head links scoped to the page. Normalize canonical paths and avoid private data or arbitrary request hosts. Encode structured data safely.
3. Check raw HTML for a direct visit and the head after client navigation. Check duplicate tags, status codes, canonical targets and missing records.

## Acceptance check

One correct canonical and title per indexable page, including client transitions. Record the evidence and any unverified paths.

[Documentation](https://nuxt.com/docs/4.x/getting-started/seo-meta) · Match the installed version.
