# Functional Design Plan — url-shortener-service

## Scope
Design the technology-agnostic business logic for the URL shortener: domain entity, business rules, and data flow for create + redirect, plus validation, visit counting, and duplicate detection.

## Plan Checklist
- [ ] Define domain entity: `Link` (and its fields)
- [ ] Define short-code generation rule (charset, length, collision handling)
- [ ] Define URL validation rule (accepted schemes, malformed handling)
- [ ] Define duplicate-detection rule (normalization basis)
- [ ] Define redirect behavior (HTTP status, visit counter increment, unknown code)
- [ ] Define web-form interaction flow (inputs, outputs, error display)
- [ ] Resolve open design questions below
- [ ] Generate functional design artifacts (business-logic-model.md, business-rules.md, domain-entities.md, frontend-components.md)

---

## Open Design Questions

Please answer each by filling in the letter after `[Answer]:`. If none fit, use **X) Other** and describe.

## Question 1
Which HTTP redirect status should `GET /<code>` return?

A) 302 Found (temporary) — recommended; browsers don't cache it, so the visit counter reliably increments and the target could be changed later

B) 301 Moved Permanently — better for caching/SEO, but browsers cache it and may skip future requests (visit counter undercounts)

X) Other (please describe after [Answer]: tag below)

[Answer]: A

## Question 2
How strict should duplicate detection be when deciding two long URLs are "the same"?

A) Exact match — only byte-for-byte identical URLs are treated as duplicates (simplest, most predictable)

B) Light normalization — trim surrounding whitespace and lowercase the scheme + host before comparing (e.g. `HTTP://Example.com/A` == `http://example.com/A`), but keep the path/query case-sensitive

X) Other (please describe after [Answer]: tag below)

[Answer]: A

## Question 3
Confirm the short-code length (charset is base62 `[a-zA-Z0-9]`).

A) 6 characters (~56.8 billion combinations) — recommended default

B) 7 characters (~3.5 trillion combinations)

X) Other (please describe after [Answer]: tag below)

[Answer]: A

## Question 4
After a link is created, what should the web page show?

A) Just the short link, with a copy button

B) The short link (with copy button) plus the original URL and its current visit count

X) Other (please describe after [Answer]: tag below)

[Answer]: A
