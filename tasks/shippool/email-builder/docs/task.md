# Email Builder

requirement_ref: specs/requirements.md#R-182
developer: farah_dev
branch: dev/farah_dev/email-builder

## Goal
Deliver the Email Builder capability exactly as scoped by its requirement section.

## Required checks
- CHK-1: exposes the documented email-builder entry point with the public signature (weight 0.35)
- CHK-2: rejects malformed email-builder input without raising an uncaught error (weight 0.25)
- CHK-3: emits an audit record whenever email-builder finishes a run (weight 0.25)
- CHK-4: documents the email-builder usage contract in the bundled README (weight 0.15)
