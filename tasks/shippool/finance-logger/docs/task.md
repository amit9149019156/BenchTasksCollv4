# Finance Logger

requirement_ref: specs/requirements.md#R-078
developer: nora-dev
branch: dev/nora-dev/finance-logger

## Goal
Deliver the Finance Logger capability exactly as scoped by its requirement section.

## Required checks
- CHK-1: exposes the documented finance-logger entry point with the public signature (weight 0.35)
- CHK-2: rejects malformed finance-logger input without raising an uncaught error (weight 0.25)
- CHK-3: emits an audit record whenever finance-logger finishes a run (weight 0.25)
- CHK-4: documents the finance-logger usage contract in the bundled README (weight 0.15)
