# Usage

Practical rules for showing Memes Pool in an article, a website, an integration page or a post. The terms are in [LICENSE.md](../LICENSE.md).

## Do

- Use the original files from this kit and scale them proportionally.
- Keep clear space around the mark of at least the width of one eye, on every side.
- Use the bone files on dark backgrounds and the ink files on light backgrounds.
- Write the name as "Memes Pool".
- Say that the contracts are unaudited when you describe the protocol. Approved wording is below.

## Do not

- Do not recolor the mark or the wordmark.
- Do not stretch, squash, rotate or skew the logo.
- Do not add shadows, outlines, glows or other effects.
- Do not place the bone files on white or on a busy photo. They disappear.
- Do not crop the logo or place other marks inside its clear space.
- Do not write MemesPool, Memes Pools or memespool in running text.
- Do not use the logo in a way that suggests endorsement, partnership or affiliation that does not exist.

## Choosing a file

| Where | File |
| --- | --- |
| Web page on a light background | `logo/lockup-ink.svg` |
| Web page on a dark background | `logo/lockup.svg` |
| Square avatar | `logo/icon-192.png` or `x/pfp-orange.png` |
| Favicon | `logo/favicon.ico` |
| Touch icon | `logo/icon-180.png` |
| Slide or document that needs a raster | `logo/lockup-ink-1200.png` or `logo/lockup-1200.png` |
| X header | `x/banner-dark.png` or `x/banner-orange.png` |

README files can load the lockup straight from this repository and switch with the reader's color scheme:

```html
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/MemesPool/brand/main/logo/lockup.svg">
  <img src="https://raw.githubusercontent.com/MemesPool/brand/main/logo/lockup-ink.svg" alt="Memes Pool" width="320">
</picture>
```

## Color pairings

Contrast ratios follow the WCAG 2 formula. Body text should reach 4.5 or more.

| Text | Background | Ratio | Use |
| --- | --- | --- | --- |
| Bone `#f0ede6` | Base `#0c0d0f` | 16.6 | Body text on dark |
| Ink `#111214` | Bone `#f0ede6` | 16.0 | Body text on light |
| Coral `#e2705a` | Base `#0c0d0f` | 6.2 | Accent text and links on dark |
| Ink `#111214` | Coral `#e2705a` | 6.0 | Text on coral fills such as buttons |
| Coral `#e2705a` | Bone `#f0ede6` | 2.7 | Not for text. Large shapes and borders only |

Coral is an accent. Use it for focus rings, highlights and filled buttons. Do not set small text in coral on a light background.

## Type

- Headings: Bricolage Grotesque, bold or extra bold.
- Body, labels and numbers: DM Mono.
- If the fonts do not load, fall back to Inter or the system sans-serif for headings and the system monospace for body.

## Approved wording

One line:

> Memes Pool lets anyone open a trading-fee pool for a graduated launchpad meme token on Elysium.

One sentence:

> Memes Pool lets anyone open a Uniswap v4 trading-fee pool for a graduated launchpad meme token on Elysium, with a fee from 0.3% to 3%, paired with HYPE, KNTQ or MONTRA.

Status line to use with any description:

> The contracts are unaudited. Use at your own risk.

## Questions

Raise an issue in this repository.
