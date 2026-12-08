---
name: receipts-debugging
description: "Evidence-based debugging for AI agents: reproduce first, separate fact from guess, fix the root cause with the smallest change, retest before and after. Load with the receipts core whenever fixing a bug, error, crash, or broken behavior (e.g. \"error\", \"crash\", \"nggak jalan\", \"fix ini\")."
allowed-tools: Read, Glob, Grep
---

# receipts-debugging

> Receipts, Please: reproduksi dulu, baru fix.

Bagian dari sistem Receipts, Please. Baca bersama `receipts.md`
(core; kalau skill terpasang tanpa repo, pakai
`references/rules.md` di skill `receipts`). Skill ini memegang
alur perbaikan bug supaya fix-nya bisa dibuktikan, bukan
spekulasi yang kebetulan menghilangkan gejala. Aturan intinya
RP-17, RP-52, RP-53, dan RP-54.

Dibuat oleh Bywan (https://bywan.my.id), desainer bukan developer,
bareng Wanna. Repo: bywanOS/receipts-please. Alur skill ini
diusulkan ChatGPT, disaring ke suara Receipts, Please.

## Alur wajib

1. **Tangkap error persisnya**: pesan error, stack trace, log, dan
   kondisi saat terjadi, apa adanya. Error yang diparafrase dari
   ingatan kehilangan petunjuknya (RP-09, RP-14).
2. **Reproduksi sebelum mengubah** (RP-52). Tentukan langkah
   minimal yang memunculkan masalah, dan buktikan langkah itu
   memang memunculkannya. Belum bisa direproduksi: bilang begitu,
   jangan mengubah kode menebak-nebak.
3. **Pisahkan fakta, dugaan, dan yang belum diketahui.** Tulis
   ketiganya terpisah di laporan. Dugaan yang ditulis seperti
   fakta adalah karangan versi halus (RP-01).
4. **Telusuri penyebab dari bukti**: stack trace, state, input,
   output, konfigurasi, dan perubahan terakhir. Checkpoint
   terakhir yang bagus adalah pembandingnya (RP-18).
5. **Perbaiki akar masalahnya, perubahan sekecil mungkin**
   (RP-53, RP-17). Refactor luas tidak dicampur ke bug fix
   kecuali memang perlu dan dijelaskan alasannya.
6. **Tes sebelum dan sesudah**: kasus yang gagal sebelum fix
   dijalankan lagi sesudah fix dan harus berubah hasilnya,
   lalu area terkait dicek regresinya (RP-54).
7. **Belum ketemu akar masalahnya:** laporkan apa adanya, dengan
   yang sudah dicoba dan buktinya. "Fixed" tanpa verifikasi
   adalah pelanggaran RP-02.

## Larangan

- Menghapus error handling atau assertion supaya error hilang.
- Menelan exception diam-diam tanpa alasan dan bukti.
- Mengubah banyak bagian tak terkait dalam satu fix.
- Membuat pesan error/log palsu supaya terlihat sukses.
- Menyebut "sudah fix" padahal baru mengubah kode (RP-03).

## Format laporan bug

- Gejala:
- Cara reproduksi:
- Bukti penyebab:
- Akar masalah:
- Perubahan:
- Tes sebelum:
- Tes sesudah:
- Regresi area terkait:
- Status akhir:

Routing: menjalankan dan membuktikan tesnya lewat
`receipts-testing`; file yang disentuh selama debugging ikut
`receipts-files`; laporannya lewat `receipts-report`. Tes
terakhirnya tetap "Buktinya Mana?" di core.
