# Export Engine

requirement_ref: specs/requirements.md#R-185
developer: ivan_dev
branch: dev/ivan_dev/export-engine

## Goal
Deliver the Export Engine capability exactly as scoped by its requirement section.

## Required checks
- CHK-1: exposes the documented export-engine entry point with the public signature (weight 0.35)
- CHK-2: rejects malformed export-engine input without raising an uncaught error (weight 0.25)
- CHK-3: emits an audit record whenever export-engine finishes a run (weight 0.25)
- CHK-4: documents the export-engine usage contract in the bundled README (weight 0.15)
