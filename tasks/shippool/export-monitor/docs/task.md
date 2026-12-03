# Export Monitor

requirement_ref: specs/requirements.md#R-328
developer: hana-dev
branch: dev/hana-dev/export-monitor

## Goal
Deliver the Export Monitor capability exactly as scoped by its requirement section.

## Required checks
- CHK-1: exposes the documented export-monitor entry point with the public signature (weight 0.35)
- CHK-2: rejects malformed export-monitor input without raising an uncaught error (weight 0.25)
- CHK-3: emits an audit record whenever export-monitor finishes a run (weight 0.25)
- CHK-4: documents the export-monitor usage contract in the bundled README (weight 0.15)
