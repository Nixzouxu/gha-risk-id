import json
import os
import subprocess

VERSI = "1.33.1"
os.makedirs("data/scan", exist_ok=True)
sudah = set()
if os.path.exists("data/scan_log.jsonl"):
    sudah = {json.loads(x)["repo"] for x in open("data/scan_log.jsonl")}

folders = sorted(os.listdir("data/workflows")) if os.path.isdir("data/workflows") else []
with open("data/scan_log.jsonl", "a") as log:
    for i, nama in enumerate(folders, 1):
        if nama in sudah:
            continue
        hasil = subprocess.run(
            ["uvx", f"zizmor@{VERSI}", "--offline", "--no-config", "--no-progress", "--format", "json", "data/workflows/" + nama],
            capture_output=True,
            text=True,
        )
        # kode 0 berarti tidak ada temuan, 10 sampai 14 berarti ada temuan, selain itu gagal
        if hasil.returncode == 0 or 10 <= hasil.returncode <= 14:
            open(f"data/scan/{nama}.json", "w").write(hasil.stdout or "[]")
            log.write(json.dumps({"repo": nama, "status": "ok"}) + "\n")
        else:
            log.write(json.dumps({"repo": nama, "status": "gagal", "kode": hasil.returncode, "pesan": hasil.stderr[-300:]}) + "\n")
        log.flush()
        if i % 25 == 0:
            print(f"{i} dari {len(folders)} repo dipindai", flush=True)
print("Selesai")
