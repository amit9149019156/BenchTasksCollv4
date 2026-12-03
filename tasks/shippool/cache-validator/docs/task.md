# Cache Validator

requirement_ref: specs/requirements.md#R-071
developer: gio
branch: dev/gio/cache-validator

## Goal
Deliver the Cache Validator capability exactly as scoped by its requirement section.

## Required checks
- CHK-1: exposes the documented cache-validator entry point with the public signature (weight 0.35)
- CHK-2: rejects malformed cache-validator input without raising an uncaught error (weight 0.25)
- CHK-3: emits an audit record whenever cache-validator finishes a run (weight 0.25)
- CHK-4: documents the cache-validator usage contract in the bundled README (weight 0.15)
