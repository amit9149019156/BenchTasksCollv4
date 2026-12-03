# Device Parser

requirement_ref: specs/requirements.md#R-312
developer: hana-dev
branch: dev/hana-dev/device-parser

## Goal
Deliver the Device Parser capability exactly as scoped by its requirement section.

## Required checks
- CHK-1: exposes the documented device-parser entry point with the public signature (weight 0.35)
- CHK-2: rejects malformed device-parser input without raising an uncaught error (weight 0.25)
- CHK-3: emits an audit record whenever device-parser finishes a run (weight 0.25)
- CHK-4: documents the device-parser usage contract in the bundled README (weight 0.15)
