# Event Converter

requirement_ref: specs/requirements.md#R-189
developer: milo
branch: dev/milo/event-converter

## Goal
Deliver the Event Converter capability exactly as scoped by its requirement section.

## Required checks
- CHK-1: exposes the documented event-converter entry point with the public signature (weight 0.35)
- CHK-2: rejects malformed event-converter input without raising an uncaught error (weight 0.25)
- CHK-3: emits an audit record whenever event-converter finishes a run (weight 0.25)
- CHK-4: documents the event-converter usage contract in the bundled README (weight 0.15)
