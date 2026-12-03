# Cache Tester

requirement_ref: specs/requirements.md#R-441
developer: ivan_dev
branch: dev/ivan_dev/cache-tester

## Goal
Deliver the Cache Tester capability exactly as scoped by its requirement section.

## Required checks
- CHK-1: exposes the documented cache-tester entry point with the public signature (weight 0.35)
- CHK-2: rejects malformed cache-tester input without raising an uncaught error (weight 0.25)
- CHK-3: emits an audit record whenever cache-tester finishes a run (weight 0.25)
- CHK-4: documents the cache-tester usage contract in the bundled README (weight 0.15)
