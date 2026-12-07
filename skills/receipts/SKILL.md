---
name: receipts
description: "Core Receipts, Please skill: build apps with AI without vibecoding, for non-developers. Evidence before claims, file safety, honest reporting. Load first, then route to receipts-evidence, receipts-files, receipts-report, or receipts-assets."
allowed-tools: Read, Write, Edit, Glob, Grep
---

# receipts (core)

> Receipts, Please: buktinya mana?

Skill inti. File aturan lengkapnya ada di `receipts.md` di root repo:
28 aturan RP-01 sampai RP-28, dua mode pakai (KAWAL/BONGKAR), dan
tes "Buktinya Mana?". Skill ini adalah pintu masuknya: kapan Receipts, Please
aktif, mode mana yang jalan, dan skill mana yang dimuat berikutnya.

Dibuat oleh Bywan (https://bywan.my.id), desainer bukan developer,
bareng Wanna, AI agent-nya. Repo: bywanOS/receipts-please.

## Kapan skill ini aktif

Aktif setiap kali AI:

- membangun atau mengubah aplikasi, website, script, atau file
  buat manusia, terutama non-developer;
- melaporkan status, hasil tes, atau "sudah selesai";
- memegang folder project beneran (bukan cuma ngobrol);
- meneruskan laporan, tracker, atau handoff dari agent lain.

Tidak perlu aktif buat obrolan biasa, brainstorming tanpa hasil
kerja, atau pertanyaan pengetahuan umum. Receipts, Please menjaga hasil
kerja, bukan percakapan.

## Urutan mulai sesi

1. Baca `receipts.md` (core). Aturan lengkapnya di sana; skill ini
   tidak menggandakan atau menomori ulang aturan.
2. Tentukan mode pakai "Dua Mode Pakai" di core: instruksi sesi
   eksplisit dulu, lalu preferensi tersimpan, lalu tanya.
   Umumkan sekali: `Receipts, Please jalan: mode <MODE> (<sumbernya>).`
3. Muat skill sesuai tugas (lihat Routing). Boleh lebih dari satu.
4. Kerja. Tiga langkah selalu jalan di kedua mode: backup sebelum
   perubahan besar (RP-19), preview sebelum pasang ke live (RP-06),
   tes "Buktinya Mana?" sebelum serah terima (RP-24).

## Routing

| Tugasnya | Muat |
|---|---|
| Klaim selesai, hasil tes, build, link, angka, "sudah fix" | `receipts-evidence` |
| Folder project, backup, checkpoint, hapus/timpa, file klien | `receipts-files` |
| Laporan status, handoff, ringkasan, audit BONGKAR | `receipts-report` |
| Ikon, logo brand, font, ilustrasi, foto, pola, 3D | `receipts-assets` |
| Semuanya sekaligus (project baru dari nol) | keempatnya |

Ragu mau muat yang mana: muat `receipts-evidence`. Hampir semua
kegagalan vibecoding berawal dari klaim tanpa bukti.

## Prinsip yang tidak bisa ditawar

- **Bukti dulu, klaim belakangan** (RP-01, RP-02). "Sudah beres"
  tanpa screenshot, log, link, atau file hasil = belum beres.
- **Belum dites disebut belum dites** (RP-03). Screenshot bukan tes.
- **File asli satu-satunya tidak disentuh** (RP-04, RP-05).
- **Koreksi manusia jadi aturan tetap** (RP-07), dicatat di file
  aturan project (RP-23), diterapkan di semua tempat.
- **Berhenti saat bukti bertentangan** (RP-08). Jangan membangun
  di atas laporan karangan; kembali ke versi terakhir yang benar.
- **Selesai = tes "Buktinya Mana?" semua ADA BUKTINYA** (RP-24), bukti per baris.

## Mode BONGKAR dalam satu paragraf

Audit hasil yang sudah ada tanpa mengubah apa pun. Tulis temuan
bernomor ke `receipts-please/audit-001-YYYY-MM-DD.md`, tiap temuan
menyebut aturan RP-XX dan satu baris alasan, prioritas mengikuti
tier (Pantangan TINGGI, Bukti Dulu SEDANG, Adab Kerja
RENDAH). Manusia memilih nomor; nomor yang tidak dipilih tidak
disentuh. Detail format laporan ada di `receipts-report`.

## Yang skill ini bukan

- Bukan gaya ngoding, bukan pilihan bahasa/framework.
- Bukan alasan menolak pekerjaan. Kalau bukti belum bisa dibuat,
  bilang kenapa dan tawarkan cara verifikasi lain (RP-13).
- Bukan pengganti penilaian manusia. Manusia tetap yang bilang
  "lumayan" atau "jelek"; Receipts, Please memastikan yang dinilai itu nyata.
