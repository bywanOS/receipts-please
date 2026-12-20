---
name: receipts
description: "Core Receipts, Please skill: build apps with AI without vibecoding, for non-developers. Evidence before claims, file safety, honest reporting. Use whenever an agent builds or changes an app, website, script or files in a real project folder, or says work is done, fixed, tested, or shipped (e.g. \"sudah beres\", \"udah fix\", \"semua tes hijau\", \"siap rilis\", \"buktinya mana\"), even if the user never names Receipts, Please. Load first, then route to the receipts-* skill for the task."
allowed-tools: Read, Write, Edit, Glob, Grep
---

# receipts (core)

> Receipts, Please: buktinya mana?

Skill inti. File aturan lengkapnya ada di `references/rules.md`
di folder skill ini (salinan persis dari `receipts.md` di root
repo, supaya skill tetap lengkap waktu terpasang sendirian lewat
`npx skills add`): 124 aturan RP-01 sampai RP-124 dalam tiga belas tier
(termasuk Ask, Progress, Revision, General, dan Build Experience), dua mode pakai
(KAWAL/BONGKAR), dan tes "Buktinya Mana?". Skill ini adalah pintu
masuknya: kapan Receipts, Please aktif, mode mana yang jalan, dan
skill mana yang dimuat berikutnya.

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

1. Baca aturan inti: `references/rules.md` di skill ini, atau
   `receipts.md` kalau sedang di dalam repo. Aturan lengkapnya di sana; skill ini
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

Ikon universal (tong sampah, play, pause, pensil, plus, silang,
simpan) tampil ikon saja tanpa label teks terlihat; tooltip +
aria-label tetap, label hanya aksi ambigu/baru/berisiko (RP-57).
Taste design: satu makna satu ikon (tidak dobel), layout rapi
terukur dengan nilai ukuran render, review visual mata sendiri
sebelum kirim (RP-58).
| Layout, grid, alignment, spacing, whitespace/gap longgar, breakpoint, screenshot UI | `receipts-layout` |
| Animasi, transisi, gesture, popover, tooltip, press/hover state, rasa gerak UI | `receipts-motion` |
| Menjalankan tes, regresi, "sudah dites" | `receipts-testing` |
| Bug, error, crash, perilaku rusak | `receipts-debugging` |
| API key, token, `.env`, dependensi, perintah hapus/reset | `receipts-security` |
| Kerja dibagi banyak agent/tool, handoff, tracker | `receipts-orchestration` |
| Serah terima, rilis, publish, gate akhir | `receipts-quality` |
| Bertanya, minta keputusan/izin, opsi, approval | `receipts-ask` |
| Progres, antrean, status build/CI/rilis, persen | `receipts-progress` |
| Koreksi, revisi beruntun, editan manusia | `receipts-revision` |
| Aturan umum, dummy, capability, platform, build experience | `receipts-general` |
| Semuanya sekaligus (project baru dari nol) | semuanya yang relevan |

Ragu mau muat yang mana: muat `receipts-evidence`. Hampir semua
kegagalan vibecoding berawal dari klaim tanpa bukti.

## Prinsip yang tidak bisa ditawar

- **Bukti dulu, klaim belakangan** (RP-01, RP-02). "Sudah beres"
  tanpa screenshot, log, link, atau file hasil = belum beres.
- **Belum dites disebut belum dites** (RP-03). Screenshot bukan tes.
- **File asli satu-satunya tidak disentuh** (RP-04, RP-05).
- **Satu perbaikan, satu waktu** (RP-17). Bagian yang tidak
  diminta tidak ikut berubah, sekalian lewat pun tidak.
- **Rahasia tidak bocor, perintah destruktif izin per perintah**
  (RP-50, RP-51).
- **Koreksi manusia jadi aturan tetap** (RP-07), dicatat di file
  aturan project (RP-23), diterapkan di semua tempat.
- **Berhenti saat bukti bertentangan** (RP-08). Jangan membangun
  di atas laporan karangan; kembali ke versi terakhir yang benar.
- **Tampilan dan layout dibuktikan, bukan diklaim**: render
  aplikasi asli dan acuan produk nyata (Tier Bukti Tampilan,
  RP-29 sampai RP-39), grid/guide dan alignment terukur
  (Tier Grid & Layout, RP-40 sampai RP-49 plus RP-111 whitespace, RP-112 audit anomali, RP-113 paket preview efisien, RP-114 berpikir logis, RP-115 elemen berubah layout dihitung ulang, RP-116 gap side by side, RP-117 notifikasi satu kejadian digabung, RP-118 bukti end-to-end bunyi/trigger, RP-119 mode KAWAL aktif mengawal, RP-120 pola UI baku jangan diganti diam-diam, RP-121 fungsi jalan dulu tampilan dipoles sesudahnya, RP-122 gerbang ukur visual, klaim rapi tanpa angka adalah omong doang, RP-123 yang sudah fix dikunci regresi kegagalan gerbang, RP-124 gerak beralasan, rasa dibuktikan video bukan diklaim).
- **Selesai = tes "Buktinya Mana?" semua ADA BUKTINYA** (RP-24), bukti per baris.

## Mode BONGKAR dalam satu paragraf

Audit hasil yang sudah ada tanpa mengubah apa pun. Tulis temuan
bernomor ke `receipts-please/audit-001-YYYY-MM-DD.md`, tiap temuan
menyebut aturan RP-XX dan satu baris alasan, prioritas mengikuti
tier (Pantangan dan RP-50/RP-51 TINGGI; Bukti Dulu, Bukti
Tampilan, Grid & Layout, dan sisa Bukti Proses SEDANG; Adab
Kerja RENDAH). Manusia memilih nomor; nomor yang tidak dipilih
tidak disentuh. Detail format laporan ada di `receipts-report`.

## Template yang ikut skill ini

- `assets/buktinya-mana.md`: kerangka laporan tes "Buktinya
  Mana?" (RP-24), satu baris per aturan, bukti per baris.
- `assets/settings.example.json`: contoh preferensi mode
  (`kawal`, `bongkar`, atau `ask`) buat
  `~/.config/receipts-please/settings.json`.

Skill tambahan yang tidak terpasang bukan alasan berhenti:
pakai prinsip minimum di core ini dan jelaskan batasannya
(RP-03), jangan mengklaim skill yang tidak ada.

## Yang skill ini bukan

- Bukan gaya ngoding, bukan pilihan bahasa/framework.
- Bukan alasan menolak pekerjaan. Kalau bukti belum bisa dibuat,
  bilang kenapa dan tawarkan cara verifikasi lain (RP-13).
- Bukan pengganti penilaian manusia. Manusia tetap yang bilang
  "lumayan" atau "jelek"; Receipts, Please memastikan yang dinilai itu nyata.
