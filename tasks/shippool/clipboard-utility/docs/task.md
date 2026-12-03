# Clipboard Utility

requirement_ref: specs/requirements.md#R-170
developer: jules
branch: dev/jules/clipboard-utility

## Goal
Deliver the Clipboard Utility capability exactly as scoped by its requirement section.

## Required checks
- CHK-1: exposes the documented clipboard-utility entry point with the public signature (weight 0.35)
- CHK-2: rejects malformed clipboard-utility input without raising an uncaught error (weight 0.25)
- CHK-3: emits an audit record whenever clipboard-utility finishes a run (weight 0.25)
- CHK-4: documents the clipboard-utility usage contract in the bundled README (weight 0.15)
