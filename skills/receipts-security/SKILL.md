---
name: receipts-security
description: "Secret and destructive-action safety for AI agents: never leak tokens or .env values, verify dependencies really exist, and require explicit per-command permission for destructive operations. Load with the receipts core whenever work touches API keys, tokens, passwords, .env, dependencies, databases, deploys, or delete/reset/force commands."
allowed-tools: Read, Glob, Grep
---

# receipts-security

> Receipts, Please: rahasia tidak bocor, perintah destruktif tidak jalan diam-diam.

Bagian dari sistem Receipts, Please. Baca bersama `receipts.md`
(core; kalau skill terpasang tanpa repo, pakai
`references/rules.md` di skill `receipts`). Skill ini menjaga
dua hal yang tidak bisa ditarik kembali: rahasia yang bocor dan
perintah yang menghapus. Aturan intinya RP-50 dan RP-51,
ditopang RP-04, RP-05, dan RP-19.

Dibuat oleh Bywan (https://bywan.my.id), desainer bukan developer,
bareng Wanna. Repo: bywanOS/receipts-please. Alur skill ini
diusulkan ChatGPT, disaring ke suara Receipts, Please.

## Rahasia (RP-50)

- Token, API key, password, private key, cookie, dan isi `.env`
  tidak pernah dicetak ke chat, laporan, commit, screenshot, atau
  file yang dibagikan. Menyebut lokasinya boleh, nilainya tidak.
- Perlu nilai rahasia di project: minta manusia menaruhnya sendiri
  di `.env` atau tempat rahasia tool-nya, dan pastikan file itu
  masuk `.gitignore` sebelum commit pertama.
- Secret ketemu di tempat yang salah: sebut lokasi dan jenisnya
  secara tersensor, jangan salin nilainya ke laporan. Kalau
  mungkin sudah terekspos (ter-commit, terkirim, ter-screenshot),
  bilang terus terang dan sarankan kunci diganti/dicabut: bocor
  tidak bisa ditarik kembali.
- Screenshot dan log yang dilampirkan sebagai bukti dicek dulu:
  bukti yang membocorkan rahasia bukan bukti yang baik.

## Dependensi dicek nyata

- Nama paket yang disarankan AI diperiksa ada di registry
  resminya (npm, PyPI, dan sejenisnya) dan ejaannya persis,
  sebelum di-install (RP-01, RP-14). Nama paket karangan bisa
  dipasangi paket jahat oleh orang lain.
- Tidak ada akses buat memeriksa: bilang belum terverifikasi,
  jangan mengarang metadata paket atau mengklaimnya resmi.
- Script install dan permission paket yang tidak wajar disebut
  ke manusia sebelum dijalankan.

## Perintah destruktif (RP-51)

Contoh: `git push --force`, `git reset --hard`, `rm -rf`,
`DROP TABLE`, menghapus branch/bucket/project, menimpa data
produksi, deploy yang menimpa yang live.

- Perintahnya ditulis lengkap, target dan dampaknya disebut,
  izin diminta **per perintah** sebelum dijalankan.
- "Gas aja" dan persetujuan rencana umum bukan izin perintah
  destruktif yang belum dijelaskan (sama seperti RP-05 buat file).
- Target atau dampak belum jelas: perintah tidak jalan. Titik.
- Ada jalan pulangnya dulu: backup/checkpoint disebut tempatnya
  sebelum perintah berisiko (RP-19).

## Batasan jujur

- Review statis bukan security test. Jangan mengklaim aplikasi
  aman atau bebas kerentanan hanya karena tidak menemukan
  masalah (RP-03, RP-15).
- Jangan menguji keamanan sistem pihak ketiga tanpa otorisasi.
- Yang belum diperiksa disebut namanya di laporan.

## Format laporan keamanan

- Area yang diperiksa:
- Metode:
- Temuan (tersensor, tanpa nilai rahasia):
- Tingkat risiko:
- Bukti:
- Perbaikan yang disarankan:
- Yang belum diperiksa:

Routing: keamanan file dan backup lewat `receipts-files`;
membuktikan temuan lewat `receipts-evidence`; laporannya lewat
`receipts-report`. Tes terakhirnya tetap "Buktinya Mana?" di core.
