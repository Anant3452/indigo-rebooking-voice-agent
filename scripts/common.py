"""Shared helpers. Standard library only."""
import json, os, re, ssl, urllib.error, urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BOLNA = "https://api.bolna.ai"
# python.org builds on macOS ship without root certificates; use the system file when it exists.
_CA = "/etc/ssl/cert.pem"
TLS = ssl.create_default_context(cafile=_CA if os.path.exists(_CA) else None)


def env():
    values = dict(os.environ)
    path = ROOT / ".env"
    if path.exists():
        for line in path.read_text().splitlines():
            if "=" in line and not line.lstrip().startswith("#"):
                key, value = line.split("=", 1)
                values[key.strip()] = value.strip().strip("\"'")
    return values


def need(values, *names):
    missing = [n for n in names if not values.get(n) or "XXXX" in values[n]]
    if missing:
        raise SystemExit("Fill these in .env first: " + ", ".join(missing))


def fill(text, values):
    return re.sub(r"\$\{(\w+)\}", lambda m: values[m.group(1)], text)


def http(method, url, token, body=None):
    """Return (status, parsed JSON or text)."""
    data = json.dumps(body).encode() if body is not None else None
    headers = {"Authorization": f"Bearer {token}", "Content-Type": "application/json", "User-Agent": "voice-agent-script"}
    req = urllib.request.Request(url, data=data, method=method, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=30, context=TLS) as res:
            status, raw = res.status, res.read().decode()
    except urllib.error.HTTPError as err:
        status, raw = err.code, err.read().decode()
    try:
        return status, json.loads(raw)
    except ValueError:
        return status, raw
