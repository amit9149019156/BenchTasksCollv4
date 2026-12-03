# Graph Converter

requirement_ref: specs/requirements.md#R-021
developer: eli-dev
branch: dev/eli-dev/graph-converter

## Goal
Deliver the Graph Converter capability exactly as scoped by its requirement section.

## Required checks
- CHK-1: exposes the documented graph-converter entry point with the public signature (weight 0.35)
- CHK-2: rejects malformed graph-converter input without raising an uncaught error (weight 0.25)
- CHK-3: emits an audit record whenever graph-converter finishes a run (weight 0.25)
- CHK-4: documents the graph-converter usage contract in the bundled README (weight 0.15)
