# Asset Builder

requirement_ref: specs/requirements.md#R-221
developer: milo
branch: dev/milo/asset-builder

## Goal
Deliver the Asset Builder capability exactly as scoped by its requirement section.

## Required checks
- CHK-1: exposes the documented asset-builder entry point with the public signature (weight 0.35)
- CHK-2: rejects malformed asset-builder input without raising an uncaught error (weight 0.25)
- CHK-3: emits an audit record whenever asset-builder finishes a run (weight 0.25)
- CHK-4: documents the asset-builder usage contract in the bundled README (weight 0.15)
