import json
import os
from datetime import datetime, timedelta, timezone

from ghapi import TOKEN, get

# batas repo per akun supaya satu akun tidak menguasai sampel
MAKS_PER_AKUN = 20
jeda = 0.2 if TOKEN else 1.0
batas_aktif = datetime.now(timezone.utc) - timedelta(days=365)

selesai = set()
if os.path.exists("data/repos_done.txt"):
    selesai = set(open("data/repos_done.txt").read().split())

akun = [json.loads(x)["login"] for x in open("data/users.jsonl")]
with open("data/repos.jsonl", "a") as out, open("data/repos_done.txt", "a") as done:
    for i, login in enumerate(akun, 1):
        if login in selesai:
            continue
        data = get(f"https://api.github.com/users/{login}/repos?type=owner&per_page=100&sort=pushed", jeda)
        ambil = 0
        for r in data or []:
            if ambil >= MAKS_PER_AKUN:
                break
            if r.get("fork") or r.get("archived") or r.get("disabled"):
                continue
            pushed = datetime.fromisoformat(r["pushed_at"].replace("Z", "+00:00"))
            if pushed < batas_aktif:
                continue
            out.write(json.dumps({"repo": r["full_name"], "pushed_at": r["pushed_at"]}) + "\n")
            ambil += 1
        done.write(login + "\n")
        done.flush()
        out.flush()
        if i % 20 == 0:
            print(f"{i} dari {len(akun)} akun diproses", flush=True)
print("Selesai")
