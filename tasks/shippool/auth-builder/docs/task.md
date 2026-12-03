# Auth Builder

requirement_ref: specs/requirements.md#R-480
developer: pia
branch: dev/pia/auth-builder

## Goal
Deliver the Auth Builder capability exactly as scoped by its requirement section.

## Required checks
- CHK-1: exposes the documented auth-builder entry point with the public signature (weight 0.35)
- CHK-2: rejects malformed auth-builder input without raising an uncaught error (weight 0.25)
- CHK-3: emits an audit record whenever auth-builder finishes a run (weight 0.25)
- CHK-4: documents the auth-builder usage contract in the bundled README (weight 0.15)
