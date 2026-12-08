# Web Browser Engineering — Learning Log

Working through [Web Browser Engineering](https://browser.engineering/) by Pavel Panchekha & Chris Harrelson, building a toy web browser in Python from scratch.

## Progress

| Chapter | Title | Status | Started | Finished |
|---|---|---|---|---|
| 1 | Downloading Web Pages | ✅ Done | 2026-12-08 | 2026-12-08 |
| 2 | Drawing to the Screen | ⬜ | | |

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
