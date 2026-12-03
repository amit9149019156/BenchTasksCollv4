# Contact Optimizer

requirement_ref: specs/requirements.md#R-377
developer: ivan_dev
branch: dev/ivan_dev/contact-optimizer

## Goal
Deliver the Contact Optimizer capability exactly as scoped by its requirement section.

## Required checks
- CHK-1: exposes the documented contact-optimizer entry point with the public signature (weight 0.35)
- CHK-2: rejects malformed contact-optimizer input without raising an uncaught error (weight 0.25)
- CHK-3: emits an audit record whenever contact-optimizer finishes a run (weight 0.25)
- CHK-4: documents the contact-optimizer usage contract in the bundled README (weight 0.15)
