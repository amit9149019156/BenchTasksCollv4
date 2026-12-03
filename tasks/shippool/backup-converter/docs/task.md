# Backup Converter

requirement_ref: specs/requirements.md#R-200
developer: hana-dev
branch: dev/hana-dev/backup-converter

## Goal
Deliver the Backup Converter capability exactly as scoped by its requirement section.

## Required checks
- CHK-1: exposes the documented backup-converter entry point with the public signature (weight 0.35)
- CHK-2: rejects malformed backup-converter input without raising an uncaught error (weight 0.25)
- CHK-3: emits an audit record whenever backup-converter finishes a run (weight 0.25)
- CHK-4: documents the backup-converter usage contract in the bundled README (weight 0.15)
