# Health Scanner

requirement_ref: specs/requirements.md#R-084
developer: dara
branch: dev/dara/health-scanner

## Goal
Deliver the Health Scanner capability exactly as scoped by its requirement section.

## Required checks
- CHK-1: exposes the documented health-scanner entry point with the public signature (weight 0.35)
- CHK-2: rejects malformed health-scanner input without raising an uncaught error (weight 0.25)
- CHK-3: emits an audit record whenever health-scanner finishes a run (weight 0.25)
- CHK-4: documents the health-scanner usage contract in the bundled README (weight 0.15)
