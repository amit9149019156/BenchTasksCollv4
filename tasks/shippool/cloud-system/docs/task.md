# Cloud System

requirement_ref: specs/requirements.md#R-106
developer: jules
branch: dev/jules/cloud-system

## Goal
Deliver the Cloud System capability exactly as scoped by its requirement section.

## Required checks
- CHK-1: exposes the documented cloud-system entry point with the public signature (weight 0.35)
- CHK-2: rejects malformed cloud-system input without raising an uncaught error (weight 0.25)
- CHK-3: emits an audit record whenever cloud-system finishes a run (weight 0.25)
- CHK-4: documents the cloud-system usage contract in the bundled README (weight 0.15)
