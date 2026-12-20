# API

The integration is a one-shot client. It reads the server API and writes `/client/result.json`. Run the [packaged check](getting-started.md) to exercise the interface.

## Server requests

The internal base URL is `http://server:80`. The reader uses a Bearer token. Only setup and scanning use the root account.

| Operation | Example from the baseline |
| --- | --- |
| `GET /status` | Check initialization and read the version. |
| `POST /init` | Supply newRoot on first startup. |
| `POST /login` | Obtain separate setup and reader tokens. |
| `POST /api/libraries` | Create Books with the /media folder. |
| `POST /api/users` | Create an active reader with library access. |
| `POST /api/libraries/{id}/scan` | Scan Books as root. |
| `GET /api/libraries/{id}/items` | Discover the item ID. |
| `GET /api/items/{id}?expanded=1` | Check the title and both chapters. |
| `PATCH /api/me/progress/{id}` | Set currentTime to 3 and progress to 0.25. |
| `GET /api/me/progress/{id}` | Read the saved reader position. |

## Expected result

The reader sets Quiet Shore to three seconds out of twelve. The harness reads the position back, then the exporter requests the same progress independently. Both the library item ID and the position must match. This example uses the IDs from the checked-in validation record.

```json
{
  "item": "fa773db0-f757-4873-8022-b953bfd9d4c5",
  "position": 3
}
```

Use the current [runner input](development.md) when writing an assertion. A successful HTTP response alone does not establish that the reference extension ran.
