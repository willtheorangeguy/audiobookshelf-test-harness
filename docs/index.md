# Audiobookshelf Test Harness

Test a listening progress exporter with a chaptered book and a limited reader. Use the packaged check to inspect a working example or run the source suite before changing your own integration.

## Key features

- Read a limited user's saved position in a chaptered book.
- Generate an M4B with two chapters with FFmpeg.
- Replace the exporter and its assertions from a source checkout.
- Run two disposable projects concurrently with `python harness.py verify`.

## Quick start

From a [prepared source checkout](installation.md), run the baseline.

```bash
python harness.py test
```

The reader sets Quiet Shore to three seconds out of twelve. The harness reads the position back, then the exporter requests the same progress independently. Both the library item ID and the position must match.

## Where to next

<div class="wt-grid" markdown>

[:material-rocket-launch: **Getting started**<br>Run the published example](getting-started.md){ .wt-card }

[:material-tune: **Configuration**<br>Choose a port, build or project](configuration.md){ .wt-card }

[:material-code-tags: **Extension development**<br>Substitute your own code](development.md){ .wt-card }

[:material-test-tube: **Testing**<br>Interpret a failed control](testing.md){ .wt-card }

</div>

## Support

Check [troubleshooting](troubleshooting.md) before [opening an issue](https://github.com/willtheorangeguy/audiobookshelf-test-harness/issues). Remove credentials and private URLs from evidence.
