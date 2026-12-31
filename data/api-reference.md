# NimbusCloud REST API Reference

Base URL: `https://api.nimbuscloud.example/v1`

All requests must be authenticated with a bearer API key:
`Authorization: Bearer nbc_live_xxxxxxxxxxxx`

## Authentication

API keys are scoped to a workspace and carry one of three roles: `read`, `write` or `admin`.
Keys can be rotated from the dashboard. A rotated key is valid for a 24 hour grace period.

## Endpoints

### List buckets

`GET /buckets`

Returns all buckets in the workspace.

### Create a bucket

`POST /buckets`

Request body:

    { "name": "my-bucket", "region": "eu-west-1", "versioning": true }

The name must be 3 to 63 characters, lowercase, and DNS-compliant.

### Upload an object

`PUT /buckets/{bucket}/objects/{key}`

The body is the raw file content. Supported metadata headers include
`Content-Type`, `Cache-Control` and `x-nimbus-tags`.

### Generate a signed URL

`POST /buckets/{bucket}/objects/{key}/sign`

Request body:

    { "expires_in": 3600, "method": "GET" }

`expires_in` is in seconds and must not exceed 604800 (7 days).

### Delete an object

`DELETE /buckets/{bucket}/objects/{key}`

Deletion is idempotent: deleting a missing object still returns `204`.

## Rate limits

The management API allows 1,000 requests per minute per workspace. Exceeding the limit
returns HTTP `429` with a `Retry-After` header. The data plane is not rate limited.

## Error format

Errors return a JSON body:

    { "error": { "code": "bucket_not_found", "message": "No such bucket." } }

Common codes: `unauthorized`, `forbidden`, `bucket_not_found`, `quota_exceeded`,
`invalid_request`.
