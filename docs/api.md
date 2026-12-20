# Extension API

The application programming interface (API) is reachable at `http://app:8787/api/v1/` inside Compose. Use the `X-Api-Key` header for authenticated requests. The server assigns identifiers at runtime.

## Read the fixture

The container receives `APP_URL` for the server origin, `APP_API_KEY_FILE` for the generated key, `FIXTURE_MANIFEST` for the JSON fixture and `OUTPUT_DIR` for output. The manifest contains book, author, edition, file. The extension receives the exchange volume without a library or server config mount.

Save this check in the project directory. The bundled client adds the API path and header.

```python title="check.py"
from client import api, manifest
import json

fixture = json.loads(manifest.read_text())
assert fixture
print(api("system/status")["version"])
```

```sh
make test EXTENSION_RUNNER=alternate.py ASSERTION_HOOK=check.py
```

Expected output from this hook follows.

```text
0.4.18.2805
```

This example only checks connectivity. Replace the hook with an assertion about your extension's output. With no hook, the runner checks the reference effect.

## Reference behavior

Readarr is retired. The sidecar uses PUT book/monitor and checks the persisted monitoring state. The book-file API exposes bookId. The edition is checked through foreignEditionId.

## Replace the adapter

```sh
make test EXTENSION_RUNNER=local/my_adapter.py ASSERTION_HOOK=local/check.py
make test EXTENSION_OVERRIDE=local/compose.yaml
```

Supply the local files first. An override can change the `extension` image or command. Keep the inherited exchange volume and internal network. Use trusted code only. The host executes build hooks with your permissions.
