import json
import sys
import urllib.parse

from ghapi import TOKEN, get

# daftar lokasi yang dicari, berhenti kalau jumlah akun sudah cukup
LOKASI = ["Indonesia", "Jakarta", "Bandung", "Yogyakarta", "Surabaya", "Medan", "Malang", "Semarang", "Makassar", "Aceh"]
batas = int(sys.argv[1]) if len(sys.argv) > 1 else 300
jeda = 2.5 if TOKEN else 7.0

akun = {}
for lokasi in LOKASI:
    for halaman in range(1, 11):
        if len(akun) >= batas:
            break
        q = urllib.parse.quote(f"location:{lokasi} type:user")
        url = f"https://api.github.com/search/users?q={q}&per_page=100&page={halaman}"
        data = get(url, jeda)
        items = (data or {}).get("items", [])
        if not items:
            break
        for u in items:
            if u.get("type") == "User":
                akun[u["login"]] = lokasi
        print(f"{lokasi} halaman {halaman}: total akun {len(akun)}", flush=True)
        if len(items) < 100:
            break

with open("data/users.jsonl", "w") as f:
    for login, lokasi in list(akun.items())[:batas]:
        f.write(json.dumps({"login": login, "lokasi": lokasi}) + "\n")
print("Selesai, akun tersimpan:", min(len(akun), batas))
