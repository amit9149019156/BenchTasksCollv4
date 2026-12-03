# Analytics Utility

requirement_ref: specs/requirements.md#R-118
developer: farah_dev
branch: dev/farah_dev/analytics-utility

## Goal
Deliver the Analytics Utility capability exactly as scoped by its requirement section.

## Required checks
- CHK-1: exposes the documented analytics-utility entry point with the public signature (weight 0.35)
- CHK-2: rejects malformed analytics-utility input without raising an uncaught error (weight 0.25)
- CHK-3: emits an audit record whenever analytics-utility finishes a run (weight 0.25)
- CHK-4: documents the analytics-utility usage contract in the bundled README (weight 0.15)
