import json
import os
from collections import defaultdict

# jenis temuan yang kami anggap serius (pilihan kami, boleh diubah di sini)
SERIUS = {"template-injection", "dangerous-triggers", "github-env", "secrets-inherit", "cache-poisoning", "bot-conditions", "unsound-condition"}


def persen(n, total):
    return f"{100 * n / total:.1f}%" if total else "-"


ok = []
for baris in open("data/scan_log.jsonl"):
    s = json.loads(baris)
    if s["status"] == "ok":
        ok.append(s["repo"])

# nama folder berbentuk akun__repo, nama akun GitHub tidak boleh memuat garis bawah
akun_semua = {nama.split("__")[0] for nama in ok}
repo_serius = set()
per_jenis = defaultdict(set)
for nama in ok:
    for d in json.load(open(f"data/scan/{nama}.json")):
        if d["ident"] in SERIUS:
            repo_serius.add(nama)
            per_jenis[d["ident"]].add(nama)
akun_serius = {nama.split("__")[0] for nama in repo_serius}

teks = [
    "# Fokus pada temuan serius (agregat, tanpa nama)",
    "",
    "Kelompok serius dipilih manual: " + ", ".join(sorted(SERIUS)) + ".",
    "",
    f"- Repo dipindai: {len(ok)} dari {len(akun_semua)} akun",
    f"- Repo dengan minimal satu temuan serius: {len(repo_serius)} ({persen(len(repo_serius), len(ok))})",
    f"- Akun dengan minimal satu repo bertemuan serius: {len(akun_serius)} ({persen(len(akun_serius), len(akun_semua))})",
    "",
    "Per jenis (jumlah repo, jumlah akun):",
]
for jenis, repos in sorted(per_jenis.items(), key=lambda x: -len(x[1])):
    akun = {r.split("__")[0] for r in repos}
    teks.append(f"- {jenis}: {len(repos)} repo ({persen(len(repos), len(ok))}), {len(akun)} akun ({persen(len(akun), len(akun_semua))})")
teks += [
    "",
    "Persentase akun lebih jujur daripada persentase repo, karena repo dari akun yang sama sering memakai pola yang sama.",
]
os.makedirs("results", exist_ok=True)
open("results/focus.md", "w").write("\n".join(teks) + "\n")
print("\n".join(teks))
