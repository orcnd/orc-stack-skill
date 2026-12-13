#!/usr/bin/env python3
"""Convert a raster image to SVG with Baidu Unlimited-SVG on fal.ai (endpoint baidu/unlimited-svg).

Usage: fal_unlimited_svg.py IN.png OUT.svg [--temperature 0.2] [--max-tokens 30720] [--seed N]
Needs FAL_KEY in the environment. Standard library only. The image is sent as a data URI.
Temperature: 0-0.3 for logos, icons, CAD, charts, diagrams; 0.5-0.8 for photos and shaded art.
"""
import argparse, base64, json, mimetypes, os, sys, urllib.request

ENDPOINT = "https://fal.run/baidu/unlimited-svg"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("image")
    ap.add_argument("out")
    ap.add_argument("--temperature", type=float, default=0.2)
    ap.add_argument("--max-tokens", type=int, default=30720)
    ap.add_argument("--seed", type=int)
    a = ap.parse_args()
    key = os.environ.get("FAL_KEY")
    if not key:
        sys.exit("FAL_KEY is not set. Get a key at fal.ai, export FAL_KEY=..., or use the local vLLM path "
                 "or the vtracer/potrace fallback (see references/unlimited-svg.md).")
    mime = mimetypes.guess_type(a.image)[0] or "image/png"
    data = base64.b64encode(open(a.image, "rb").read()).decode()
    body = {"image_url": f"data:{mime};base64,{data}", "temperature": a.temperature,
            "max_tokens": a.max_tokens, "sync_mode": True}
    if a.seed is not None:
        body["seed"] = a.seed
    req = urllib.request.Request(ENDPOINT, data=json.dumps(body).encode(), method="POST",
                                 headers={"Authorization": f"Key {key}", "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=600) as r:
        res = json.load(r)
    url = (res.get("image") or {}).get("url", "")
    if url.startswith("data:"):
        head, payload = url.split(",", 1)
        svg = base64.b64decode(payload) if ";base64" in head else urllib.parse.unquote(payload).encode()
    else:
        with urllib.request.urlopen(url, timeout=120) as r:
            svg = r.read()
    text = svg.decode("utf-8", "replace")
    if "<svg" not in text or "</svg>" not in text:
        sys.exit(f"Output is not a complete SVG (truncated?). Raise --max-tokens. output_tokens={res.get('output_tokens')}")
    open(a.out, "w").write(text)
    print(f"wrote {a.out} output_tokens={res.get('output_tokens')} seed={res.get('seed')}")


if __name__ == "__main__":
    import urllib.parse  # noqa: F401  (used for non-base64 data URIs)
    main()
