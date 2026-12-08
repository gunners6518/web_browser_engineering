# Web Browser Engineering — Learning Log

Working through [Web Browser Engineering](https://browser.engineering/) by Pavel Panchekha & Chris Harrelson, building a toy web browser in Python from scratch.

## Progress

Legend: ✅ done · 🚧 in progress · ⬜ not started

"Main text" covers the chapter's own content. "Exercises" counts the exercises solved out of the total, which are tracked in [Exercises](#exercises) below.

| Part | Ch | Title | Main text | Started | Finished | Exercises |
|---|---|---|---|---|---|---|
| 1. Loading Pages | 1 | Downloading Web Pages | ✅ | 2026-12-08 | 2026-12-08 | 0 / 9 |
| | 2 | Drawing to the Screen | ⬜ | | | – |
| | 3 | Formatting Text | ⬜ | | | – |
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

## Daily Log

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
python3 browser.py http://localhost:8000/
```
