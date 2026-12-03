# Analytics Converter

requirement_ref: specs/requirements.md#R-154
developer: jules
branch: dev/jules/analytics-converter

## Goal
Deliver the Analytics Converter capability exactly as scoped by its requirement section.

## Required checks
- CHK-1: exposes the documented analytics-converter entry point with the public signature (weight 0.35)
- CHK-2: rejects malformed analytics-converter input without raising an uncaught error (weight 0.25)
- CHK-3: emits an audit record whenever analytics-converter finishes a run (weight 0.25)
- CHK-4: documents the analytics-converter usage contract in the bundled README (weight 0.15)
