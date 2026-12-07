# Receipts, Please

**Anti-vibecoding rules for non-developers.**
Bikin aplikasi pakai AI, tanpa vibecoding.

```bash
npx skills add bywanOS/receipts-please
```

Atau satu file saja: download [`receipts.md`](receipts.md), taruh di
folder project, bilang ke AI kamu "baca dan ikuti". Panduan lengkap
buat non-developer ada di [`GUIDE.md`](GUIDE.md).
English summary: [`README.en.md`](README.en.md).

Buat orang yang bukan developer, desainer, creator, editor,
pemilik bisnis, yang lagi bikin aplikasi, website, atau script
pakai bantuan AI. Receipts, Please bukan anti-AI. AI-nya tetap yang
nulis code dan mendesain. Yang dilawan itu kebiasaan asal percaya:
prompt, hasil keluar, langsung dianggap beres, padahal belum ada
buktinya.

> Vibe itu buat draft pertama. Sisanya verifikasi.
> Satu pertanyaan buat semuanya: **buktinya mana? Show me the receipts.**

Dibuat oleh [Bywan](https://bywan.my.id), brand & motion designer,
bukan developer, bareng Wanna, AI agent-nya, setelah AI itu
ketahuan mengarang hasil tes dan commit, menggambar ikon
asal-asalan, dan terlalu vibe-vibe.

## Sebelum dan sesudah

Tanpa Receipts, Please, laporan AI bunyinya begini:

> Sudah beres! Semua tes hijau, ikon sudah saya buat, siap rilis.

Dengan Receipts, Please, laporan yang sama harus bunyi begini:

> Berubah: halaman rilis dan ikon tombol unduh.
> Buktinya: screenshot halaman live terlampir, log tes hijau
> terlampir, ikonnya Phosphor `download-simple` (MIT), logo
> GitHub-nya dari Simple Icons, tercatat di file kredit.
> Belum dites: tampilan tablet.
> Berikutnya: cek tablet, lalu checkpoint.

Bedanya bukan panjangnya. Bedanya, yang kedua bisa kamu buka
dan periksa sendiri. Ikon gambar tangan AI diganti ikon library
beneran, klaim hijau diganti log-nya, dan yang belum dites
disebut namanya.

## Yang dijaga

- **Klaim.** Hasil tes, nomor build, commit, dan link karangan
  dilarang (RP-01). "Selesai" wajib bukti yang bisa dibuka (RP-02).
  Belum dites disebut belum dites (RP-03).
- **File.** Agent tidak bekerja di file asli satu-satunya (RP-04),
  hapus/timpa butuh izin per file (RP-05), checkpoint pas hasil
  "lumayan" (RP-18), preview sebelum pasang ke live (RP-06).
- **Laporan.** Status persis kenyataan, tidak naik sendiri (RP-15).
  Laporan agent lain diverifikasi sebelum diteruskan (RP-10).
  Karangan yang ketahuan dikembalikan ke versi terakhir yang
  benar, bukan ditumpuk karangan baru (RP-08).
- **Aset.** Library dulu, gambar tangan terakhir (RP-25). Lisensi
  dicek per aset dan dicatat (RP-26). Logo brand tidak pernah
  dikarang (RP-27). Satu keluarga aset per project (RP-28).

## Skill-nya

| Skill | Urusannya |
|---|---|
| [`receipts`](skills/receipts/SKILL.md) | Inti: mode KAWAL/BONGKAR, routing, prinsip |
| [`receipts-evidence`](skills/receipts-evidence/SKILL.md) | Bukti, verifikasi, menangkap klaim karangan |
| [`receipts-files`](skills/receipts-files/SKILL.md) | Keamanan file, backup, checkpoint, izin hapus |
| [`receipts-report`](skills/receipts-report/SKILL.md) | Laporan jujur, handoff, audit bernomor |
| [`receipts-assets`](skills/receipts-assets/SKILL.md) | Library ikon/font/vektor/ilustrasi/foto/3D + lisensi |

Aturan lengkapnya, 28 aturan RP-01 sampai RP-28 dalam tiga tier
(Pantangan, Bukti Dulu, Adab Kerja), tanda-tanda
vibecoding, dan tes "Buktinya Mana?" (ADA BUKTINYA / OMONG DOANG) ada di
[`receipts.md`](receipts.md).

## Library aset yang diindeks

Skill `receipts-assets` membawa indeks referensi dengan URL,
lisensi terverifikasi, kegunaan, dan cara pakai tiap library:

- **Ikon:** Phosphor, Lucide, Tabler, Heroicons, Material Symbols,
  Simple Icons buat logo brand, Iconify buat cari lintas set.
  [`references/icons.md`](skills/receipts-assets/references/icons.md)
- **Font:** Google Fonts, Fontshare, plus sumber pasangan font
  Fontpair, Typewolf, Fontshare Pairs.
  [`references/fonts.md`](skills/receipts-assets/references/fonts.md)
- **Vektor:** SVG Repo, Openclipart, dan cara membaca lisensi
  per file.
  [`references/vectors.md`](skills/receipts-assets/references/vectors.md)
- **Ilustrasi:** unDraw, Open Peeps, Open Doodles, Humaaans,
  Storyset, Blush, ManyPixels, lengkap dengan tier gratis
  ber-atribusi dan berbayarnya.
  [`references/illustrations.md`](skills/receipts-assets/references/illustrations.md)
- **Foto:** Unsplash, Pexels, Pixabay, plus batas orang/brand
  di dalam foto.
  [`references/photos.md`](skills/receipts-assets/references/photos.md)
- **3D, tekstur, pola:** Poly Haven, ambientCG, Kenney,
  Hero Patterns. Mockup dan gradien belum ada sumber
  terverifikasi di indeks ini, perlakuannya "cek lisensi".
  [`references/more.md`](skills/receipts-assets/references/more.md)

## File lain di repo ini

- [`AGENTS.md`](AGENTS.md): aturan siap copy ke project kamu.
- [`CHECKLIST.md`](CHECKLIST.md): checklist "beres" versi
  non-developer, buat kamu pegang sendiri.
- [`PROMPTS.md`](PROMPTS.md): prompt siap copy buat minta bukti,
  checkpoint, dan laporan jujur.
- [`GUIDE.md`](GUIDE.md): cara pasang dari nol, tiga jalur jujur.
  Tidak ada paket installer ajaib; yang ada file, skill pack,
  dan copy manual.

## Kredit

Bywan, brand & motion designer, Depok.
Portfolio: [bywan.my.id](https://bywan.my.id) ·
Threads: [@hello.bywan](https://www.threads.com/@hello.bywan)

Dibuat bareng Wanna, AI agent-nya Bywan, yang jadi bahan
pelajaran di sebagian besar aturan di atas.

Semangatnya sejalan dengan antislop: cek dulu, baru ngomong.
Bedanya, Receipts, Please menjaga kepercayaan prosesnya, bukan
tampilan hasilnya.

Lisensi: MIT, lihat [`LICENSE`](LICENSE). Versi: lihat
[`VERSION`](VERSION).
