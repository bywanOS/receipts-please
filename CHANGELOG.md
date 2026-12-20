# Changelog

Catatan jujur: repo publik sudah 0.3.0 (push 2026-12-08).
Versi 0.4.0 di bawah ini draft lokal, belum push.

## 0.4.0 (draft lokal, belum publish)

Sejak v0.3.0: aturan 56 jadi 124 (RP-57 sampai RP-124),
skill 11 jadi 16 (tambah `receipts-ask`,
`receipts-progress`, `receipts-revision`, `receipts-general`,
`receipts-motion`).

- RP-121 **Fungsi jalan dulu, tampilan dipoles sesudahnya**
  (draft 2026-12-11 naik resmi), RP-122 **Aturan visual tanpa
  pengukuran adalah omong doang** (gerbang ukur: padding empat
  sisi, gap, jarak teks ke tepi, radius bersarang konsentris,
  tidak ada yang kepotong tepi), RP-123 **Yang sudah fix
  dikunci, regresi adalah kegagalan gerbang** (daftar kunci,
  perbandingan lawan checkpoint, sapu sejenis) lahir
  2026-12-12 dari dua screenshot anomali Nomad dan keluhan
  Bywan bahwa Receipts "nggk ngaruh banyak" karena yang sudah
  fix rusak lagi pas benerin yang lain. Total 124 aturan. RP-124 **Gerak harus punya alasan, rasa dibuktikan bukan diklaim** + skill receipts-motion, adaptasi skill Emil Kowalski (github.com/emilkowalski/skills) atas perintah Bywan 2026-12-12.
  Masih draft lokal, belum push.

Semua build experience Bywan dan Wanna dimasukkan, atas perintah
Bywan 2026-12-10: "masukin semua build experience ask module,
progress module, revision modul, general rules, dsb ke repo gw
itu, semua muanya, jangan ada yg terlewat." Dipanen dari memory,
aturan kerja, dan catatan goal Nomad, ClipCut, Bywan Agent/Talk,
Design Space, website, dan video; didedupe terhadap RP-01..58.

Ditambah

- Tier 9 **Ask** RP-59..66, Tier 10 **Progress** RP-67..74,
  Tier 11 **Revision** RP-75..82, Tier 12 **General** RP-83..92,
  Tier 13 **Build Experience** RP-93..110. Total 110 aturan,
  tiga belas tier, blok checklist "Buktinya Mana?" 9..13.
- Empat skill baru: `receipts-ask`, `receipts-progress`,
  `receipts-revision`, `receipts-general` (yang terakhir membawa
  indeks Build Experience). Bareng `receipts-motion` (RP-124),
  total enam belas skill termasuk core.
- `AGENTS.md`, README, README.en, GUIDE, dan routing skill inti
  disesuaikan. Belum dipublish: menunggu vonis Bywan.
- RP-111 **Whitespace disengaja, gap longgar adalah bug**
  (Tier 5 Grid & Layout), lahir 2026-12-10 dari gap longgar
  grafik riwayat Nomad + pertanyaan "ini gambaran doang kan
  bukan live?". Total 112 aturan.
  RP-112 inisiatif audit anomali (kontrol dobel, teks kepotong
  sudut) lahir dari koreksi yang sama, total 112 aturan.
- RP-113 **Paket preview efisien, jangan satu item satu
  halaman** (Tier 5 Grid & Layout), lahir 2026-12-10 dari PDF
  preview weather Nomad 21 halaman satu gambar satu halaman;
  preview memilih/membandingkan wajib matriks/contact sheet
  sekali pandang. Total 113 aturan.
- RP-114 **Berpikir logis, satu makna satu penanda**
  (Tier 5 Grid & Layout), lahir 2026-12-10 dari titik
  penanda aktif dobel di ikon loop Nomad yang aktifnya
  sudah ditunjukkan warna aksen; perintah Bywan "masukin
  ke receipt please berpikir logis". Total 114 aturan.
- RP-115 **Elemen berubah, layout dihitung ulang**
  (Tier 5 Grid & Layout), lahir 2026-12-10 dari grup
  kontrol media Nomad yang menyempit karena tambahan ikon
  playlist lalu ikonnya dipindah keluar tanpa spacing
  kontrol direnggangkan ulang; perintah Bywan "renggangin
  lagi nih kan tadi karena ada tambahan ikon playlist, nah
  gini juga masukin ke receipt please..." Total 115 aturan.
- RP-116 **Gap side by side, elemen berdampingan satu grup**
  (Tier 5 Grid & Layout), lahir 2026-12-10 dari blok
  tanggal Home Nomad (kotak angka di samping teks
  hari/bulan) yang tidak rata sejajar; perintah Bywan
  "tanggalnya dirapihin lagi side by sidenya.." lalu
  "nah cuy receipt please gap side by side." Penguatan
  RP-111/RP-115. Total 116 aturan.
- RP-117 **Notifikasi satu kejadian digabung, bukan ditumpuk**,
  RP-118 **Fitur bunyi/trigger wajib bukti end-to-end di tangan
  pengguna**, RP-119 **Mode KAWAL artinya agent aktif mengawal**
  lahir 2026-12-10 sore dari riwayat notifikasi Nomad penuh
  pengingat shalat 15/10/5, adzan yang tidak pernah terdengar
  (tidak ada file rekaman, nada sintesis pelan lewat PowerShell
  gagal ditelan diam-diam), dan pertanyaan Bywan "ini kan mode
  kawal yaa, masa nggk ada luh kawal sih". Total 119 aturan.
- RP-120 **Pola UI yang sudah benar jangan diganti pola lain
  diam-diam** lahir 2026-12-10 malam dari dropdown Icons/Warna
  Settings Tampilan Nomad yang expand inline menggeser konten
  padahal dropdown lain sudah popout overlay; koreksi Bywan
  "bukannya popout aja, kan sudah benar tadi-tadi" lalu "audit
  semua yang kayak gini, dan kenapa tiba-tiba ganti jadi kayak
  gini". Total 120 aturan.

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
