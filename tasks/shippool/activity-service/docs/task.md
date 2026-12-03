# Activity Service

requirement_ref: specs/requirements.md#R-115
developer: chen-dev
branch: dev/chen-dev/activity-service

## Goal
Deliver the Activity Service capability exactly as scoped by its requirement section.

## Required checks
- CHK-1: exposes the documented activity-service entry point with the public signature (weight 0.35)
- CHK-2: rejects malformed activity-service input without raising an uncaught error (weight 0.25)
- CHK-3: emits an audit record whenever activity-service finishes a run (weight 0.25)
- CHK-4: documents the activity-service usage contract in the bundled README (weight 0.15)
