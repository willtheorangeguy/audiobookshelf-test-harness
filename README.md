<!-- Logo -->
<h1 align="center">Audiobookshelf Test Harness</h1>

<!-- Tagline -->
<h4 align="center">Test a listening progress exporter with a chaptered book and a limited reader.</h4>

<!-- Badges -->
[![Issues](https://img.shields.io/github/issues/willtheorangeguy/audiobookshelf-test-harness)](https://github.com/willtheorangeguy/audiobookshelf-test-harness/issues)
[![Pull requests](https://img.shields.io/github/issues-pr/willtheorangeguy/audiobookshelf-test-harness)](https://github.com/willtheorangeguy/audiobookshelf-test-harness/pulls)
[![License](https://img.shields.io/github/license/willtheorangeguy/audiobookshelf-test-harness)](LICENSE.md)
[![Release](https://img.shields.io/github/v/release/willtheorangeguy/audiobookshelf-test-harness)](https://github.com/willtheorangeguy/audiobookshelf-test-harness/releases/latest)
[![integration](https://github.com/willtheorangeguy/audiobookshelf-test-harness/actions/workflows/integration.yml/badge.svg)](https://github.com/willtheorangeguy/audiobookshelf-test-harness/actions/workflows/integration.yml)
[![release](https://github.com/willtheorangeguy/audiobookshelf-test-harness/actions/workflows/release.yml/badge.svg)](https://github.com/willtheorangeguy/audiobookshelf-test-harness/actions/workflows/release.yml)
[![docs](https://github.com/willtheorangeguy/audiobookshelf-test-harness/actions/workflows/docs.yml/badge.svg)](https://github.com/willtheorangeguy/audiobookshelf-test-harness/actions/workflows/docs.yml)
[![docs-lint](https://github.com/willtheorangeguy/audiobookshelf-test-harness/actions/workflows/docs-lint.yml/badge.svg)](https://github.com/willtheorangeguy/audiobookshelf-test-harness/actions/workflows/docs-lint.yml)

<!-- Nav -->
[Key features](#key-features) · [Installation](#installation) · [Usage](#usage) · [Documentation](#documentation) · [Support](#support) · [Contributing](#contributing) · [License](#license)

## Key Features

- Read a limited user's saved position in a chaptered book.
- Generate an M4B with two chapters with FFmpeg.
- Replace the exporter and its assertions from a source checkout.
- Run two disposable projects concurrently with `python harness.py verify`.

## Installation

In an empty directory with Docker running Linux containers and Compose v2.20 or newer, download the pinned release stack.

```bash
curl -fL https://github.com/willtheorangeguy/audiobookshelf-test-harness/releases/download/v1.0.0/docker-compose.yml -o docker-compose.yml
```

## Usage

```bash
docker compose up -d
docker compose wait seed
docker compose run --rm --no-deps check
```

The reader sets Quiet Shore to three seconds out of twelve. The harness reads the position back, then the exporter requests the same progress independently. Both the library item ID and the position must match.

Run `docker compose down -v` to delete the sandbox and its test data.

## Documentation

[Documentation site](https://williamvdg.me/audiobookshelf-test-harness/) · [Source guide](docs/index.md) · [Installation](docs/installation.md) · [Usage](docs/usage.md) · [Configuration](docs/configuration.md) · [Troubleshooting](docs/troubleshooting.md)

## Support

File an [issue](https://github.com/willtheorangeguy/audiobookshelf-test-harness/issues/new/choose) with your server version and sanitized failure details.

## Contributing

Contributions welcome. See the org-wide [Contributing Guide](https://github.com/willtheorangeguy/.github/blob/main/CONTRIBUTING.md) and [Code of Conduct](https://github.com/willtheorangeguy/.github/blob/main/CODE_OF_CONDUCT.md).

## License

MIT — see [`LICENSE.md`](LICENSE.md). Upstream software retains its own terms.

## Credits

[Audiobookshelf](https://github.com/advplyr/audiobookshelf/tree/v2.39.0) supplies the server interface. FFmpeg generates the fixtures. See [upstream.json](upstream.json) for the exact versions.
