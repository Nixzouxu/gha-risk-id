import json
import os
import time
import urllib.error
import urllib.request

TOKEN = os.environ.get("GH_TOKEN", "")
if not TOKEN:
    raise SystemExit("GH_TOKEN belum diisi. Lihat langkah token di panduan.")


def get(url, pause=0.0):
    # satu permintaan GET ke API GitHub, menunggu sendiri kalau kena batas
    for _ in range(6):
        req = urllib.request.Request(url)
        req.add_header("Accept", "application/vnd.github+json")
        req.add_header("User-Agent", "gha-risk-id-research")
        if TOKEN:
            req.add_header("Authorization", "Bearer " + TOKEN)
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                body = json.load(r)
            time.sleep(pause)
            return body
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return None
            if e.code in (403, 429):
                tunggu = int(e.headers.get("Retry-After") or 0)
                reset = e.headers.get("X-RateLimit-Reset")
                if tunggu == 0 and reset and e.headers.get("X-RateLimit-Remaining") == "0":
                    tunggu = max(int(reset) - int(time.time()), 0) + 2
                if tunggu == 0:
                    tunggu = 60
                if tunggu > 3700:
                    raise SystemExit("Batas API terlalu lama, coba lagi nanti")
                print(f"Menunggu {tunggu} detik karena batas API", flush=True)
                time.sleep(tunggu)
                continue
            if e.code >= 500:
                time.sleep(5)
                continue
            raise
        except (urllib.error.URLError, TimeoutError):
            time.sleep(5)
    raise SystemExit("Gagal setelah beberapa percobaan: " + url)
