# Domain Entities — url-shortener-service

## Entity: Link

Represents a single shortened-URL mapping.

| Field | Type | Description | Constraints |
|---|---|---|---|
| `id` | integer | Surrogate primary key | Auto-increment, system-generated |
| `code` | string | The short code used in the URL path | Unique, 6 chars, base62 `[a-zA-Z0-9]`, system-generated |
| `long_url` | string | The original URL to redirect to | Required, must be a valid `http`/`https` URL |
| `visit_count` | integer | Number of successful redirects served | Default 0, monotonically increasing |
| `created_at` | timestamp | When the link was created | System-generated (UTC) |

### Relationships
- Standalone entity — no relationships to other entities in this version.

### Identity & Lookup
- **By code**: primary lookup path for redirects (`code` is unique and indexed).
- **By long_url**: used for duplicate detection on create (exact-match lookup).

### Notes
- No expiration field (out of scope for this version).
- No owner/user field (no authentication in this version).
