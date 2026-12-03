# Activity Validator

requirement_ref: specs/requirements.md#R-375
developer: gio
branch: dev/gio/activity-validator

## Goal
Deliver the Activity Validator capability exactly as scoped by its requirement section.

## Required checks
- CHK-1: exposes the documented activity-validator entry point with the public signature (weight 0.35)
- CHK-2: rejects malformed activity-validator input without raising an uncaught error (weight 0.25)
- CHK-3: emits an audit record whenever activity-validator finishes a run (weight 0.25)
- CHK-4: documents the activity-validator usage contract in the bundled README (weight 0.15)
