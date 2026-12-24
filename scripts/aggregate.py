import json
import os
import subprocess
from collections import Counter
from datetime import datetime, timezone


def baris(path):
    return [json.loads(x) for x in open(path)] if os.path.exists(path) else []


users = baris("data/users.jsonl")
repos = baris("data/repos.jsonl")
fetch = baris("data/fetch_log.jsonl")
scan = baris("data/scan_log.jsonl")
ok = [s["repo"] for s in scan if s["status"] == "ok"]
gagal = [s for s in scan if s["status"] != "ok"]

dengan_temuan = 0
per_audit = Counter()
per_tingkat = Counter()
urutan = {"Informational": 0, "Low": 1, "Medium": 2, "High": 3}
for nama in ok:
    data = json.load(open(f"data/scan/{nama}.json"))
    if data:
        dengan_temuan += 1
    audit = {d["ident"] for d in data}
    per_audit.update(audit)
    if data:
        tertinggi = max((d["determinations"]["severity"] for d in data), key=lambda s: urutan.get(s, -1))
        per_tingkat[tertinggi] += 1


def persen(n, total):
    return f"{100 * n / total:.1f}%" if total else "-"


versi = subprocess.run(["uvx", "zizmor@1.33.1", "--version"], capture_output=True, text=True).stdout.strip()
n = len(ok)
punya_workflow = sum(1 for f in fetch if f["workflows"] > 0)
teks = [
    "# Ringkasan hasil (agregat, tanpa nama repo)",
    "",
    f"Dibuat: {datetime.now(timezone.utc):%Y-%m-%d %H:%M} UTC. Alat: {versi}, mode offline, tanpa konfigurasi dari repo yang dipindai.",
    "",
    "## Corong sampel",
    f"- Akun dari pencarian lokasi: {len(users)}",
    f"- Repo non-fork, tidak diarsipkan, aktif 12 bulan: {len(repos)}",
    f"- Repo yang punya berkas workflow: {punya_workflow}",
    f"- Repo berhasil dipindai: {n}",
    f"- Repo gagal dipindai: {len(gagal)}",
    "",
    "## Hasil",
    f"- Repo dengan minimal satu temuan: {dengan_temuan} dari {n} ({persen(dengan_temuan, n)})",
    "",
    "Tingkat tertinggi per repo:",
]
for t in ("High", "Medium", "Low", "Informational"):
    teks.append(f"- {t}: {per_tingkat[t]} ({persen(per_tingkat[t], n)})")
teks += ["", "Repo yang punya minimal satu temuan menurut jenis audit:"]
for nama, jumlah in per_audit.most_common():
    teks.append(f"- {nama}: {jumlah} ({persen(jumlah, n)})")
teks += [
    "",
    "## Batas yang wajib disebut",
    "- Sampel bukan acak: hanya akun yang mengisi lokasi Indonesia, maksimal 100 repo terbaru per akun.",
    "- Hanya repo publik dengan workflow. Hasil tidak mewakili seluruh ekosistem.",
    "- Mode offline: audit yang butuh data GitHub online tidak dijalankan.",
    "- Persentase belum dikoreksi dengan tingkat false positive.",
]
os.makedirs("results", exist_ok=True)
open("results/summary.md", "w").write("\n".join(teks) + "\n")
print("\n".join(teks))
