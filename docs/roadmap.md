# Scope and limitations

## Compatibility

The pinned server identifies itself as Audiobookshelf 2.39.0. The reference interface is `REST v2.39.0`. The registry advertises Linux targets `amd64 arm64`. The recorded run used x86_64 and the release workflow builds for Linux amd64. Other targets have no recorded validation here.

## Project isolation

Interactive source checkouts of this repository share the default Compose project on the same Docker engine. Their local credentials can differ. Running reset from one checkout can remove the other's volumes. Use automatic test names for parallel tests and [explicit release project names](deployment.md) for side-by-side inspection.

## Coverage boundary

The exporter reads a single reader's progress. It does not test a native plugin or multiple concurrent listeners. Review [configuration](configuration.md) before testing another release.
