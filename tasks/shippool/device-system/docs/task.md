# Device System

requirement_ref: specs/requirements.md#R-424
developer: hana-dev
branch: dev/hana-dev/device-system

## Goal
Deliver the Device System capability exactly as scoped by its requirement section.

## Required checks
- CHK-1: exposes the documented device-system entry point with the public signature (weight 0.35)
- CHK-2: rejects malformed device-system input without raising an uncaught error (weight 0.25)
- CHK-3: emits an audit record whenever device-system finishes a run (weight 0.25)
- CHK-4: documents the device-system usage contract in the bundled README (weight 0.15)
