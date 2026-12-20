# Architecture

## Overview

The launcher generates fixtures before scanning. It resolves live IDs from Audiobookshelf so a clean database can assign new keys on every run.

```mermaid
flowchart LR
    F[FFmpeg] --> V[(Media volume)]
    V -->|read only| S[Audiobookshelf]
    B[Bootstrap] -->|scan| S
    S -->|indexed IDs| C[Client state]
    P[Exporter] -->|read| S
    P -->|JSON file| T[Assertion]
    C --> T
```

## Components

### Fixture generator

The pinned FFmpeg 9.0.2-1 image supplies the tools. The generator writes synthetic media and checks it with ffprobe. The manifest names these files.

- `Ada Fern/Quiet Shore/Quiet Shore.m4b`

### Server and bootstrap

The server mounts media read-only. Bootstrap checks readiness, provisions missing state and polls for the fixtures. The setup service creates the library and reader. The exporter receives the reader token and cannot read the root secret mount.

### Reference extension

The reader sets Quiet Shore to three seconds out of twelve. The harness reads the position back, then the exporter requests the same progress independently. Both the library item ID and the position must match.

## Data flow

The source launcher builds before starting the server. Bootstrap writes the expected data and test credential under `/client`. The [reference check](api.md) uses the internal URL `http://server:80`. Compose resolves server by service name on the internal network. The development UI uses a separate relay bound to loopback.

## Directory layout

```text
bootstrap/      Readiness, setup and discovery
fixtures/       Manifest, generator and image definition
reference/      Exporter and replacement example
release/        Standalone image and Compose template
runtime/        Ignored per-project state
reports/        Local test evidence
```

Compare [configuration](configuration.md) before changing an image or mount.
