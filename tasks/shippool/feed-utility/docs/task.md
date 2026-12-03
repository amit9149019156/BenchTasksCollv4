# Feed Utility

requirement_ref: specs/requirements.md#R-082
developer: blake_dev
branch: dev/blake_dev/feed-utility

## Goal
Deliver the Feed Utility capability exactly as scoped by its requirement section.

## Required checks
- CHK-1: exposes the documented feed-utility entry point with the public signature (weight 0.35)
- CHK-2: rejects malformed feed-utility input without raising an uncaught error (weight 0.25)
- CHK-3: emits an audit record whenever feed-utility finishes a run (weight 0.25)
- CHK-4: documents the feed-utility usage contract in the bundled README (weight 0.15)
