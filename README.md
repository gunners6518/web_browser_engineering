# Web Browser Engineering — Learning Log

Working through [Web Browser Engineering](https://browser.engineering/) by Pavel Panchekha & Chris Harrelson, building a toy web browser in Python from scratch.

## Progress

- [x] Chapter 1: Downloading Web Pages — URL parsing, HTTP/HTTPS request over raw sockets, tag stripping

## Run

```bash
python3 browser.py https://example.org/

# Local test server
python3 -m http.server 8000 -d .
python3 browser.py http://localhost:8000/
```
