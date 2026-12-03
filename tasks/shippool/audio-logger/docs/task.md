# Audio Logger

requirement_ref: specs/requirements.md#R-412
developer: lina_dev
branch: dev/lina_dev/audio-logger

## Goal
Deliver the Audio Logger capability exactly as scoped by its requirement section.

## Required checks
- CHK-1: exposes the documented audio-logger entry point with the public signature (weight 0.35)
- CHK-2: rejects malformed audio-logger input without raising an uncaught error (weight 0.25)
- CHK-3: emits an audit record whenever audio-logger finishes a run (weight 0.25)
- CHK-4: documents the audio-logger usage contract in the bundled README (weight 0.15)
