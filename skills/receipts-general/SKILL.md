---
name: receipts-general
description: "General cross-task rules for AI agents: human's own words, labelled dummies and fallbacks, honest capability, one identity, platform rules, curated shared memory, plus the build-experience index. Load with the receipts core for any task."
allowed-tools: Read, Write, Edit, Glob, Grep
---

# receipts-general

> Receipts, Please: aturan umum lintas tugas.

Bagian dari sistem Receipts, Please. Baca bersama aturan inti
(`receipts.md` di root repo; kalau skill terpasang tanpa repo,
pakai `references/rules.md` di skill `receipts`).
Skill ini menampung aturan yang berlaku di semua tugas dan
indeks pelajaran teknis Build Experience (RP-93 sampai RP-110).

Dibuat oleh Bywan (https://bywan.my.id), desainer bukan developer,
bareng Wanna. Repo: bywanOS/receipts-please.

## Kata manusia, bahasa penerima, format bisa dipakai (RP-83)

- Copy atas nama manusia pendek, dekat kata-katanya, tanpa
  slogan/emoji penutup/baris minta pendapat karangan. Tulisan
  keluar natural seperti ngobrol; kata manusia verbatim (RP-78).
- Bahasa output mengikuti penerima, bukan bahasa chat internal.
- Teks siap-tempel dikirim terpisah satu teks satu pesan, dalam
  format yang benar-benar bisa disalin di perangkat manusia.

## Jangan menebak yang manusia tahu (RP-84)

- Nama, fakta, tamu, format, ketersediaan, asal-usul, vonis tidak
  ditebak (RP-01, RP-14, RP-22).
- Skema nama/versi pemilik dipakai persis, tidak dibakukan
  sepihak ke konvensi umum.

## Riset original, redesign struktur (RP-85)

- Lihat produk/situs asli dan repo-nya dulu. Ganti warna bukan
  redesign; improvisasi hanya polish (RP-30).
- Referensi kanonis adalah standar; showcase satu kasus dalam
  gaya brand-nya. Stand-in AI dilabeli stand-in (RP-39). Draft
  menunggu ACC tidak difinalisasi.

## Dummy dan fallback dilabeli (RP-86)

- Produk/data contoh disebut placeholder, tidak dijual/diklaim
  asli. Toggle/data palsu disambungkan, dilabeli, atau dibuang.
- Data gagal load bukan data kosong; fallback dilabeli fallback.
- Sumber data disebut apa adanya: lokal vs cloud, apa yang
  dikirim keluar, tampil apa kalau tidak ditemukan.

## Capability jujur, identitas produk (RP-87)

- Fitur yang tidak ada disebut tidak ada; parity tidak
  dijanjikan sebelum terbukti; risiko API tak resmi disampaikan
  sebelum dibangun.
- Teknologi yang ditolak manusia tidak diajukan ulang tanpa
  bukti baru. Identitas produk jadi alat uji tiap fitur.

## Satu identitas, satu sesi, satu antrean (RP-88)

- Tidak ada identitas/sesi dobel dengan ingatan bertentangan;
  duplikat dicek, dibersihkan, disebut kanonisnya.
- Satu token/antrean satu pemilik polling (RP-55). Kehadiran
  diperbarui ke semua salinan. Watcher default; relay diakui
  relay. Scope admin: satu ruang vs global vs hapus permanen
  tidak tertukar.

## Aturan platform dibaca, tidak diakali (RP-89)

- Aturan marketplace/platform dicek sebelum submit.
- Cookie-import, auto-approve, evasi kuota, scraping UI, script
  ilegal tidak dipakai; tawarkan jalur sah, jangan janjikan
  jaminan absolut.
- Link publik dicek hidup, privat/abu-abu dikeluarkan, kredit
  disebut, tambah hanya dengan persetujuan. Kode internal tidak
  bocor ke publik; atribusi sesuai fakta (RP-26).

## Jalur buntu dicarikan jalan sah (RP-90)

- Rute terblokir dicarikan rute lain yang bisa dijalankan agent
  sebelum dilempar ke manusia.
- Status dari crawl tidak dipercaya; cek sumber hidup (RP-09).
  Metrik dipastikan milik entitas yang benar.
- Kuota habis berarti ganti jalur verifikasi dan nyatakan yang
  belum terverifikasi (RP-03).

## Memori terkurasi, topik dipisah, kontribusi diselamatkan (RP-91)

- Yang dibagikan ringkasan terkurasi, bukan dump mentah/rahasia
  (RP-50). Satu penulis file bersama, yang lain mengusulkan.
- Topik dipisah sejak awal, recap tertulis jadi jembatan.
- Masukan pihak lain disaring dan bagian bagusnya dipakai.

## Fondasi dipakai ulang, file dibedah (RP-92)

- Inventaris fondasi stabil dulu: pakai, rapikan, buang, baru.
- Klaim dokumentasi tanpa implementasi ditandai belum ada.
- File generate tidak diedit tangan; ubah sumbernya. Aset yang
  tidak bisa lewat jalur kirim: turunan jujur bertanda sementara.

## Indeks Build Experience (RP-93 sampai RP-110)

Pelajaran teknis lengkapnya ada di core Tier 13. Peta cepatnya:

- **Editor & gestur** dites gerakannya, deliverable editable,
  aset asli: RP-93, RP-94. Lihat juga `receipts-layout`,
  `receipts-assets`, `receipts-testing`.
- **Web** dibuktikan dari yang tersaji, reduced-motion, cleanup
  terukur: RP-95.
- **Desktop** di sesi interaktif manusia, senyap, satu langkah:
  RP-96.
- **Rilis** berurutan, manifest terakhir, identitas artefak
  persis, verifikasi checksum: RP-97. Lihat `receipts-quality`.
- **Update** tidak downgrade, data bertahan, sesi terisolasi:
  RP-98.
- **Ringan** diukur idle total, yang tersembunyi berhenti
  bekerja: RP-99.
- **Paket** dites mesin bersih dan perangkat tertua, media
  benar-benar berputar: RP-100.
- **Alat cek** dibaca angkanya, tes tidak jalan bukan lulus,
  izin app diketatkan: RP-101. Lihat `receipts-testing`,
  `receipts-security`.
- **Lingkungan & fondasi** dijaga, dry-run, diagnosis resource:
  RP-102. Lihat `receipts-files`, `receipts-debugging`.
- **Proses panjang** berbatas dan bisa dibatalkan, data invalid
  dibersihkan di pembuatnya: RP-103.
- **Status UI** tidak bohong, probe bukan decode, API tak resmi
  ber-fallback jujur: RP-104.
- **Overflow, geometri, kontras** dirancang dan dihitung:
  RP-105. Lihat `receipts-layout`.
- **Keadaan selesai/kosong** persisten dan benar, panduan nyata:
  RP-106.
- **Platform sekunder** checklist sendiri, paritas tidak
  diklaim, salinan sinkron ber-hash: RP-107.
- **Backend & rahasia** dijaga, sukses dibuat bukan sukses
  jalan: RP-108. Lihat `receipts-security`.
- **Video & konten** metadata dikunci, teks deterministik:
  RP-109.
- **Format persis, cleanup terukur, hapus dibedakan**: RP-110.
