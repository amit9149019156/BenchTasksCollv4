# Crypto Exporter

requirement_ref: specs/requirements.md#R-284
developer: lina_dev
branch: dev/lina_dev/crypto-exporter

## Goal
Deliver the Crypto Exporter capability exactly as scoped by its requirement section.

## Required checks
- CHK-1: exposes the documented crypto-exporter entry point with the public signature (weight 0.35)
- CHK-2: rejects malformed crypto-exporter input without raising an uncaught error (weight 0.25)
- CHK-3: emits an audit record whenever crypto-exporter finishes a run (weight 0.25)
- CHK-4: documents the crypto-exporter usage contract in the bundled README (weight 0.15)
