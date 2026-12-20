# Configuration

The baseline needs no environment file. Use shell variables for source overrides and keep credentials out of version control.

## Precedence

The Python launcher reads its process environment. Compose interpolates shell values ahead of its local `.env` defaults. Python-only settings such as `TEST_HOOK` must be exported. An explicit artifact skips the reference build.

## Options

| Variable | Default | Effect |
| --- | --- | --- |
| `UI_PORT` | `80` | Change the development or release UI port on loopback. |
| `SERVER_IMAGE` | Pinned Audiobookshelf image | Replace the entire reference for a compatibility run. |
| `HARNESS_PROJECT` | `dev` or a random test suffix | Select a project using lowercase letters and digits. Reserve `dev` for interactive use and avoid `build`. |
| `KEEP_ON_FAILURE` | Unset | Set to `1` to keep a failed source test. |
| `TEST_HOOK` | Built-in assertions | Path to a self-contained Python file copied to the runner. |
| `COMPOSE_OVERRIDE` | Unset | Merge a second Compose file defining the integration. |

## Examples

Start a sandbox on an alternate port in PowerShell.

```powershell
$env:UI_PORT = "18090"
python harness.py up
python harness.py down
Remove-Item Env:UI_PORT
```

For a controlled version check, start from this known pin and change the entire value to the candidate tag and digest.

```bash
SERVER_IMAGE='ghcr.io/advplyr/audiobookshelf:2.39.0@sha256:2a75a62a6f03133ec03a9464f925269fb97c9ccc2d044a469641d79297cf10ed' python harness.py test
```

See [extension development](development.md) for artifact and test settings and [troubleshooting](troubleshooting.md) for failed projects.

## Credentials

Setup creates root and an active reader with download and update disabled. Progress requests use the reader's token. Only the seed service needs the setup secret. Never use production credentials. Do not upload `runtime/` or unsanitized server logs.
