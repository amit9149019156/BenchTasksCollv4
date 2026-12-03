# File System

requirement_ref: specs/requirements.md#R-359
developer: gio
branch: dev/gio/file-system

## Goal
Deliver the File System capability exactly as scoped by its requirement section.

## Required checks
- CHK-1: exposes the documented file-system entry point with the public signature (weight 0.35)
- CHK-2: rejects malformed file-system input without raising an uncaught error (weight 0.25)
- CHK-3: emits an audit record whenever file-system finishes a run (weight 0.25)
- CHK-4: documents the file-system usage contract in the bundled README (weight 0.15)
