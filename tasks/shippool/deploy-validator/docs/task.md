# Deploy Validator

requirement_ref: specs/requirements.md#R-076
developer: lina_dev
branch: dev/lina_dev/deploy-validator

## Goal
Deliver the Deploy Validator capability exactly as scoped by its requirement section.

## Required checks
- CHK-1: exposes the documented deploy-validator entry point with the public signature (weight 0.35)
- CHK-2: rejects malformed deploy-validator input without raising an uncaught error (weight 0.25)
- CHK-3: emits an audit record whenever deploy-validator finishes a run (weight 0.25)
- CHK-4: documents the deploy-validator usage contract in the bundled README (weight 0.15)
