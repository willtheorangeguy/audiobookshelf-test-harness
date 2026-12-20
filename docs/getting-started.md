# Getting started

Run the published Audiobookshelf example without building a plugin or mounting your media.

## Prerequisites

Use Linux amd64 containers and Docker Compose with the `wait` command. Check the engine and plugin before downloading the stack.

```bash
docker version
docker compose version
docker compose wait --help
```

## Install

Run this in an empty folder. The download creates a single file named `docker-compose.yml`.

```bash
curl -fL https://github.com/willtheorangeguy/audiobookshelf-test-harness/releases/download/v1.0.0/docker-compose.yml -o docker-compose.yml
```

## First run

1. Start the project. The `init` container generates media and exits successfully before the server starts.

    ```bash
    docker compose up -d
    ```

2. Wait for indexing. The seed service must exit with code zero. Check `docker compose logs seed` if it fails.

    ```bash
    docker compose wait seed
    ```

3. Run the exporter. It prints the validated JSON record.

    ```bash
    docker compose run --rm --no-deps check
    ```

## What just happened

The reader sets Quiet Shore to three seconds out of twelve. The harness reads the position back, then the exporter requests the same progress independently. Both the library item ID and the position must match. IDs can change between runs.

## Next steps

[Inspect or remove the sandbox](deployment.md) or [run the full baseline](testing.md) to see the negative control.
