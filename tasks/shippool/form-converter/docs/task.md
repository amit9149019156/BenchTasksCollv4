# Form Converter

requirement_ref: specs/requirements.md#R-378
developer: jules
branch: dev/jules/form-converter

## Goal
Deliver the Form Converter capability exactly as scoped by its requirement section.

## Required checks
- CHK-1: exposes the documented form-converter entry point with the public signature (weight 0.35)
- CHK-2: rejects malformed form-converter input without raising an uncaught error (weight 0.25)
- CHK-3: emits an audit record whenever form-converter finishes a run (weight 0.25)
- CHK-4: documents the form-converter usage contract in the bundled README (weight 0.15)
