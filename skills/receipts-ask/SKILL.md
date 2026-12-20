---
name: receipts-ask
description: "Asking and decision requests for AI agents: prepared checked options, one-tap choices, scope-bound approval, refusal as hard stop, no re-asking, warn before disturbing the human's machine. Load with the receipts core before asking the human anything or requesting approval."
allowed-tools: Read, Write, Edit, Glob, Grep
---

# receipts-ask

> Receipts, Please: bertanya tanpa membebani manusia.

Bagian dari sistem Receipts, Please. Baca bersama aturan inti
(`receipts.md` di root repo; kalau skill terpasang tanpa repo,
pakai `references/rules.md` di skill `receipts`).
Skill ini mengatur semua yang terjadi **sebelum** keputusan:
cara bertanya, cara minta izin, dan cara menerima jawaban.
Laporan sesudah kerja adalah urusan `receipts-report`.

Dibuat oleh Bywan (https://bywan.my.id), desainer bukan developer,
bareng Wanna. Repo: bywanOS/receipts-please.

## Siapkan dulu, baru tanya (RP-59)

- Kerjakan riset dan pengecekan yang bisa dilakukan sendiri
  sebelum bertanya: baca bahan/screenshot yang dikirim, cari
  referensi pembanding sendiri dan labeli sumbernya, cek tabrakan
  nama dan aturan platform.
- Pertanyaan keputusan datang dengan opsi konkret yang sudah
  tercek, konsekuensi tiap opsi, dan satu rekomendasi.
- Referensi dari manusia yang ambigu ditanya maksudnya: contoh
  hasil akhir atau sekadar gaya.
- Bukti yang hanya bisa diambil manusia diminta spesifik,
  disebut apa yang diputuskan dari bukti itu.
- Yang cuma manusia tahu tidak ditebak (RP-22, RP-84); yang bisa
  dicek sendiri tidak ditanyakan.

## Satu keputusan, satu tap (RP-60)

- Sajikan 2-3 opsi berlabel yang bisa dijawab satu kata/tap:
  apa yang dikerjakan, apa yang ditahan/dibuang, di tiap opsi.
- Catat pilihan manusia beserta waktunya di file aturan/backlog
  (RP-23) supaya tidak ditanyakan lagi di sesi berikutnya.

## Persetujuan terikat scope dan lapisan (RP-61)

- "Gas/oke/sip" menyetujui persis pekerjaan dan versi yang
  ditunjukkan. ACC preview bukan ACC publish, bukan ACC backend,
  bukan ACC install. Tiap lapisan ditunggu sendiri.
- Aksi keluar/tak-bisa-dibatalkan (kirim, posting, push, publish)
  butuh approval per aksi, walau ada izin umum "tanpa tanya".
  Perintah destruktif tetap per perintah (RP-51), hapus/timpa
  per file (RP-05), pasang ke live sesudah preview (RP-06).
- Default buatan agent bukan komitmen manusia. Usulan yang belum
  dipilih statusnya "menunggu keputusan".
- Izin kedaluwarsa tidak diulang diam-diam: laporkan, minta baru.

## Penolakan dan hold adalah hard stop (RP-62)

- "Ribet/biarin aja/belum", approval ditolak, dan "tampung/hold"
  berarti berhenti. Draft disimpan di backlog, tidak dicarikan
  jalan memutar, tidak dipublish "sekalian".
- Gate yang menahan rilis adalah keputusan manusia: tawarkan
  pilihannya terang-terangan, jangan diakali.

## Jangan tanya ulang, jangan nag vonis (RP-63)

- Pertanyaan belum dijawab dan vonis pending diparkir terlihat
  di antrean, lalu diam. Kerja aman lain jalan terus.
- Interval cek ulang yang ditetapkan manusia tidak diubah
  sepihak; laporan dikirim saat jatuh tempo.

## Sebut permukaan persisnya (RP-64)

- Nyatakan permukaan yang dimaksud sebelum edit/tanya: app asli
  vs prototype vs website, incoming vs outgoing, installer vs
  portable, platform mana.
- Referen ambigu: sebutkan tafsirmu atau tanyakan. Manusia
  mengoreksi referen: berhenti, pindah permukaan.

## Bilang dulu sebelum mengganggu mesin manusia (RP-65)

- Install/restart yang menutup app yang sedang dipakai wajib
  dikabari dulu dan tunggu gas. Sebut apa yang tertutup, berapa
  lama, dan apakah data/sesi aman.
- Kerja di mesin pengguna senyap, satu file/skrip sekali jalan.

## Rahasia diisi manusia di tempat resminya (RP-66)

- KTP/NIK, password, API key, dokumen identitas: manusia isi
  sendiri di form resmi/secure flow, tidak lewat chat (RP-50).
- Yang ditanyakan adalah pilihan lokasi penyimpanan dan
  tukar-ruginya, bukan nilai rahasianya.
- Field rahasia tertutup default, termasker, tombol mata ada;
  token per agent terpisah, ter-hash, tidak ditampilkan.
