# Health Bridge

requirement_ref: specs/requirements.md#R-065
developer: avery-dev
branch: dev/avery-dev/health-bridge

## Goal
Deliver the Health Bridge capability exactly as scoped by its requirement section.

## Required checks
- CHK-1: exposes the documented health-bridge entry point with the public signature (weight 0.35)
- CHK-2: rejects malformed health-bridge input without raising an uncaught error (weight 0.25)
- CHK-3: emits an audit record whenever health-bridge finishes a run (weight 0.25)
- CHK-4: documents the health-bridge usage contract in the bundled README (weight 0.15)
