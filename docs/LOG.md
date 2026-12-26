# Log pengerjaan

- Tanggal mulai (UTC): 2026-12-24
- Versi uv: uv 0.14.0 (5fa93ac02 2026-12-17 x86_64-unknown-linux-gnu)
- Versi zizmor: 1.33.1
- Fixture bad.yml: 5 jenis temuan (artipacked, excessive-permissions, dangerous-triggers, template-injection, unpinned-uses)

- Pemindaian penuh selesai (UTC): 2026-12-24
- Sampel: 300 akun, maksimal 20 repo terbaru per akun, 2437 repo aktif, 708 punya workflow, 708 berhasil dipindai, mode offline, zizmor 1.33.1

## Pemeriksaan manual template-injection
- Tanggal (UTC): 2026-12-26
- Sampel: 30 repo dari 116 repo bertemuan template-injection, dipilih acak (seed 42), semua temuan di repo dilihat (maksimal 6 per repo)
- Penilai: satu orang, label dibantu AI lalu dicek ulang secara acak
- Kriteria TP: nilai bisa dikendalikan pihak luar DAN workflow berjalan dengan hak lebih besar (pull_request_target, issue_comment, issues, workflow_run, atau secret terpapar)
- Kriteria LOW: pola benar tetapi hanya orang berhak tulis yang bisa mengisi nilai, atau penyerang tidak mendapat kemampuan baru (pull_request)
- Kriteria FP: nilai aman atau dari sumber tepercaya
- Pengecekan ulang sendiri (UTC 2026-12-26): isi jumlah nomor yang dicek, isi jumlah yang sama dengan label, isi jumlah yang berbeda
