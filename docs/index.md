# Readarr Test Harness

Turn off monitoring for a synthetic book in Readarr using an isolated Docker project.

## Key features

- Exercise Readarr 0.4.18.2805 against author, work, edition and text-only EPUB.
- Run your own adapter with the same disposable credentials and fixture manifest.
- Inspect the result after Docker removes the test volumes.

## Quick start

Use Python 3.12 and Docker with Linux containers and the Compose v2 command interface. From a [checkout or extracted release](installation.md), run the baseline.

```sh
python harness.py test
```

Amber Valley by Quartz Meadow becomes unmonitored. Its edition and generated electronic book (EPUB) remain available.

## Where to next

- [Follow the first run](getting-started.md) to locate the result.
- [Replace the reference extension](api.md) to test your integration.
- [Investigate a failure](troubleshooting.md) before resetting the project.

## Support

[File an issue](https://github.com/willtheorangeguy/readarr-test-harness/issues/new) with the runtime version and a redacted error.
