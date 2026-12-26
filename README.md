<div align="center">

# Receipts, Please

**Anti-vibecoding rules for non-developers.**
Bikin aplikasi pakai AI, tanpa vibecoding.

![124 aturan](https://img.shields.io/badge/124%20aturan-RP--01%20s.d.%20RP--124-e50914?style=flat-square)
![16 skill](https://img.shields.io/badge/16-skill-e50914?style=flat-square)
[![Lisensi MIT](https://img.shields.io/badge/lisensi-MIT-1a1a1a?style=flat-square)](LICENSE)
![Untuk non-developer](https://img.shields.io/badge/untuk-non--developer-1a1a1a?style=flat-square)

[Instalasi](#instalasi) · [Sebelum & sesudah](#sebelum-dan-sesudah) ·
[Yang dijaga](#yang-dijaga) · [Skill-nya](#skill-nya) ·
[Library aset](#library-aset-yang-diindeks) · [English](README.en.md)

</div>

---

> Vibe itu untuk draft pertama. Sisanya verifikasi.
> Satu pertanyaan untuk semuanya: **buktinya mana? Show me the receipts.**

Untuk non-developer — desainer, creator, editor, dan pemilik bisnis —
yang sedang membangun aplikasi, website, atau script dengan bantuan AI.
Receipts, Please bukan anti-AI. AI-nya tetap yang nulis code dan
mendesain. Yang dilawan itu kebiasaan asal percaya: prompt, hasil keluar,
langsung dianggap beres, padahal belum ada buktinya.

Gw [Bywan](https://bywan.my.id), brand & motion designer, bukan developer.
Gw mengembangkan ini bersama Wanna, AI agent gw, setelah ia terbukti
mengarang hasil tes dan commit, menggambar ikon asal-asalan, dan terlalu
mengandalkan vibe.

## Instalasi

```bash
npx skills add bywanOS/receipts-please
```

Atau gunakan satu file saja: unduh [`receipts.md`](receipts.md), letakkan
di folder project, lalu minta AI kamu membacanya dan mengikutinya.
Panduan lengkap untuk non-developer tersedia di [`GUIDE.md`](GUIDE.md).
Ringkasan bahasa Inggris: [`README.en.md`](README.en.md).

## Sebelum dan sesudah

| Tanpa Receipts, Please | Dengan Receipts, Please |
|---|---|
| "Sudah beres! Semua tes hijau, ikon sudah saya buat, siap rilis." | **Berubah:** halaman rilis dan ikon tombol unduh. **Buktinya:** screenshot halaman live terlampir, log tes hijau terlampir, ikonnya Phosphor `download-simple` (MIT), logo GitHub-nya dari Simple Icons, tercatat di file kredit. **Belum dites:** tampilan tablet. **Berikutnya:** cek tablet, lalu checkpoint. |

Bedanya bukan panjangnya. Bedanya, yang kedua bisa kamu buka dan periksa
sendiri. Ikon gambar tangan AI diganti ikon library beneran, klaim hijau
diganti log-nya, dan yang belum dites disebut namanya.

## Yang dijaga

| Area | Aturannya |
|---|---|
| **Klaim** | Hasil tes, nomor build, commit, dan link karangan dilarang (RP-01). "Selesai" wajib bukti yang bisa dibuka (RP-02). Belum dites disebut belum dites (RP-03). |
| **File** | Agent tidak bekerja di file asli satu-satunya (RP-04), hapus/timpa butuh izin per file (RP-05), checkpoint pas hasil "lumayan" (RP-18), preview sebelum pasang ke live (RP-06). |
| **Laporan** | Status persis kenyataan, tidak naik sendiri (RP-15). Laporan agent lain diverifikasi sebelum diteruskan (RP-10). Karangan yang ketahuan dikembalikan ke versi terakhir yang benar, bukan ditumpuk karangan baru (RP-08). |
| **Aset** | Library dulu, gambar tangan terakhir (RP-25). Lisensi dicek per aset dan dicatat (RP-26). Logo brand tidak pernah dikarang (RP-27). Satu keluarga aset per project (RP-28). |
| **Layout** | Grid dan guide dinyatakan dulu sebelum dekorasi (RP-40), spacing satu skala (RP-41), alignment dibuktikan ukuran (RP-42, RP-49), komponen konsisten di semua breakpoint (RP-43, RP-45). Tier Grid & Layout, RP-40 sampai RP-49 plus RP-111 whitespace/gap longgar. |
| **Proses** | Rahasia tidak bocor (RP-50), perintah destruktif izin per perintah (RP-51), bug direproduksi dulu dan tes tidak dilemahkan agar hijau (RP-52, RP-53), regresi area terkait (RP-54), handoff multi-agent wajib bukti (RP-55), gate akhir jujur sebagian/terhalang (RP-56). Tier Bukti Proses. |

## Skill-nya

| Skill | Urusannya |
|---|---|
| [`receipts`](skills/receipts/SKILL.md) | Inti: mode KAWAL/BONGKAR, routing, prinsip |
| [`receipts-evidence`](skills/receipts-evidence/SKILL.md) | Bukti, verifikasi, menangkap klaim karangan |
| [`receipts-files`](skills/receipts-files/SKILL.md) | Keamanan file, backup, checkpoint, izin hapus |
| [`receipts-report`](skills/receipts-report/SKILL.md) | Laporan jujur, handoff, audit bernomor |
| [`receipts-assets`](skills/receipts-assets/SKILL.md) | Library ikon/font/vektor/ilustrasi/foto/3D + lisensi |
| [`receipts-layout`](skills/receipts-layout/SKILL.md) | Grid & guide, spacing satu skala, alignment terukur, semua breakpoint, bukti screenshot asli |
| [`receipts-motion`](skills/receipts-motion/SKILL.md) | Gerak beralasan: angka easing/durasi, bukti video, review Before/After/Why |
| [`receipts-testing`](skills/receipts-testing/SKILL.md) | Tes beneran, regresi, yang belum dites disebut |
| [`receipts-debugging`](skills/receipts-debugging/SKILL.md) | Reproduksi, akar masalah, perubahan terkecil |
| [`receipts-security`](skills/receipts-security/SKILL.md) | Rahasia, dependensi nyata, perintah destruktif |
| [`receipts-orchestration`](skills/receipts-orchestration/SKILL.md) | Multi-agent: satu pemilik, handoff wajib bukti |
| [`receipts-quality`](skills/receipts-quality/SKILL.md) | Gate akhir sebelum serah terima/rilis |
| [`receipts-ask`](skills/receipts-ask/SKILL.md) | Bertanya & minta keputusan: opsi tercek, satu tap, persetujuan terikat scope |
| [`receipts-progress`](skills/receipts-progress/SKILL.md) | Kemajuan & antrean: status pipeline tidak dicampur, persen punya basis |
| [`receipts-revision`](skills/receipts-revision/SKILL.md) | Revisi & koreksi: satu batch, rekap item-by-item, editan manusia verbatim |
| [`receipts-general`](skills/receipts-general/SKILL.md) | Aturan umum lintas tugas + indeks Build Experience |

Aturan lengkapnya — **124 aturan RP-01 sampai RP-124 dalam tiga belas tier**
(Pantangan, Bukti Dulu, Adab Kerja, Bukti Tampilan, Grid & Layout, Bukti
Proses, Ikon Universal, Taste Design, Ask, Progress, Revision, General,
Build Experience), tanda-tanda vibecoding, dan tes "Buktinya Mana?" (ADA
BUKTINYA / OMONG DOANG) — ada di [`receipts.md`](receipts.md).

## Library aset yang diindeks

Skill `receipts-assets` membawa indeks referensi dengan URL, lisensi
terverifikasi, kegunaan, dan cara pakai tiap library:

| Jenis | Isinya | Indeks |
|---|---|---|
| **Ikon** | Phosphor, Lucide, Tabler, Heroicons, Material Symbols, Simple Icons untuk logo brand, Iconify untuk cari lintas set | [`references/icons.md`](skills/receipts-assets/references/icons.md) |
| **Font** | Google Fonts, Fontshare, plus sumber pasangan font Fontpair, Typewolf, Fontshare Pairs | [`references/fonts.md`](skills/receipts-assets/references/fonts.md) |
| **Vektor** | SVG Repo, Openclipart, dan cara membaca lisensi per file | [`references/vectors.md`](skills/receipts-assets/references/vectors.md) |
| **Ilustrasi** | unDraw, Open Peeps, Open Doodles, Humaaans, Storyset, Blush, ManyPixels, lengkap dengan tier gratis ber-atribusi dan berbayarnya | [`references/illustrations.md`](skills/receipts-assets/references/illustrations.md) |
| **Foto** | Unsplash, Pexels, Pixabay, plus batas orang/brand di dalam foto | [`references/photos.md`](skills/receipts-assets/references/photos.md) |
| **3D, tekstur, pola** | Poly Haven, ambientCG, Kenney, Hero Patterns. Mockup dan gradien belum ada sumber terverifikasi di indeks ini, perlakuannya "cek lisensi" | [`references/more.md`](skills/receipts-assets/references/more.md) |

## File lain di repo ini

| File | Isinya |
|---|---|
| [`AGENTS.md`](AGENTS.md) | Aturan siap copy ke project kamu |
| [`CHECKLIST.md`](CHECKLIST.md) | Checklist "beres" versi non-developer, untuk kamu pegang sendiri |
| [`PROMPTS.md`](PROMPTS.md) | Prompt siap copy untuk minta bukti, checkpoint, dan laporan jujur |
| [`GUIDE.md`](GUIDE.md) | Cara pasang dari nol, tiga jalur jujur. Tidak ada paket installer ajaib; yang ada file, skill pack, dan copy manual |
| [`evals/scenarios.md`](evals/scenarios.md) | 28 skenario uji manual plus 2 skenario negatif, untuk memastikan skill benar-benar mengubah perilaku agent |
| [`docs/candidate-rules.md`](docs/candidate-rules.md) | Kandidat aturan yang belum jadi RP karena belum ada kejadian nyatanya |
| [`CHANGELOG.md`](CHANGELOG.md) | Riwayat versi dan kontribusi |

Template ikut di dalam skill: `assets/` di `receipts`, `receipts-assets`,
dan `receipts-report` (laporan Buktinya Mana?, file kredit aset, kerangka
audit).

## Untuk kontributor

`receipts.md` adalah sumber aturan. Skill inti membawa salinannya di
`skills/receipts/references/rules.md` supaya tetap lengkap saat terpasang
sendirian. Setelah mengedit `receipts.md`:

```bash
scripts/sync-rules.sh      # samakan salinan di dalam skill
python3 scripts/check.py   # frontmatter, link, jumlah aturan, salinan
```

## Kredit

Gw Bywan, brand & motion designer, Depok.
Portfolio: [bywan.my.id](https://bywan.my.id) ·
Threads: [@hello.bywan](https://www.threads.com/@hello.bywan)

Gw mengembangkan ini bersama Wanna, AI agent gw, yang menjadi bahan
pelajaran di
sebagian besar aturan di atas. Tambahan v0.2.0 dan v0.3.0 dibantu Claude
dan ChatGPT, gw saring bareng Wanna; detailnya di
[`CHANGELOG.md`](CHANGELOG.md).

Semangatnya sejalan dengan antislop: periksa dulu, baru bicara. Bedanya,
Receipts, Please menjaga kepercayaan prosesnya, bukan tampilan hasilnya.

Lisensi: MIT, lihat [`LICENSE`](LICENSE). Versi: lihat [`VERSION`](VERSION).
