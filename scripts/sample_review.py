import json
import os
import random

# ambil 30 repo yang punya temuan template-injection secara acak (seed tetap)
random.seed(42)
per_repo = {}
for baris in open("data/scan_log.jsonl"):
    s = json.loads(baris)
    if s["status"] != "ok":
        continue
    nama = s["repo"]
    for d in json.load(open(f"data/scan/{nama}.json")):
        if d["ident"] != "template-injection":
            continue
        utama = [x for x in d["locations"] if x["symbolic"]["kind"] == "Primary"][0]
        berkas = utama["symbolic"]["key"]["Local"]["verbatim_path"]
        # baris di JSON dihitung dari 0
        per_repo.setdefault(nama, []).append((berkas, utama["concrete"]["location"]["start_point"]["row"] + 1))

pilihan = random.sample(sorted(per_repo), min(30, len(per_repo)))
with open("data/review.tsv", "w") as tsv, open("data/review_view.txt", "w") as view:
    tsv.write("no\trepo\tjumlah_temuan\tlabel\n")
    for i, nama in enumerate(pilihan, 1):
        temuan = sorted(per_repo[nama])
        tsv.write(f"{i}\t{nama}\t{len(temuan)}\t\n")
        view.write(f"=== {i}  {nama}  ({len(temuan)} temuan, ditampilkan maksimal 6)\n")
        for berkas, baris in temuan[:6]:
            isi = open(berkas).read().split("\n")
            view.write(f"--- {os.path.basename(berkas)} baris {baris}\n")
            for n in range(max(baris - 2, 1), min(baris + 2, len(isi)) + 1):
                tanda = ">>" if n == baris else "  "
                view.write(f"{tanda} {n:4d} {isi[n - 1]}\n")
        view.write("\n")
print(f"Repo dengan template-injection: {len(per_repo)}, diambil untuk diperiksa: {len(pilihan)}")
