---
name: receipts-assets
description: "Real asset libraries instead of hand-drawn AI icons, logos, illustrations, fonts, photos, and 3D: how an agent picks, fetches, credits, and license-checks assets. Load with the receipts core whenever a design or app needs icons, brand logos, fonts, vectors, illustrations, photos, patterns, or 3D."
allowed-tools: Read, Glob, Grep
---

# receipts-assets

> Receipts, Please: aset beneran, bukan gambar tangan AI.

Bagian dari sistem Receipts, Please. Baca bersama aturan inti
(`receipts.md` di root repo; kalau skill terpasang tanpa repo,
pakai `references/rules.md` di skill `receipts`).
Skill ini lahir dari keluhan paling sering soal AI yang mendesain:
ikon dan logo digambar ulang pakai bentuk asal-asalan, hasilnya
kacau, padahal library aslinya ada dan gratis. Aturannya sederhana:
**library dulu, gambar tangan terakhir** (RP-25).

Dibuat oleh Bywan (https://bywan.my.id), desainer bukan developer,
bareng Wanna. Repo: bywanOS/receipts-please.

## Aturan utama

1. **Jangan menggambar ulang yang library-nya ada** (RP-25).
   Ikon UI, logo brand, ilustrasi, font, foto, pola, model 3D:
   cari di indeks referensi skill ini dulu. Menggambar tangan hanya
   boleh kalau tidak ada library yang menutup kebutuhan itu, dan
   hasilnya dilabeli draft sampai manusia menyetujuinya.
2. **Lisensi dicek per aset, lalu dicatat** (RP-26). "Gratis di
   internet" bukan lisensi. Setiap aset yang dipakai dicatat di
   file kredit project: nama aset, sumber, lisensi, perlu kredit
   atau tidak. Lisensi tidak jelas = tulis "cek lisensi" dan
   jangan klaim bebas pakai.
3. **Logo brand tidak pernah dikarang** (RP-27). Ambil dari sumber
   resmi brand-nya atau Simple Icons. File-nya boleh CC0, tapi
   logo itu merek dagang pemiliknya: pakai buat mengidentifikasi
   layanan itu, jangan diubah bentuknya, jangan dipakai seolah
   brand itu mendukung produkmu.
4. **Satu keluarga per project** (RP-28). Satu set ikon, satu
   ketebalan garis, maksimal dua keluarga font. Campur lima gaya
   ikon dalam satu layar adalah tanda paling jelas hasil AI asal.

## Indeks referensi

Detail tiap library (URL, lisensi, kegunaan, cara pakai) ada di
folder `references/` skill ini. Lisensi di sana diverifikasi dari
sumbernya saat indeks ditulis; lisensi bisa berubah, jadi cek
ulang halaman lisensinya sebelum rilis komersial (RP-26).

- `references/icons.md` — ikon UI dan logo brand: Phosphor,
  Lucide, Tabler, Heroicons, Material Symbols, Simple Icons, Iconify.
- `references/fonts.md` — font dan pasangan font: Google Fonts,
  Fontshare, Fontpair, Typewolf, Fontshare Pairs.
- `references/vectors.md` — vektor dan SVG umum: SVG Repo,
  Openclipart, plus cara membaca lisensi per file.
- `references/illustrations.md` — ilustrasi: unDraw, Open Peeps,
  Open Doodles, Humaaans, Storyset, Blush, ManyPixels.
- `references/photos.md` — foto: Unsplash, Pexels, Pixabay.
- `references/more.md` — 3D, tekstur, HDRI, pola latar:
  Poly Haven, ambientCG, Kenney, Hero Patterns. Mockup dan
  gradien: belum ada sumber yang lisensinya terverifikasi di
  indeks ini, jadi perlakuannya "cek lisensi" per situs.

## Cara agent memilih aset

1. **Tentukan kebutuhannya persis.** Ikon UI 24px buat tombol,
   logo brand buat footer, ilustrasi buat keadaan kosong,
   foto buat hero. Kebutuhan kabur menghasilkan aset asal.
2. **Cari di satu library dulu.** Mulai dari pilihan pertama di
   indeks untuk kategori itu. Pindah library hanya kalau yang
   pertama tidak punya yang dibutuhkan, dan sebut alasannya.
3. **Cek lisensinya sebelum download.** Baca kolom lisensi di
   indeks, lalu halaman lisensi sumbernya kalau ragu. Perhatikan
   tiga hal: boleh komersial atau tidak, wajib kredit atau tidak,
   boleh diubah/didistribusikan ulang atau tidak.
4. **Ambil file aslinya.** SVG buat ikon/vektor, file font resmi
   buat font, resolusi cukup buat foto. Jangan menjiplak ulang
   dari screenshot, jangan menggambar ulang dari ingatan (RP-14, RP-25).
5. **Catat kreditnya saat itu juga** (RP-26), bukan nanti:
   nama aset, sumber + URL, lisensi, tanggal ambil. File kredit
   project adalah buktinya (RP-02). Kerangkanya ada di
   `assets/CREDITS.md` skill ini; salin ke project dan isi
   per aset.
6. **Tunjukkan hasilnya ke manusia** sebelum dipasang ke live
   (RP-06), di semua ukuran yang relevan (RP-12). Ikon yang bagus
   di 48px bisa jadi bubur di 16px; cek ukuran pakai sebenarnya.

## Memilih set ikon (ringkas)

- Butuh banyak ketebalan gaya dalam satu keluarga: **Phosphor**.
- Default aman buat UI web/app: **Lucide**.
- Butuh cakupan konsep paling luas: **Tabler**.
- Project Tailwind, set kecil rapi: **Heroicons**.
- Bahasa desain Google/Android: **Material Symbols**.
- Logo brand (GitHub, Instagram, WhatsApp, dst): **Simple Icons**,
  tidak pernah dari set ikon UI dan tidak pernah digambar ulang.
- Mencari lintas set sekaligus: **Iconify**, tapi lisensi mengikuti
  set asalnya, bukan Iconify-nya. Cek per set.

Satu project, satu set. Ikon dari set lain hanya kalau set utama
tidak punya konsepnya, dan gaya garisnya disamakan semampunya,
dengan catatan di file kredit kenapa dicampur (RP-28).

## Font

- Mulai dari **Google Fonts** (open license, kebanyakan SIL OFL)
  atau **Fontshare** (gratis personal + komersial, file tidak
  boleh dijual/didistribusikan ulang). Detail di `references/fonts.md`.
- "Gratis download" tidak sama dengan gratis komersial. Font
  "free for personal use" di project klien adalah pelanggaran,
  bukan wilayah abu-abu.
- Pasangan font dicari dari sumber pasangan (Fontpair, Typewolf,
  Fontshare Pairs), lalu dites pakai teks asli project di ukuran
  asli, bukan teks contoh situsnya.
- File font yang didistribusikan bareng aplikasi/website mengikuti
  lisensinya: OFL boleh dibundel dengan teks lisensinya; file
  Fontshare jangan diteruskan ke klien, klien download sendiri.

## Kredit dan atribusi

- **CC0 / MIT / ISC / Apache / OFL:** tidak perlu kredit terlihat
  di hasil akhir; teks lisensi tetap disimpan bareng file project.
- **CC BY dan tier gratis ber-atribusi** (Storyset, Hero Patterns,
  Flaticon/Freepik tier gratis): kredit terlihat adalah syarat
  lisensinya, bukan sopan santun. Tulis kreditnya, tautkan
  sumber dan lisensinya, sebut kalau diubah.
- **Ragu:** kasih kredit dan catat "cek lisensi". Kredit berlebih
  tidak pernah melanggar; kredit yang hilang bisa.

## Checklist aset (pendamping tes "Buktinya Mana?")

- [ ] Tidak ada ikon/logo/ilustrasi gambar tangan padahal library-nya ada (RP-25)
- [ ] Setiap aset tercatat: nama, sumber, lisensi, kredit perlu/tidak (RP-26)
- [ ] Logo brand dari sumber resmi/Simple Icons, bentuk tidak diubah (RP-27)
- [ ] Satu set ikon, satu gaya garis, maksimal dua keluarga font (RP-28)
- [ ] Atribusi yang wajib benar-benar terpasang dan terlihat
- [ ] Aset dicek di ukuran pakai sebenarnya, bukan cuma preview besar (RP-12)

Routing: membuktikan aset terpasang dan tampil benar adalah
urusan `receipts-evidence`; file aset asli dan backup-nya ikut
aturan `receipts-files`; kredit dan lisensi dilaporkan lewat
`receipts-report`. Tes terakhirnya tetap "Buktinya Mana?" di core.
