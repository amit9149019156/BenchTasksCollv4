# Content Builder

requirement_ref: specs/requirements.md#R-256
developer: pia
branch: dev/pia/content-builder

## Goal
Deliver the Content Builder capability exactly as scoped by its requirement section.

## Required checks
- CHK-1: exposes the documented content-builder entry point with the public signature (weight 0.35)
- CHK-2: rejects malformed content-builder input without raising an uncaught error (weight 0.25)
- CHK-3: emits an audit record whenever content-builder finishes a run (weight 0.25)
- CHK-4: documents the content-builder usage contract in the bundled README (weight 0.15)
