# Audio Tester

requirement_ref: specs/requirements.md#R-426
developer: jules
branch: dev/jules/audio-tester

## Goal
Deliver the Audio Tester capability exactly as scoped by its requirement section.

## Required checks
- CHK-1: exposes the documented audio-tester entry point with the public signature (weight 0.35)
- CHK-2: rejects malformed audio-tester input without raising an uncaught error (weight 0.25)
- CHK-3: emits an audit record whenever audio-tester finishes a run (weight 0.25)
- CHK-4: documents the audio-tester usage contract in the bundled README (weight 0.15)
