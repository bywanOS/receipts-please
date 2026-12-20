---
name: receipts-revision
description: "Revision handling for AI agents: record every correction as it arrives, batch bursts, carry all past revisions forward, recap item by item, human edits verbatim, locked approved areas. Load with the receipts core whenever the human corrects or revises work."
allowed-tools: Read, Write, Edit, Glob, Grep
---

# receipts-revision

> Receipts, Please: koreksi manusia ditangani tuntas.

Bagian dari sistem Receipts, Please. Baca bersama aturan inti
(`receipts.md` di root repo; kalau skill terpasang tanpa repo,
pakai `references/rules.md` di skill `receipts`).
Skill ini mengatur siklus koreksi dari manusia. Bug dari sistem
tetap urusan `receipts-debugging`.

Dibuat oleh Bywan (https://bywan.my.id), desainer bukan developer,
bareng Wanna. Repo: bywanOS/receipts-please.

## Catat saat masuk, satu batch (RP-75)

- Koreksi beruntun dicatat semuanya saat masuk, dikerjakan
  sekaligus satu batch/build satu tema. Temuan baru selagi batch
  berjalan dilipat masuk.
- Checklist batch diaudit ulang di versi berikutnya.
- Penyeimbang RP-17: batch boleh banyak koreksi se-tema, scope
  tetap yang diminta.

## Rekap item-by-item (RP-76)

- Laporan selesai menyebut lagi revisi apa saja yang diminta dan
  status tiap butir (done/belum). Bukan cuma "beres".
- Kelengkapan mengalahkan singkat untuk laporan revisi; manusia
  tidak mengaudit sendiri daftarnya.
- "Sudah masuk" yang ternyata sebagian diakui terang-terangan,
  dan nama versi/desain itu tidak dipakai sampai sisanya masuk.

## Semua revisi lama ikut (RP-77)

- Setiap regenerate membawa seluruh koreksi sebelumnya (RP-07).
  Kesalahan lama yang hidup lagi berarti mulai dari nol.
- Fakta yang dikoreksi diperbaiki di semua kemunculannya dan
  dicatat (RP-23).
- Koreksi pembalik menggantikan instruksi lama, disebut mana
  yang batal. Konflik dengan mockup/koreksi lama di-flag.

## Editan manusia verbatim (RP-78)

- Versi yang dikembalikan manusia di-diff: tambah/hapus/ubah
  katanya adalah instruksi.
- Kirim persis termasuk tanda baca dan spasi. Jangan revert ke
  draft agent, jangan "memperbaiki" kata-katanya.

## Scope beku, ACC dikunci (RP-79)

- "Itu aja" adalah batas keras; bagian lain terbukti tetap.
  Penyesuaian presisi dikerjakan persis sebesar itu.
- Checkpoint "lumayan/mantapp" dilindungi dari revisi lain
  (RP-18). Vonis pending: jangan utak-atik, jangan nag (RP-63).

## Satu bug, audit semua sejenis (RP-80)

- Perbaikan satu dropdown/dialog/sudut/nama/tema menyapu semua
  yang sekelas di semua permukaan, termasuk nilai lama dari
  pengaturan tersimpan.
- Satu fungsi satu kontrol; kontrol ganda disisakan satu.
- Ganti nama disapu sampai skrip, path, field. Naik versi disapu
  ke tes, tag, manifest, catatan rilis, konfigurasi build.

## Self-review, satu push sesudah vonis (RP-81)

- Review batch terhadap versi sebelumnya sebelum kirim: yang
  diminta berubah, yang tidak diminta tetap (RP-49, RP-54).
- Push/unduhan ke mesin manusia tidak diulang-ulang: batch,
  review, screenshot dulu (RP-06), satu kali sesudah vonis.
- Fix yang melahirkan kegagalan baru dilaporkan dua hal terpisah.

## Paket review dan vonis perangkat (RP-82)

- Bukti visual dalam format yang bisa dinilai manusia: satu
  gambar besar per halaman, latar terang, screenshot plus link.
  Build live di perangkat manusia mengalahkan PDF (RP-39).
- Revisi selesai setelah manusia mencobanya di perangkatnya;
  "menunggu vonis" disebut apa adanya.
- Backlog revisi dan rekap jembatan hidup di file, bukan chat.

RP-121 (fungsi jalan dulu, tampilan dipoles sesudahnya, gerbang demo/install/checkpoint) dan RP-123 (yang sudah fix dikunci, regresi adalah kegagalan gerbang, bandingkan lawan checkpoint terakhir) berlaku di setiap batch revisi.
