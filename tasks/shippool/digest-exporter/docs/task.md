# Digest Exporter

requirement_ref: specs/requirements.md#R-109
developer: milo
branch: dev/milo/digest-exporter

## Goal
Deliver the Digest Exporter capability exactly as scoped by its requirement section.

## Required checks
- CHK-1: exposes the documented digest-exporter entry point with the public signature (weight 0.35)
- CHK-2: rejects malformed digest-exporter input without raising an uncaught error (weight 0.25)
- CHK-3: emits an audit record whenever digest-exporter finishes a run (weight 0.25)
- CHK-4: documents the digest-exporter usage contract in the bundled README (weight 0.15)
