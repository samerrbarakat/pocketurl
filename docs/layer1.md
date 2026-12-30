# Layer 1: A very simple working URL shortener

The user pastes a long URL in the front end and gets a short link back. Opening the short link redirects to the original URL.

## Stack
- Front end: plain HTML
- Back end: FastAPI
- Database: SQLite
- Runs locally only for now

## Behaviour
- Only `http://` and `https://` URLs are accepted.
- Opening a short link is a `GET` to the back end, which replies with a 302 so the redirect isn't cached.
- An unknown short link returns a 404.

## Short links
- A short link ends in a random 6-character code of lowercase letters and digits, e.g. `http://localhost:8000/k7mq2x`.
- Before creating one, the back end checks if the URL is already shortened. If it is, it returns the existing short link.

## When two URLs are the same
Two URLs are the same if a browser would treat them as the same address.
- Domain: letter case doesn't matter.
- Path: letter case matters.
- A slash at the end of a path makes it a different URL.
- Exception: right after the domain, the slash makes no difference (`https://example.com` = `https://example.com/`).

## Out of scope
- Authentication or user accounts
