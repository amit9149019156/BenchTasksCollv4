# Image Logger

requirement_ref: specs/requirements.md#R-032
developer: pia
branch: dev/pia/image-logger

## Goal
Deliver the Image Logger capability exactly as scoped by its requirement section.

## Required checks
- CHK-1: exposes the documented image-logger entry point with the public signature (weight 0.35)
- CHK-2: rejects malformed image-logger input without raising an uncaught error (weight 0.25)
- CHK-3: emits an audit record whenever image-logger finishes a run (weight 0.25)
- CHK-4: documents the image-logger usage contract in the bundled README (weight 0.15)
