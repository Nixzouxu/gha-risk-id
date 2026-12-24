import json
import os
import time
import urllib.request

from ghapi import TOKEN, get

jeda = 0.2 if TOKEN else 1.0
sudah = set()
if os.path.exists("data/fetch_log.jsonl"):
    sudah = {json.loads(x)["repo"] for x in open("data/fetch_log.jsonl")}

repos = [json.loads(x)["repo"] for x in open("data/repos.jsonl")]
with open("data/fetch_log.jsonl", "a") as log:
    for i, repo in enumerate(repos, 1):
        if repo in sudah:
            continue
        daftar = get(f"https://api.github.com/repos/{repo}/contents/.github/workflows", jeda)
        berkas = []
        if isinstance(daftar, list):
            berkas = [b for b in daftar if b["type"] == "file" and b["name"].endswith((".yml", ".yaml")) and b["size"] < 200000]
        if berkas:
            folder = "data/workflows/" + repo.replace("/", "__") + "/.github/workflows"
            os.makedirs(folder, exist_ok=True)
            for b in berkas:
                with urllib.request.urlopen(b["download_url"], timeout=30) as r:
                    open(os.path.join(folder, b["name"]), "wb").write(r.read())
                time.sleep(0.1)
        log.write(json.dumps({"repo": repo, "workflows": len(berkas)}) + "\n")
        log.flush()
        if i % 25 == 0:
            print(f"{i} dari {len(repos)} repo diperiksa", flush=True)
print("Selesai")
