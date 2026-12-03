# Device Service

requirement_ref: specs/requirements.md#R-301
developer: milo
branch: dev/milo/device-service

## Goal
Deliver the Device Service capability exactly as scoped by its requirement section.

## Required checks
- CHK-1: exposes the documented device-service entry point with the public signature (weight 0.35)
- CHK-2: rejects malformed device-service input without raising an uncaught error (weight 0.25)
- CHK-3: emits an audit record whenever device-service finishes a run (weight 0.25)
- CHK-4: documents the device-service usage contract in the bundled README (weight 0.15)
