# Billing Service

requirement_ref: specs/requirements.md#R-249
developer: ivan_dev
branch: dev/ivan_dev/billing-service

## Goal
Deliver the Billing Service capability exactly as scoped by its requirement section.

## Required checks
- CHK-1: exposes the documented billing-service entry point with the public signature (weight 0.35)
- CHK-2: rejects malformed billing-service input without raising an uncaught error (weight 0.25)
- CHK-3: emits an audit record whenever billing-service finishes a run (weight 0.25)
- CHK-4: documents the billing-service usage contract in the bundled README (weight 0.15)
