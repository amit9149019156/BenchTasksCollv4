# Image Builder

requirement_ref: specs/requirements.md#R-288
developer: pia
branch: dev/pia/image-builder

## Goal
Deliver the Image Builder capability exactly as scoped by its requirement section.

## Required checks
- CHK-1: exposes the documented image-builder entry point with the public signature (weight 0.35)
- CHK-2: rejects malformed image-builder input without raising an uncaught error (weight 0.25)
- CHK-3: emits an audit record whenever image-builder finishes a run (weight 0.25)
- CHK-4: documents the image-builder usage contract in the bundled README (weight 0.15)
