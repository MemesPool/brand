<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/MemesPool/brand/main/logo/lockup.svg">
    <img src="https://raw.githubusercontent.com/MemesPool/brand/main/logo/lockup-ink.svg" alt="Memes Pool" width="320">
  </picture>
</p>

<h3 align="center">Brand kit</h3>

<p align="center">Logo, X assets, colors and type for referencing Memes Pool.</p>

<p align="center">
  <a href="LICENSE.md"><img alt="Terms" src="https://img.shields.io/badge/terms-brand%20usage-e2705a"></a>
  <a href="https://github.com/MemesPool/brand/actions/workflows/ci.yml"><img alt="CI" src="https://github.com/MemesPool/brand/actions/workflows/ci.yml/badge.svg"></a>
  <a href="https://elysium.kinetiq.xyz"><img alt="Chain" src="https://img.shields.io/badge/chain-Elysium%2099901-e2705a"></a>
</p>

<p align="center">
  <a href="https://memespool.xyz">Website</a> ·
  <a href="https://memespool.xyz/docs">Docs</a> ·
  <a href="https://x.com/memespoolHQ">X</a> ·
  <a href="https://github.com/MemesPool">GitHub</a>
</p>

---

Memes Pool lets anyone open a trading-fee pool for a graduated launchpad meme token on Elysium. This kit is for press, integrators, community members and anyone who needs to show the name or logo correctly. Usage rules are in [docs/usage.md](docs/usage.md) and the terms are in [LICENSE.md](LICENSE.md).

## Name

**Memes Pool**, two words, singular "Pool". In the wordmark it is lowercase: **memes pool**.

- Do not write MemesPool, Memes Pools or memespool in running text.
- The X handle is `memespoolHQ`, the GitHub account is `MemesPool` and the domain is `memespool.xyz`, each written exactly as registered.

## Logo

The mark is two eyes rising out of one pool. The wordmark is set in Bricolage Grotesque ExtraBold, outlined.

| Preview | File | Use |
| --- | --- | --- |
| <img src="logo/mark-ink.svg" width="48" alt="mark on light"> | [`logo/mark-ink.svg`](logo/mark-ink.svg) | Mark in ink, for light backgrounds |
|  | [`logo/mark.svg`](logo/mark.svg) | Mark in bone, for dark backgrounds |
| <img src="logo/lockup-ink.svg" width="140" alt="lockup on light"> | [`logo/lockup-ink.svg`](logo/lockup-ink.svg) | Mark and wordmark in ink, for light backgrounds |
| | [`logo/lockup.svg`](logo/lockup.svg) | Mark and wordmark in bone, for dark backgrounds |

Note: the bone files are light on purpose. They are invisible on white, so view them on a dark background.

### Raster files

| Preview | File | Use |
| --- | --- | --- |
| <img src="logo/icon-32.png" width="32" alt="32px"> | `logo/icon-32.png` | Small icon, tab, list item |
| <img src="logo/icon-64.png" width="64" alt="64px"> | `logo/icon-64.png` | Small avatar |
| <img src="logo/icon-180.png" width="90" alt="180px"> | `logo/icon-180.png` | Touch icon |
| <img src="logo/icon-192.png" width="96" alt="192px"> | `logo/icon-192.png` | App icon, profile image |
| <img src="logo/icon-512.png" width="128" alt="512px"> | `logo/icon-512.png` | Large icon |
| | `logo/mark-512.png`, `logo/mark-ink-512.png` | Mark only, transparent, bone and ink |
| | `logo/lockup-1200.png`, `logo/lockup-ink-1200.png` | Lockup, transparent, bone and ink |
| | `logo/favicon.ico` | Browser favicon |

The `icon-*` files are the orange profile picture. Prefer the SVG files wherever SVG is accepted.

## X assets

| File | Use |
| --- | --- |
| [`x/pfp-orange.png`](x/pfp-orange.png) | Profile picture, orange |
| [`x/pfp-dark.png`](x/pfp-dark.png) | Profile picture, dark |
| [`x/banner-dark.png`](x/banner-dark.png) | Header banner, dark |
| [`x/banner-orange.png`](x/banner-orange.png) | Header banner, orange |

## Colors

| Name | Hex | Use |
| --- | --- | --- |
| Coral | `#e2705a` | Accent, focus rings, highlights |
| Base | `#0c0d0f` | Near-black page background |
| Bone | `#f0ede6` | Primary text and marks on dark |
| Ink | `#111214` | Marks and text on light |
| Avatar orange | `#ed8a57` to `#c45c3e` | Profile picture gradient, top to bottom |

Machine-readable tokens are in [`colors.json`](colors.json) and [`tokens.css`](tokens.css). Pairings and contrast ratios are in [docs/usage.md](docs/usage.md).

## Type

| Role | Font | Notes |
| --- | --- | --- |
| Display and headings | Bricolage Grotesque | [Google Fonts](https://fonts.google.com/specimen/Bricolage+Grotesque), SIL OFL |
| Body, labels, numbers | DM Mono | [Google Fonts](https://fonts.google.com/specimen/DM+Mono), SIL OFL |

The fonts are not bundled. Load them from a font library, or the fallbacks apply.

## Design tokens

[`colors.json`](colors.json) holds the palette and fonts as JSON. [`tokens.css`](tokens.css) holds the same values as CSS custom properties, prefixed `--mp-`. Keep the two files in sync. Run `python3 scripts/check-tokens.py` after editing either one. CI runs it too.

| Token | Value |
| --- | --- |
| `--mp-coral` | `#e2705a` |
| `--mp-base` | `#0c0d0f` |
| `--mp-bone` | `#f0ede6` |
| `--mp-ink` | `#111214` |
| `--mp-avatar-orange-top` | `#ed8a57` |
| `--mp-avatar-orange-bottom` | `#c45c3e` |
| `--mp-font-display` | Bricolage Grotesque, then Inter, system-ui, sans-serif |
| `--mp-font-mono` | DM Mono, then ui-monospace, monospace |

```css
@import url("tokens.css");

body {
  background: var(--mp-base);
  color: var(--mp-bone);
  font-family: var(--mp-font-mono);
}

h1 {
  font-family: var(--mp-font-display);
}

a:focus-visible {
  outline: 2px solid var(--mp-coral);
}
```

## Files

```
brand/
  README.md
  LICENSE.md
  colors.json
  tokens.css
  scripts/
    check-tokens.py
    check-dashes.sh
  docs/
    usage.md
  logo/
    mark.svg, mark-ink.svg
    lockup.svg, lockup-ink.svg
    mark-512.png, mark-ink-512.png
    lockup-1200.png, lockup-ink-1200.png
    icon-32.png, icon-64.png, icon-180.png, icon-192.png, icon-512.png
    favicon.ico
  x/
    pfp-orange.png, pfp-dark.png
    banner-dark.png, banner-orange.png
```

## License

See [LICENSE.md](LICENSE.md). In short: the name and logo remain the property of Memes Pool. You may use them to refer to Memes Pool. You may not use them to imply endorsement.
