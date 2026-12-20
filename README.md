<h1 align="center">Readarr Test Harness</h1>
<h4 align="center">Turn off monitoring for a synthetic book in Readarr using an isolated Docker project.</h4>

[![Issues](https://img.shields.io/github/issues/willtheorangeguy/readarr-test-harness)](https://github.com/willtheorangeguy/readarr-test-harness/issues)
[![Pull requests](https://img.shields.io/github/issues-pr/willtheorangeguy/readarr-test-harness)](https://github.com/willtheorangeguy/readarr-test-harness/pulls)
[![License](https://img.shields.io/github/license/willtheorangeguy/readarr-test-harness)](LICENSE.md)
[![Release](https://img.shields.io/github/v/release/willtheorangeguy/readarr-test-harness)](https://github.com/willtheorangeguy/readarr-test-harness/releases)
[![test](https://github.com/willtheorangeguy/readarr-test-harness/actions/workflows/test.yml/badge.svg)](https://github.com/willtheorangeguy/readarr-test-harness/actions/workflows/test.yml)
[![release](https://github.com/willtheorangeguy/readarr-test-harness/actions/workflows/release.yml/badge.svg)](https://github.com/willtheorangeguy/readarr-test-harness/actions/workflows/release.yml)
[![docs](https://github.com/willtheorangeguy/readarr-test-harness/actions/workflows/docs.yml/badge.svg)](https://github.com/willtheorangeguy/readarr-test-harness/actions/workflows/docs.yml)
[![docs-lint](https://github.com/willtheorangeguy/readarr-test-harness/actions/workflows/docs-lint.yml/badge.svg)](https://github.com/willtheorangeguy/readarr-test-harness/actions/workflows/docs-lint.yml)

[Installation](#installation) · [Usage](#usage) · [Documentation](#documentation) · [Support](#support) · [Contributing](#contributing) · [License](#license)

## Key Features

- Run Readarr 0.4.18.2805 on Linux amd64.
- Seed a fictional catalog with author, work, edition and text-only EPUB.
- Turn off monitoring for a synthetic book in Readarr.
- Check the effect before and after starting the extension.
- Collect test results and filtered logs in `artifacts/`.

## Installation

Use Python 3.12 and Docker with Linux containers and the Compose v2 command interface.

```sh
git clone https://github.com/willtheorangeguy/readarr-test-harness.git
cd readarr-test-harness
```

## Usage

```sh
python harness.py test
```

Amber Valley by Quartz Meadow becomes unmonitored. Its edition and generated electronic book (EPUB) remain available.

## Documentation

[Documentation site](https://williamvdg.me/readarr-test-harness/) · [Installation](docs/installation.md) · [Usage](docs/usage.md) · [Configuration](docs/configuration.md) · [Troubleshooting](docs/troubleshooting.md)

## Support

Open a [GitHub Discussion](https://github.com/willtheorangeguy/readarr-test-harness/discussions/new) or file an [issue](https://github.com/willtheorangeguy/readarr-test-harness/issues/new/choose).

## Contributing
Contributions welcome. See the org-wide [Contributing Guide](https://github.com/willtheorangeguy/.github/blob/main/CONTRIBUTING.md) and [Code of Conduct](https://github.com/willtheorangeguy/.github/blob/main/CODE_OF_CONDUCT.md).

## License
MIT — see [`LICENSE.md`](LICENSE.md).
