# Crypto Service

requirement_ref: specs/requirements.md#R-391
developer: gio
branch: dev/gio/crypto-service

## Goal
Deliver the Crypto Service capability exactly as scoped by its requirement section.

## Required checks
- CHK-1: exposes the documented crypto-service entry point with the public signature (weight 0.35)
- CHK-2: rejects malformed crypto-service input without raising an uncaught error (weight 0.25)
- CHK-3: emits an audit record whenever crypto-service finishes a run (weight 0.25)
- CHK-4: documents the crypto-service usage contract in the bundled README (weight 0.15)
