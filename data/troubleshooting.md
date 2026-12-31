# NimbusCloud Troubleshooting Guide

## 401 Unauthorized

The API key is missing, malformed or revoked. Confirm the header is
`Authorization: Bearer <key>` and that the key belongs to the target workspace.
Keys created for `eu-west-1` do not work against `us-east-1`.

## 403 Forbidden

The key is valid but lacks the required role. A `read` key cannot upload objects.
Promote the key or use an `admin` key.

## 429 Too Many Requests

The workspace exceeded 1,000 management requests per minute. Respect the `Retry-After`
header and add exponential backoff. Consider batching or caching metadata calls.

## Slow uploads

For files larger than 100 MB, use multipart upload. Split the file into 8 MB to 64 MB parts
and upload them in parallel. Resume interrupted uploads by listing uploaded parts.

## Signed URLs expire too early

The maximum `expires_in` is 604800 seconds. If a URL is rejected immediately, check the
clock skew between the client and the server; a skew greater than 15 minutes invalidates
the signature.

## Objects are not served from the edge

Edge caching requires a `Cache-Control` header on upload. Without it, objects are fetched
from the origin region on every request, which increases latency and egress cost.

## Data appears missing after region migration

Cross-region replication is asynchronous. During a migration, reads from the new region can
lag by up to 5 minutes. Force a read from the origin region until replication catches up.
