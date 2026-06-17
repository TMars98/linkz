# Frontend Components — url-shortener-service

The frontend is intentionally minimal: server-rendered HTML pages (no SPA framework). No client-side state management beyond a small copy-to-clipboard helper.

## Page: Home / Shorten Form
**Route**: `GET /`

**Structure**:
- Heading / short description.
- A form (`POST /shorten`) with:
  - A single text input for the long URL (`name="long_url"`, `type="url"`, required).
  - A submit button ("Shorten").
- An optional error region that displays a validation message when the previous submission failed.

**User interactions**:
- User pastes a URL and submits.
- On validation failure, the form re-renders with the error message and preserves the entered value.

## Page: Result
**Rendered after**: a successful `POST /shorten`.

**Structure** (per Q4 = A — short link + copy button only):
- A message confirming the short link was created.
- The full short link displayed as text (e.g. `http://localhost:8000/Ab3xQz`) and as a clickable link.
- A **Copy** button that copies the short link to the clipboard (small inline JS using the Clipboard API, with graceful fallback).
- A link/button to shorten another URL (back to `/`).

**Note**: original URL and visit count are intentionally NOT shown on this page (per Q4).

## Page: Not Found (404)
**Rendered when**: visiting an unknown `/<code>`.

**Structure**:
- Friendly "Short link not found" message.
- A link back to the home page.

## API Integration Points
| Component | Backend endpoint | Purpose |
|---|---|---|
| Home form | `POST /shorten` | Submit long URL, create short link |
| Result page | (rendered by `POST /shorten` response) | Show generated short link |
| Any short link | `GET /<code>` | Redirect to original URL |

## Form Validation Rules (client + server)
- Client: HTML5 `type="url"` and `required` give basic inline feedback.
- Server: authoritative validation per BR-1 (scheme must be http/https, non-empty host). Server validation is the source of truth; client hints are convenience only.
