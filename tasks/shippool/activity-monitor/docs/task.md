# Activity Monitor

requirement_ref: specs/requirements.md#R-398
developer: nora-dev
branch: dev/nora-dev/activity-monitor

## Goal
Deliver the Activity Monitor capability exactly as scoped by its requirement section.

## Required checks
- CHK-1: exposes the documented activity-monitor entry point with the public signature (weight 0.35)
- CHK-2: rejects malformed activity-monitor input without raising an uncaught error (weight 0.25)
- CHK-3: emits an audit record whenever activity-monitor finishes a run (weight 0.25)
- CHK-4: documents the activity-monitor usage contract in the bundled README (weight 0.15)
