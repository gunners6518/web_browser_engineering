# Web Browser Engineering — Learning Log

Working through [Web Browser Engineering](https://browser.engineering/) by Pavel Panchekha & Chris Harrelson, building a toy web browser in Python from scratch.

## Progress

Legend: ✅ done · 🚧 in progress · ⬜ not started

"Main text" covers the chapter's own content. "Exercises" counts the exercises solved out of the total, which are tracked in [Exercises](#exercises) below.

| Part | Ch | Title | Main text | Started | Finished | Exercises |
|---|---|---|---|---|---|---|
| 1. Loading Pages | 1 | Downloading Web Pages | ✅ | 2026-12-08 | 2026-12-08 | 0 / 9 |
| | 2 | Drawing to the Screen | ✅ | 2026-12-10 | 2026-12-10 | 0 / 7 |
| | 3 | Formatting Text | ✅ | 2026-12-13 | 2026-12-13 | 0 / 5 |
| 2. Viewing Documents | 4 | Constructing an HTML Tree | ⬜ | | | – |
| | 5 | Laying Out Pages | ⬜ | | | – |
| | 6 | Applying Author Styles | ⬜ | | | – |
| | 7 | Handling Buttons and Links | ⬜ | | | – |
| 3. Running Applications | 8 | Sending Information to Servers | ⬜ | | | – |
| | 9 | Running Interactive Scripts | ⬜ | | | – |
| | 10 | Keeping Data Private | ⬜ | | | – |
| 4. Modern Browsers | 11 | Adding Visual Effects | ⬜ | | | – |
| | 12 | Scheduling Tasks and Threads | ⬜ | | | – |
| | 13 | Animating and Compositing | ⬜ | | | – |
| | 14 | Making Content Accessible | ⬜ | | | – |
| | 15 | Supporting Embedded Content | ⬜ | | | – |
| | 16 | Reusing Previous Computation | ⬜ | | | – |

## Exercises

Check off each exercise when solved, and note the date.

### Ch.1 Downloading Web Pages

- [ ] 1-1 HTTP/1.1
- [ ] 1-2 File URLs
- [ ] 1-3 data
- [ ] 1-4 Entities
- [ ] 1-5 view-source
- [ ] 1-6 Keep-alive
- [ ] 1-7 Redirects
- [ ] 1-8 Caching
- [ ] 1-9 Compression

### Ch.2 Drawing to the Screen

- [ ] 2-1 Line breaks
- [ ] 2-2 Mouse wheel
- [ ] 2-3 Resizing
- [ ] 2-4 Scrollbar
- [ ] 2-5 Emoji
- [ ] 2-6 about:blank
- [ ] 2-7 Alternate text direction

### Ch.3 Formatting Text

- [ ] 3-1 Centered text
- [ ] 3-2 Superscripts
- [ ] 3-3 Soft hyphens
- [ ] 3-4 Small caps
- [ ] 3-5 Preformatted text

## Daily Log

### 2026-12-13
- Ch.3: Lay out text word by word, measuring each word with `tkinter.font.Font.measure`
- Ch.3: Line height comes from `font.metrics("linespace") * 1.25` instead of a fixed `VSTEP`
- Ch.3: `lex` now returns `Text` / `Tag` tokens; `<b>` / `<i>` switch font weight and slant
- Ch.3: Display list is now `(x, y, word, font)`, drawn with `anchor="nw"`
- Gotcha: creating a `tkinter.font.Font` before `tkinter.Tk()` crashes — fonts need a Tk root first
- Ch.3: Read 3.1–3.4
- Ch.3: Turned `layout` into a `Layout` class — `token()` handles tags, `word()` places each word, shared state lives on `self`
- Ch.3: Read 3.5
- Ch.3: Text of different sizes — `word()` buffers `(x, word, font)` in `self.line`; `flush()` aligns the line on a shared baseline using max ascent / descent
- Ch.3: `<br>` flushes the line, `</p>` flushes and adds paragraph spacing
- Gotcha: if `word()` also appends to `display_list`, every word is drawn twice — only `flush()` should append
- Ch.3: Read 3.6
- Ch.3: Font caching — `get_font(size, weight, style)` keeps fonts in a `FONTS` dict and reuses them instead of creating a new `Font` per word
- Ch.3: Each cached font is paired with a `tkinter.Label`, which makes Tk's font metrics faster
- Ch.3: Read 3.7
- Ch.3: Reordered `browser.py` to match the book's outline (URL → lex → get_font → Layout → Browser) and restored viewport culling in `draw()`
- Ch.3: Added `test.html` (bold / italic / small / big / br / long paragraphs) for local testing
- Ch.3: Read through 3.9; main text of Ch.3 done (3.10 is exercises)

### 2026-12-10
- Ch.2: Opened a Tk window and drew shapes on a canvas
- Ch.2: Split text extraction (`lex`) from layout (`layout` → display list of `(x, y, char)`)
- Ch.2: Drew the display list offset by `self.scroll`, scrolled down 100px with the ↓ key
- Gotcha: on macOS the Tk window launched from a terminal may not get keyboard focus — click it (or `focus_force()`) before pressing ↓
- Gotcha: `example.org` fits in one screen, so test scrolling with a long page like `https://browser.engineering/text.html`
- Ch.2: Faster rendering — `draw()` skips characters above / below the visible window (viewport culling)
- Ch.2: Read 2.6–2.7; main text of Ch.2 done (2.8 is exercises)

### 2026-12-08
- Ch.1: Parsed URLs into scheme / host / port / path
- Ch.1: Sent an HTTP/1.0 GET over a raw socket, with TLS for https
- Ch.1: Parsed the status line and headers, printed the body with tags stripped
- Tested against a local `python3 -m http.server` (`/some/directory` in the book is a placeholder path)

## Run

```bash
python3 browser.py https://example.org/

# Local test server
python3 -m http.server 8000 -d .
python3 browser.py http://localhost:8000/test.html
```
