# Audio Optimizer

requirement_ref: specs/requirements.md#R-017
developer: avery-dev
branch: dev/avery-dev/audio-optimizer

## Goal
Deliver the Audio Optimizer capability exactly as scoped by its requirement section.

## Required checks
- CHK-1: exposes the documented audio-optimizer entry point with the public signature (weight 0.35)
- CHK-2: rejects malformed audio-optimizer input without raising an uncaught error (weight 0.25)
- CHK-3: emits an audit record whenever audio-optimizer finishes a run (weight 0.25)
- CHK-4: documents the audio-optimizer usage contract in the bundled README (weight 0.15)
