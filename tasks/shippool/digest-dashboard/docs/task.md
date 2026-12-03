# Digest Dashboard

requirement_ref: specs/requirements.md#R-461
developer: milo
branch: dev/milo/digest-dashboard

## Goal
Deliver the Digest Dashboard capability exactly as scoped by its requirement section.

## Required checks
- CHK-1: exposes the documented digest-dashboard entry point with the public signature (weight 0.35)
- CHK-2: rejects malformed digest-dashboard input without raising an uncaught error (weight 0.25)
- CHK-3: emits an audit record whenever digest-dashboard finishes a run (weight 0.25)
- CHK-4: documents the digest-dashboard usage contract in the bundled README (weight 0.15)
