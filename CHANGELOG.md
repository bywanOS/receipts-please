# Changelog

Catatan jujur: versi di bawah 0.1.0 adalah draft lokal yang
belum dipublish ke repo publik. Repo publik masih 0.1.0 sampai
Bywan bilang push.

## 0.3.0 (draft lokal, belum publish)

Tambahan dari Claude dan ChatGPT, disaring Bywan dan Wanna
dengan bias ambil yang bisa dipakai: yang duplikat dipakai
memperkuat aturan yang sudah ada, bukan dibuang dan bukan
dijadikan nomor duplikat.

Ditambah

- Tier 6 **Bukti Proses**, RP-50 sampai RP-56: rahasia tidak
  bocor, perintah destruktif izin per perintah, reproduksi dulu
  sebelum fix, akar masalah dan tes tidak dilemahkan, tes ulang
  dan regresi, handoff multi-agent wajib bukti, gate akhir
  jujur sebagian/terhalang. Total sekarang 56 aturan, enam tier.
- Lima skill baru usulan ChatGPT, ditulis ulang ke suara
  Receipts, Please: `receipts-testing`, `receipts-debugging`,
  `receipts-security`, `receipts-orchestration`,
  `receipts-quality`.
- Skill `receipts-layout` baru: workflow Tier 4 Bukti Tampilan
  dan Tier 5 Grid & Layout (RP-29 sampai RP-49) dengan checklist
  per aturan. Menutup 16 warn checker soal aturan tampilan/grid
  yang belum disebut skill mana pun. Total sebelas skill
  termasuk core.
- Kandidat K1 dan K2 dari Claude naik jadi RP-50 dan RP-51
  karena kejadian nyatanya ada (agent menghapus file asli;
  secret hidup di project nyata). K3 (paket dicek nyata) dan K4
  (backup database) tetap kandidat di `docs/candidate-rules.md`;
  alur K3 sudah hidup di `receipts-security` di bawah RP-01/14.
- Skenario eval digabung: 23 skenario manual plus 2 negatif di
  `evals/scenarios.md`, diberi label manual dan belum dijalankan
  sebagai eval resmi.
- `PROMPTS.md`: prompt tes, debugging, keamanan, handoff
  multi-agent, dan gate akhir. `CHECKLIST.md`: seksi Proses &
  keamanan plus RP-07, RP-10, RP-15, RP-23.
- Duplikat yang dipakai memperkuat: pola karangan baru di
  `receipts-evidence` (tes dilemahkan, build jadi bukti
  segalanya), format handoff dan status gate di
  `receipts-report`, rahasia/perintah destruktif di
  `receipts-files`, frasa pemicu di deskripsi skill.

Tidak diambil

- Skor kualitas numerik: ditolak, diganti status gate
  ADA BUKTINYA / SEBAGIAN / TERHALANG / BELUM JALAN (RP-56).
  Skor tanpa rubrik adalah karangan versi angka.
- K3 dan K4 sebagai aturan resmi: belum ada kejadian nyatanya,
  tetap kandidat.

## 0.2.0 (draft lokal, belum publish)

Perbaikan struktur dari Claude, digabung dengan tier lokal
Bywan dan Wanna:

- Skill tidak lagi bergantung pada `receipts.md` di luar
  foldernya. Salinan aturan ada di
  `skills/receipts/references/rules.md`, jadi skill tetap
  lengkap waktu dipasang lewat `npx skills add`.
- `AGENTS.md` (jalur copy manual) dilengkapi aturan yang
  sebelumnya hilang, termasuk RP-08, RP-09, RP-10, RP-11,
  RP-13, RP-14, RP-16, dan RP-22.
- RP-17 masuk prinsip skill inti, RP-22 punya bagian di
  `receipts-report`. Deskripsi skill memuat frasa pemicu
  sehari-hari ("sudah beres", "udah fix", "CI hijau",
  "siap rilis").
- Template di dalam skill: laporan "Buktinya Mana?", file
  kredit aset, kerangka audit BONGKAR, contoh `settings.json`.
- `scripts/check.py` (pemeriksa read-only) dan
  `scripts/sync-rules.sh` (samakan salinan aturan).
- `docs/candidate-rules.md` dan `evals/scenarios.md` mulai ada.
- Tier 4 **Bukti Tampilan** RP-29 sampai RP-39 dari build
  Nomad, dan Tier 5 **Grid & Layout** RP-40 sampai RP-49 dari
  koreksi layout berulang.

## 0.1.0

Rilis awal yang terpublish: 28 aturan RP-01 sampai RP-28, lima
skill, dua mode KAWAL/BONGKAR.
