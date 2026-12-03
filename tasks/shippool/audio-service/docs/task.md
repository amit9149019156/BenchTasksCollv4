# Audio Service

requirement_ref: specs/requirements.md#R-446
developer: nora-dev
branch: dev/nora-dev/audio-service

## Goal
Deliver the Audio Service capability exactly as scoped by its requirement section.

## Required checks
- CHK-1: exposes the documented audio-service entry point with the public signature (weight 0.35)
- CHK-2: rejects malformed audio-service input without raising an uncaught error (weight 0.25)
- CHK-3: emits an audit record whenever audio-service finishes a run (weight 0.25)
- CHK-4: documents the audio-service usage contract in the bundled README (weight 0.15)
