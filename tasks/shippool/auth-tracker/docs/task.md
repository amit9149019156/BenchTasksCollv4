# Auth Tracker

requirement_ref: specs/requirements.md#R-353
developer: avery-dev
branch: dev/avery-dev/auth-tracker

## Goal
Deliver the Auth Tracker capability exactly as scoped by its requirement section.

## Required checks
- CHK-1: exposes the documented auth-tracker entry point with the public signature (weight 0.35)
- CHK-2: rejects malformed auth-tracker input without raising an uncaught error (weight 0.25)
- CHK-3: emits an audit record whenever auth-tracker finishes a run (weight 0.25)
- CHK-4: documents the auth-tracker usage contract in the bundled README (weight 0.15)
