"""Deterministic URL canonicalizer stripping tracking query parameters."""
from __future__ import annotations

from urllib.parse import parse_qsl, urlencode, urlsplit, urlunsplit

TRACKING_PARAMS = {
    "fbclid", "gclid", "dclid", "msclkid", "mc_cid", "mc_eid", "igshid", "ref_src",
}


def canonicalize_url(raw_url: str) -> str:
    parts = urlsplit(raw_url.strip())
    scheme = (parts.scheme or "https").lower()
    host = (parts.hostname or "").lower()
    port = parts.port
    netloc = f"{host}:{port}" if port and not ((scheme == "http" and port == 80) or (scheme == "https" and port == 443)) else host
    kept_qs = [
        (k, v)
        for k, v in parse_qsl(parts.query, keep_blank_values=False)
        if not k.lower().startswith("utm_") and k.lower() not in TRACKING_PARAMS
    ]
    kept_qs.sort(key=lambda kv: (kv[0], kv[1]))
    path = parts.path or "/"
    if path != "/" and path.endswith("/"):
        path = path.rstrip("/")
    return urlunsplit((scheme, netloc, path, urlencode(kept_qs), ""))
