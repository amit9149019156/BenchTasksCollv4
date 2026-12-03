# Backup Builder

requirement_ref: specs/requirements.md#R-452
developer: dara
branch: dev/dara/backup-builder

## Goal
Deliver the Backup Builder capability exactly as scoped by its requirement section.

## Required checks
- CHK-1: exposes the documented backup-builder entry point with the public signature (weight 0.35)
- CHK-2: rejects malformed backup-builder input without raising an uncaught error (weight 0.25)
- CHK-3: emits an audit record whenever backup-builder finishes a run (weight 0.25)
- CHK-4: documents the backup-builder usage contract in the bundled README (weight 0.15)
