# Api Utility

requirement_ref: specs/requirements.md#R-289
developer: avery-dev
branch: dev/avery-dev/api-utility

## Goal
Deliver the Api Utility capability exactly as scoped by its requirement section.

## Required checks
- CHK-1: exposes the documented api-utility entry point with the public signature (weight 0.35)
- CHK-2: rejects malformed api-utility input without raising an uncaught error (weight 0.25)
- CHK-3: emits an audit record whenever api-utility finishes a run (weight 0.25)
- CHK-4: documents the api-utility usage contract in the bundled README (weight 0.15)
