# NimbusCloud Platform Overview

NimbusCloud is a managed object storage and file delivery platform for modern applications.
It exposes an S3-compatible API, a REST management API, and official SDKs for Python,
JavaScript, Go and Java.

## Core concepts

- **Workspace**: the top-level tenant container. Every resource belongs to exactly one workspace.
- **Bucket**: a named collection of objects within a workspace. Bucket names are globally unique.
- **Object**: a stored file together with its metadata. Objects are addressed by key.
- **Edge Node**: a regional cache that serves objects closer to end users.

## Regions

NimbusCloud operates in the following regions: `eu-west-1` (Paris), `us-east-1` (Virginia),
`ap-southeast-1` (Singapore) and `sa-east-1` (Sao Paulo). Data does not leave its region
unless cross-region replication is explicitly enabled.

## Free tier

New workspaces receive 5 GB of storage and 20 GB of monthly egress for free for the first
90 days. After that, usage is billed according to the pricing plan in `pricing.md`.

## Service Level Agreement

The storage availability target is 99.99% per calendar month. The delivery network target
is 99.9%. Credits are automatically applied when these targets are missed.
