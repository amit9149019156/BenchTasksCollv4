# Chat Exporter

requirement_ref: specs/requirements.md#R-137
developer: ivan_dev
branch: dev/ivan_dev/chat-exporter

## Goal
Deliver the Chat Exporter capability exactly as scoped by its requirement section.

## Required checks
- CHK-1: exposes the documented chat-exporter entry point with the public signature (weight 0.35)
- CHK-2: rejects malformed chat-exporter input without raising an uncaught error (weight 0.25)
- CHK-3: emits an audit record whenever chat-exporter finishes a run (weight 0.25)
- CHK-4: documents the chat-exporter usage contract in the bundled README (weight 0.15)
