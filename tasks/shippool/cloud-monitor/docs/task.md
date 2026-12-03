# Cloud Monitor

requirement_ref: specs/requirements.md#R-026
developer: jules
branch: dev/jules/cloud-monitor

## Goal
Deliver the Cloud Monitor capability exactly as scoped by its requirement section.

## Required checks
- CHK-1: exposes the documented cloud-monitor entry point with the public signature (weight 0.35)
- CHK-2: rejects malformed cloud-monitor input without raising an uncaught error (weight 0.25)
- CHK-3: emits an audit record whenever cloud-monitor finishes a run (weight 0.25)
- CHK-4: documents the cloud-monitor usage contract in the bundled README (weight 0.15)
