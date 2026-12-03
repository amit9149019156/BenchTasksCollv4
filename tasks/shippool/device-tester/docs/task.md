# Device Tester

requirement_ref: specs/requirements.md#R-302
developer: nora-dev
branch: dev/nora-dev/device-tester

## Goal
Deliver the Device Tester capability exactly as scoped by its requirement section.

## Required checks
- CHK-1: exposes the documented device-tester entry point with the public signature (weight 0.35)
- CHK-2: rejects malformed device-tester input without raising an uncaught error (weight 0.25)
- CHK-3: emits an audit record whenever device-tester finishes a run (weight 0.25)
- CHK-4: documents the device-tester usage contract in the bundled README (weight 0.15)
