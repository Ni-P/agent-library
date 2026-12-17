---
name: nuxt-image
description: "Implement Nuxt Image providers, responsive sizing and delivery. Skip generic layout changes."
---

# Optimize Nuxt images

1. Measure rendered dimensions, candidate files and current loading priority. Verify the configured provider supports the deployment target and source domains.
2. Supply intrinsic dimensions, meaningful alt text and sizes matching layout breakpoints. Reserve eager or high priority loading for measured critical images.
3. Check selected URLs at two widths and pixel densities in the built app. Verify provider responses and layout stability.

## Acceptance check

The smaller viewport selects an appropriate source without layout shift. Record the evidence and any unverified paths.

[Documentation](https://image.nuxt.com/usage/nuxt-img) · Match the installed version.
