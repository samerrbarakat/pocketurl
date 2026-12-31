# Layer 1: A very simple working URL shortener

The user pastes a long URL in the front end and gets a short link back. Opening the short link redirects to the original URL.

## Stack
- Front end: plain HTML, CSS and JavaScript, served by the back end
- Back end: FastAPI
- Database: SQLite
- Runs locally only for now

## Behaviour
- `POST /api/links` creates a short link. It returns 201 if the link is new, 200 if it already existed, and 422 if the URL is rejected.
- `GET /{code}` opens a short link. It replies with a 302 so the redirect isn't cached, or a 404 if the code is unknown.

## Which URLs are accepted
- It must start with `http://` or `https://` and have a correctly written domain. We don't check that the site exists.
- At most 2,048 characters.
- No username or password, such as `https://user:pass@example.com`.
- No spaces, backslashes or invisible characters.
- No links to our own site.

## Short links
- A short link ends in a random 6-character code of lowercase letters and digits, e.g. `http://localhost:8000/k7mq2x`.
- Before creating one, the back end checks if the URL is already shortened. If it is, it returns the existing short link.

## When two URLs are the same
Each URL is cleaned before it is saved. Two URLs are the same if their cleaned versions match.
- Domain: letter case doesn't matter.
- Path: letter case matters.
- A slash at the end of a path makes it a different URL.
- Exception: right after the domain, the slash makes no difference (`https://example.com` = `https://example.com/`).
- Default ports make no difference (`https://example.com:443/` = `https://example.com/`).
- Accented characters match their encoded form (`/é` = `/%C3%A9`).

## Out of scope
- Authentication or user accounts
