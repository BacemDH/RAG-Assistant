# NimbusCloud Security and Compliance

## Encryption

All objects are encrypted at rest with AES-256. Server-side encryption is enabled by
default and cannot be disabled. Encryption in transit uses TLS 1.2 or higher; TLS 1.0
and 1.1 are not supported.

Customer-managed keys (CMK) are available on the Business and Enterprise tiers. Keys are
stored in a FIPS 140-2 Level 3 hardware security module.

## Access control

Access is governed by workspace roles (`read`, `write`, `admin`) and by bucket policies.
Bucket policies are JSON documents evaluated with a deny-by-default rule. Cross-workspace
access requires an explicit policy grant and is logged.

## Compliance

NimbusCloud is certified for ISO 27001, SOC 2 Type II and GDPR. Data residency is
guaranteed per region. A Data Processing Agreement (DPA) is available on request.

## Audit logging

Every control-plane action is recorded in the audit log with the actor, timestamp, source
IP and affected resource. Audit logs are retained for 400 days and can be streamed to an
external SIEM via webhooks.

## Incident response

Security incidents are triaged within 1 hour. Confirmed breaches are disclosed to affected
workspaces within 72 hours, in line with GDPR Article 33.
