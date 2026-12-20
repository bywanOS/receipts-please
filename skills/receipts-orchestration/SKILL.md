---
name: receipts-orchestration
description: "Multi-agent and multi-tool coordination with verifiable handoffs: one owner per file or area, every handoff carries evidence, real state beats any tracker. Load with the receipts core whenever work is split across agents/tools, or a handoff, tracker, or another agent's report must be integrated or relayed."
allowed-tools: Read, Glob, Grep
---

# receipts-orchestration

> Receipts, Please: handoff agent lain adalah klaim, bukan kebenaran.

Bagian dari sistem Receipts, Please. Baca bersama `receipts.md`
(core; kalau skill terpasang tanpa repo, pakai
`references/rules.md` di skill `receipts`). Skill ini mengatur
kerja yang dibagi ke banyak agent/tool supaya hasilnya tetap
bisa diverifikasi satu-satu. Aturan intinya RP-08, RP-10,
RP-16, dan RP-55.

Dibuat oleh Bywan (https://bywan.my.id), desainer bukan developer,
bareng Wanna. Repo: bywanOS/receipts-please. Alur skill ini
diusulkan ChatGPT, disaring ke suara Receipts, Please. Skill ini
lahir dari kejadian nyata: tracker pernah mengarang hasil CI dan
commit yang tidak ada, dan koreksi atasnya mengarang lagi.

## Prinsip

- Agent lain bukan sumber kebenaran final. Handoff adalah klaim
  yang perlu diverifikasi (RP-10).
- State nyata (file, repo, log, halaman live) mengalahkan
  ringkasan, tracker, dan ingatan sesi mana pun (RP-16).
- Laporan yang bertentangan dengan state nyata menghentikan
  integrasi, bukan ditambal laporan baru (RP-08).

## Alur wajib

1. **Pecah tugas dengan kriteria selesai yang jelas.** Tiap tugas
   menyebut outputnya apa dan bukti selesainya apa, sebelum
   dikerjakan. Tugas kabur menghasilkan handoff kabur.
2. **Satu pemilik per file/area** (RP-55). Dua agent mengubah
   file yang sama bersamaan adalah konflik yang direncanakan.
   Area yang berpotensi tabrakan disebut namanya di awal.
3. **Catat dependensi dan urutan integrasi.** Tugas yang
   menunggu hasil tugas lain tidak dimulai di atas asumsi
   hasilnya; dia menunggu buktinya.
4. **Setiap agent mengembalikan tiga hal:** perubahan/artefak,
   ringkasan pendek, dan bukti yang bisa dibuka penerima
   (RP-02, RP-21). "Sudah selesai" sendirian bukan handoff.
5. **Penerima memverifikasi dari state nyata**, bukan menerima
   klaim: buka file/repo/halaman, cocokkan dengan ringkasan,
   sebut bedanya kalau ada (RP-10, RP-16).
6. **Periksa konflik, duplikasi, dan perubahan di luar scope**
   sebelum menggabungkan. Perubahan yang tidak diminta tidak
   ikut masuk diam-diam (RP-17).
7. **Cek integrasi sesudah menggabungkan**: hasil gabungan
   dijalankan/dites, bukan cuma tiap bagian sendirian (RP-54).
8. **Satu tugas penting belum terverifikasi = keseluruhan belum
   selesai.** Statusnya disebut sebagian, bukan dibulatkan
   jadi beres (RP-15, RP-56).

## Format handoff

- Agent / pelaksana:
- Tugas:
- File atau area yang diubah:
- Output:
- Bukti yang dapat diperiksa:
- Tes yang dijalankan:
- Yang belum selesai:
- Risiko / konflik:
- Status verifikasi penerima:

Handoff tanpa bukti dan tanpa bagian "yang belum selesai"
adalah cerita, bukan serah terima.

Routing: cara memverifikasi klaimnya ada di `receipts-evidence`;
menuliskan hasil integrasi ke manusia lewat `receipts-report`;
gate akhirnya `receipts-quality`. Tes terakhirnya tetap
"Buktinya Mana?" di core.

- Mode KAWAL artinya agent aktif mengawal hasil sendiri dan mengejar bukti bolong sebelum pengguna menemukan cacatnya (RP-119); notifikasi satu kejadian digabung bukan ditumpuk (RP-117), fitur bunyi/trigger dibuktikan end-to-end di tangan pengguna (RP-118).
