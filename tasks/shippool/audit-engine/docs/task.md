# Audit Engine

requirement_ref: specs/requirements.md#R-196
developer: dara
branch: dev/dara/audit-engine

## Goal
Deliver the Audit Engine capability exactly as scoped by its requirement section.

## Required checks
- CHK-1: exposes the documented audit-engine entry point with the public signature (weight 0.35)
- CHK-2: rejects malformed audit-engine input without raising an uncaught error (weight 0.25)
- CHK-3: emits an audit record whenever audit-engine finishes a run (weight 0.25)
- CHK-4: documents the audit-engine usage contract in the bundled README (weight 0.15)
