# canonical-url-clean

Strips tracking parameters (utm_*, fbclid, gclid) and normalizes URLs for deduplication.

## Overview

`canonical-url-clean` is a small, zero-dependency Python 3.10+ module designed to drop cleanly into backend services, CLI pipelines, and LLM/API integrations without pulling heavy framework dependencies.

## Quickstart

Copy `url_clean.py` into your project or install directly from source:

```bash
git clone https://github.com/letarimuse-forge89/canonical-url-clean.git
cd canonical-url-clean
python -m py_compile url_clean.py
```

Import `url_clean` in Python:

```python
import url_clean
```

## Requirements

- Python 3.10 or newer (standard library only)

## License

Released under the [MIT License](./LICENSE).
