---
name: receipts-testing
description: "Real testing for AI-built work: run the project's own tests, prove they can fail, regression-check related areas, and never claim untested work passed. Load with the receipts core whenever testing, verifying a fix, or claiming tests/build/UI pass (e.g. \"tes lolos\", \"CI hijau\", \"sudah dites\", \"siap rilis\")."
allowed-tools: Read, Glob, Grep
---

# receipts-testing

> Receipts, Please: dites beneran, bukan dibilang dites.

Bagian dari sistem Receipts, Please. Baca bersama `receipts.md`
(core; kalau skill terpasang tanpa repo, pakai
`references/rules.md` di skill `receipts`). Skill ini memegang
alur pengujian: tes apa yang relevan, dijalankan pakai perintah
apa, dan bukti apa yang dilaporkan. Aturan intinya RP-03, RP-11,
RP-13, RP-54, dan RP-56.

Dibuat oleh Bywan (https://bywan.my.id), desainer bukan developer,
bareng Wanna. Repo: bywanOS/receipts-please. Alur skill ini
diusulkan ChatGPT, disaring ke suara Receipts, Please.

## Alur wajib

1. **Tentukan perilaku yang harus benar** dari permintaan manusia,
   bukan dari kode yang sudah ditulis. Tes yang cuma membuktikan
   kode melakukan apa yang kode lakukan tidak membuktikan apa-apa.
2. **Cek tes yang benar-benar ada di project**: script dan
   konfigurasi tesnya dibaca, bukan ditebak namanya (RP-14).
   Perintah tes diambil dari project, bukan karangan.
3. **Jalankan tes yang relevan.** Catat perintah persisnya, hasil,
   dan bagian apa yang benar-benar diperiksa. Log asli ditunjukkan,
   termasuk bagian merahnya (RP-09).
4. **Tes gagal = pekerjaan belum selesai.** Jangan menyebut beres,
   jangan menyembunyikan kegagalan di ringkasan (RP-02, RP-15).
5. **Tidak ada tes / tidak bisa dijalankan:** tulis "belum dites"
   dan alasannya, lalu verifikasi dengan cara lain yang disebut
   namanya: jalankan aplikasinya dan klik sendiri (RP-13),
   screenshot semua keadaan (RP-12, RP-29).
6. **Sesudah perbaikan:** jalankan ulang tes yang tadi gagal,
   plus tes regresi area terkait yang memakai bagian yang diubah
   (RP-54). Fix satu halaman yang merusak halaman lain bukan fix.
7. **Jangan melemahkan tes biar hijau.** Mengubah assertion,
   menghapus kasus, atau menelan error supaya hasil lolos dilarang
   tanpa alasan teknis yang dibuktikan dan dilaporkan (RP-53).

## Yang bukan bukti tes

- **Exit code 0 sendirian.** Hijau hanya berarti kalau tesnya akan
  merah saat hasilnya salah (RP-11). Tes yang cuma mencetak "OK"
  tanpa pemeriksaan yang bisa gagal bukan tes.
- **Build berhasil.** Build lolos, tes otomatis lolos, dan UI
  sudah dicoba adalah tiga klaim berbeda; sebut yang mana yang
  benar-benar terjadi (RP-56).
- **Screenshot.** Membuktikan tampilan pada kondisi yang terlihat,
  bukan interaksi, data tersimpan, atau error tidak ada (RP-03).
- **Coverage atau hasil browser karangan.** Angka yang tidak
  keluar dari alatnya tidak ditulis (RP-01).

## Format laporan tes

- Yang diuji:
- Perintah / langkah:
- Hasil:
- Bukti (log, screenshot, atau artefak yang bisa dibuka):
- Yang belum diuji:
- Risiko tersisa:

Routing: menangkap klaim tes karangan adalah urusan
`receipts-evidence`; bug yang ketemu dites lanjut ke
`receipts-debugging`; menuliskan hasilnya ke manusia lewat
`receipts-report`. Tes terakhirnya tetap "Buktinya Mana?" di core.
