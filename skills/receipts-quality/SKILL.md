---
name: receipts-quality
description: "Final quality gate before work is declared done, handed over, released, or published: scope, evidence, testing, regression, safety, consistency, handoff — with honest partial/blocked/not-run status instead of inflated pass. Load with the receipts core at handover, release, or publish time (e.g. \"siap rilis\", \"siap publish\", \"final check\")."
allowed-tools: Read, Glob, Grep
---

# receipts-quality

> Receipts, Please: gate terakhir, statusnya jujur.

Bagian dari sistem Receipts, Please. Baca bersama `receipts.md`
(core; kalau skill terpasang tanpa repo, pakai
`references/rules.md` di skill `receipts`). Skill ini adalah
pemeriksaan akhir sebelum pekerjaan dinyatakan selesai,
diserahkan, dirilis, atau dipublikasikan. Dia tidak mengganti
tes "Buktinya Mana?" di core (RP-24); dia menjalankannya sebagai
gate dengan status yang tidak boleh naik sendiri (RP-15, RP-56).

Dibuat oleh Bywan (https://bywan.my.id), desainer bukan developer,
bareng Wanna. Repo: bywanOS/receipts-please. Alur skill ini
diusulkan ChatGPT, disaring ke suara Receipts, Please.

## Gate minimum

Periksa satu-satu, dengan bukti per butir:

1. **Scope.** Semua permintaan utama terpetakan ke hasil.
   Permintaan yang hilang disebut namanya, bukan diam-diam
   dianggap tidak penting.
2. **Kebenaran hasil.** Hasil sesuai kebutuhan dan sudah
   dijalankan/diklik sendiri (RP-13), bukan sekadar terlihat
   benar di screenshot.
3. **Bukti.** Setiap klaim penting punya bukti yang bisa dibuka
   manusia (RP-02): link live, file hasil, log asli, screenshot
   aplikasi asli (RP-39).
4. **Tes.** Tes relevan dijalankan dan hasilnya ditunjukkan;
   yang belum dijalankan disebut (RP-03). Build berhasil, tes
   lolos, dan UI dicoba adalah tiga klaim berbeda.
5. **Regresi.** Bagian terkait yang sebelumnya benar dicek
   ulang sesudah perubahan (RP-54), termasuk semua breakpoint
   buat tampilan (RP-45).
6. **Keamanan.** File asli utuh (RP-04), tidak ada rahasia bocor
   (RP-50), tidak ada perintah destruktif tanpa izin (RP-51),
   checkpoint disebut tempatnya (RP-18, RP-19).
7. **Konsistensi.** Dokumentasi, versi, nama, dan status sesuai
   keadaan nyata. Angka jumlah, nomor versi, dan daftar fitur
   yang basi adalah karangan versi lambat (RP-01, RP-14).
8. **Handoff.** Manusia tahu apa yang berubah, di mana hasilnya,
   apa yang belum dites, dan keputusan apa yang menunggunya
   (RP-21).

## Status gate

- **ADA BUKTINYA (pass):** semua syarat wajib terpenuhi dan
  buktinya tersedia per butir.
- **SEBAGIAN (partial):** sebagian terpenuhi; bagian yang belum
  terverifikasi disebut namanya. Ini status yang sah dan sering
  yang paling jujur.
- **TERHALANG (blocked):** ada kegagalan atau risiko yang
  menghalangi penyelesaian; sebabnya disebut persis.
- **BELUM JALAN (not run):** gate belum dijalankan. Jangan
  dilaporkan seolah sudah.

Jangan membuat skor numerik seolah objektif tanpa rubrik yang
terbukti. Jangan menyebut pass kalau ada syarat wajib yang
belum diperiksa. Kegagalan tidak ditutupi nilai rata-rata:
satu OMONG DOANG di tes core tetap OMONG DOANG (RP-24).

## Format laporan gate

- Status gate:
- Scope yang diperiksa:
- Bukti:
- Tes:
- Risiko / batasan:
- Keputusan:
- Langkah berikutnya:

Routing: bukti per butir diverifikasi lewat `receipts-evidence`,
tesnya lewat `receipts-testing`, keamanannya lewat
`receipts-security`, laporannya lewat `receipts-report`.

Gate akhir wajib memeriksa RP-122 (gerbang ukur visual dengan angka, bukan klaim rapi) dan RP-123 (yang sudah fix tidak berubah diam-diam, perbandingan lawan checkpoint). Tanpa angka pengukuran dan perbandingan itu, gate belum lolos.
