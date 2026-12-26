# gha-risk-id

Audit pola workflow GitHub Actions berisiko pada repo open source Indonesia, memakai zizmor 1.33.1 (mode offline).

## Hasil singkat

- Sampel: 300 akun GitHub berlokasi Indonesia, maksimal 20 repo terbaru per akun. 2437 repo aktif, 708 repo punya workflow, 708 berhasil dipindai (159 akun).
- 89,7% repo memuat action yang tidak dipin ke commit hash (unpinned-uses).
- 16,4% repo (116) ditandai template-injection oleh zizmor. Pada pemeriksaan manual 30 repo acak dari 116 itu, 0 yang dapat dieksploitasi pihak luar tanpa hak tulis (17 hanya berisiko rendah, 13 salah tandai). Batas atas wajar sekitar 10% (aturan tiga, kepercayaan 95%).
- 17,8% repo ditandai cache-poisoning dan 3,7% dangerous-triggers. Keduanya belum diverifikasi manual.

## Batas

- Sampel bukan acak: hanya akun yang mengisi lokasi Indonesia, tidak mewakili seluruh ekosistem.
- Mode offline: audit yang membutuhkan data GitHub online tidak dijalankan.
- Pemeriksaan manual dilakukan satu orang dengan bantuan AI, 30 repo, hanya jenis template-injection.
- Tidak ada temuan per repo yang dipublikasikan atau dilaporkan. Data mentah tidak disertakan.

Metode, versi alat, dan skrip ada di folder scripts dan docs/LOG.md.
