# Social media kit

Image and video posts for Crosspaulin™, with ready-to-paste captions for each platform. Everything comes from one file, `posts.js`.

## Daily use
1. Open `social/index.html` in a browser.
2. Pick a post. Download the image or video size you need (see the table below).
3. Press **Copy** on the caption for your platform, then paste it into the post.

## Files
| Path | What it is |
|---|---|
| `index.html` | The hub: previews, download links and caption copy buttons |
| `posts.js` | **The only file you edit.** Text, images and captions for every post and reel |
| `card.html` | The design template. Renders one post or reel scene at one size |
| `tools/render.py` | Turns `posts.js` into PNG images and MP4 videos in `out/` |
| `out/images/` | Rendered images: `<post>-<size>.png` |
| `out/video/` | Rendered reels: `<reel>-<size>.mp4`, plus the still frames in `frames/` |

## Which size goes where
| Size | Pixels | Use it for |
|---|---|---|
| `square` | 1080 × 1080 | Works everywhere: Instagram, Facebook, LinkedIn, X, WhatsApp |
| `portrait` | 1080 × 1350 | Instagram and Facebook feed (takes up the most screen) |
| `story` | 1080 × 1920 | Instagram/Facebook Stories, WhatsApp Status, Reels, YouTube Shorts, TikTok |
| `landscape` | 1200 × 675 | X, LinkedIn and Facebook when the post also has a link |

Videos come in `story` (Reels, Shorts, TikTok, Status) and `square` (LinkedIn and Facebook feed). They have no sound. Add music from the platform's own library when you post, so it is licensed.

## Platform notes
- **Instagram:** links in captions don't work, so captions say "link in bio". Put `https://www.crosspaulin.com/` (or the blog post) in the profile link.
- **X:** 280 characters, and every link counts as 23. The hub shows the count and turns red if a caption is too long.
- **LinkedIn and Facebook:** links work, so the captions link to crosspaulin.com and graceferroexports.com for backlinks.
- **YouTube Shorts:** the first line of the YouTube caption is the title. Keep `#shorts` in it.
- **WhatsApp:** `*text*` shows as bold.

## Making a new post
1. In `posts.js`, copy an existing entry in `posts` and give it a new `id` (for example `07-truck-covers`).
2. Fill in the `card`. Every field is optional:
   - `kicker`: small orange line above the headline
   - `headline`, `sub`: the main text
   - `bullets`: a checklist
   - `cta`: a button-style line, such as an email address
   - one visual: `photo`, `diagram`, `grid` (a list of `{img, label, tag}`) or `stat` (`{value, label, note}`; can be combined with `photo` as a background)
   - Images are file names in `brochure/assets/`.
3. Write the `captions`, one per platform you use.
4. Run `python3 social/tools/render.py 07-truck` (or no argument to render everything), then refresh `index.html`.

A reel is a list of `scenes` in the same format, each with a `duration` in seconds. Scenes crossfade into each other. `"theme": "blue"` gives a text-only scene on brand blue, which works well for the opening hook and the closing call to action.

`posts.js` must stay strict JSON after `window.SOCIAL =`: use double quotes and no comments or trailing commas.

## Rules for content
These are the same rules as the website and brochure (see `kb/`):
- Use only facts in `kb/`. Never invent specs, prices, MOQ or lead times.
- Label "5× the tensile strength of woven tarps" as the manufacturer's figure.
- Don't say "non-toxic". It has not been confirmed (`kb/open-questions.md`).
- Don't publish licence or certificate numbers, or anything that identifies the manufacturer.
- Keep ™ on Crosspaulin and ® on PANKAJ.

## Before you post
- [ ] The blog post is live, if the caption links to it (`https://www.crosspaulin.com/blog/...`). Deploy the site first.
- [ ] The links in the caption open the right page.
- [ ] The image matches the caption's post.
- [ ] Reply to comments and messages within a working day: sales@graceferroexports.com, +91 74189 99378.

## Requirements
Rendering needs Python 3, Google Chrome (or set `CHROME=/path/to/chrome`) and ffmpeg (`brew install ffmpeg`). The hub page itself needs nothing.
