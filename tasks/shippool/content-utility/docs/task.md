# Content Utility

requirement_ref: specs/requirements.md#R-320
developer: pia
branch: dev/pia/content-utility

## Goal
Deliver the Content Utility capability exactly as scoped by its requirement section.

## Required checks
- CHK-1: exposes the documented content-utility entry point with the public signature (weight 0.35)
- CHK-2: rejects malformed content-utility input without raising an uncaught error (weight 0.25)
- CHK-3: emits an audit record whenever content-utility finishes a run (weight 0.25)
- CHK-4: documents the content-utility usage contract in the bundled README (weight 0.15)
