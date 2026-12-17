---
name: vue-i18n
description: "Implement Vue I18n message selection, pluralization and formatting. Skip Nuxt localized route metadata."
---

# Localize Vue components

1. Inspect composition versus legacy mode, locale source, message namespaces and fallback chain.
2. Use whole translatable messages with named parameters. Format currency and dates with explicit locale and time zone where needed. Keep user data escaped.
3. Switch language in place, test missing keys and zero, singular and plural values. Check long translations in narrow layouts.

## Acceptance check

Counts update in both languages and fallback is intentional. Record the evidence and any unverified paths.

[Documentation](https://vue-i18n.intlify.dev/guide/advanced/composition.html) · Match the installed version.
