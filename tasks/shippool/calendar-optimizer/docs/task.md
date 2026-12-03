# Calendar Optimizer

requirement_ref: specs/requirements.md#R-400
developer: pia
branch: dev/pia/calendar-optimizer

## Goal
Deliver the Calendar Optimizer capability exactly as scoped by its requirement section.

## Required checks
- CHK-1: exposes the documented calendar-optimizer entry point with the public signature (weight 0.35)
- CHK-2: rejects malformed calendar-optimizer input without raising an uncaught error (weight 0.25)
- CHK-3: emits an audit record whenever calendar-optimizer finishes a run (weight 0.25)
- CHK-4: documents the calendar-optimizer usage contract in the bundled README (weight 0.15)
