# Code Service

requirement_ref: specs/requirements.md#R-048
developer: pia
branch: dev/pia/code-service

## Goal
Deliver the Code Service capability exactly as scoped by its requirement section.

## Required checks
- CHK-1: exposes the documented code-service entry point with the public signature (weight 0.35)
- CHK-2: rejects malformed code-service input without raising an uncaught error (weight 0.25)
- CHK-3: emits an audit record whenever code-service finishes a run (weight 0.25)
- CHK-4: documents the code-service usage contract in the bundled README (weight 0.15)
