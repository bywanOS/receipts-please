# Indeks library: ikon

Bagian dari skill `receipts-assets` (Receipts, Please oleh Bywan,
https://bywan.my.id). Lisensi diverifikasi dari sumbernya saat
indeks ini ditulis (Desember 2026); lisensi bisa berubah, cek
ulang sebelum rilis komersial (RP-26). Jumlah ikon tidak dicantumkan
kalau tidak terverifikasi, karena angka cepat basi.

Aturan pakainya: satu project satu set ikon (RP-28), logo brand
selalu dari Simple Icons atau sumber resmi (RP-27), jangan pernah
menggambar ulang ikon yang set-nya ada (RP-25).

## Phosphor Icons

- **URL:** https://phosphoricons.com
- **Lisensi:** MIT. Komersial boleh, kredit terlihat tidak wajib;
  simpan teks lisensi bareng file project.
- **Buat apa:** ikon UI yang butuh banyak ketebalan gaya dalam
  satu keluarga: thin, light, regular, bold, fill, duotone.
  Enak buat produk yang ikonnya muncul di banyak konteks ukuran.
- **Cara pakai:** download SVG per ikon dari situsnya, atau paket
  resmi per framework (`@phosphor-icons/react`, `@phosphor-icons/vue`,
  dan kawan-kawannya). Di desain, pakai file SVG aslinya, jangan
  jiplak ulang.

## Lucide

- **URL:** https://lucide.dev
- **Lisensi:** ISC, dengan ikon turunan Feather tetap MIT.
  Komersial boleh, kredit terlihat tidak wajib; simpan kedua
  teks lisensinya bareng file project.
- **Buat apa:** default aman ikon UI web/app: outline konsisten
  grid 24px, ketebalan garis bisa diatur.
- **Cara pakai:** paket resmi per framework (`lucide-react`,
  `@lucide/vue`, dst) atau SVG per ikon dari situsnya.
  Catatan: Lucide tidak menyediakan logo brand; buat itu pakai
  Simple Icons.

## Tabler Icons

- **URL:** https://tabler.io/icons
- **Lisensi:** MIT. Komersial boleh, kredit terlihat tidak wajib.
- **Buat apa:** cakupan konsep paling luas di antara set MIT:
  kategori teknis, keuangan, dan niche yang set kecil tidak punya.
  Ada varian outline dan filled.
- **Cara pakai:** SVG per ikon dari situsnya, atau paket resmi
  (`@tabler/icons-react`, `@tabler/icons-vue`, dst).

## Heroicons

- **URL:** https://heroicons.com
- **Lisensi:** MIT, dari tim Tailwind CSS. Komersial boleh,
  kredit terlihat tidak wajib.
- **Buat apa:** project Tailwind dan UI yang butuh set kecil
  rapi: outline dan solid, termasuk ukuran mini/micro buat
  ikon kecil.
- **Cara pakai:** paket resmi `@heroicons/react` / `@heroicons/vue`,
  atau SVG dari situsnya. Katalognya kecil; kalau konsep yang
  dibutuhkan tidak ada, itu alasan sah pindah set, sebut alasannya.

## Material Symbols

- **URL:** https://fonts.google.com/icons
- **Lisensi:** Apache 2.0, dari Google. Komersial boleh, kredit
  terlihat tidak wajib; sertakan teks lisensi saat mendistribusikan
  file-nya dan catat perubahan.
- **Buat apa:** produk berbahasa desain Google/Android. Ikonnya
  variable font: weight, fill, grade, optical size diatur lewat
  CSS, bukan ganti file.
- **Cara pakai:** muat sebagai font ikon dari Google Fonts, atau
  ambil SVG per simbol dari situsnya buat desain.

## Simple Icons (logo brand)

- **URL:** https://simpleicons.org
- **Lisensi:** project-nya CC0, tapi disclaimer resminya bilang
  itu tidak berarti semua ikon di dalamnya CC0; data per ikon
  mencantumkan lisensi dan tautan brand guideline kalau diketahui.
  Logo itu sendiri merek dagang pemiliknya.
- **Buat apa:** satu-satunya sumber di indeks ini buat logo brand:
  GitHub, Instagram, WhatsApp, pembayaran, dan sejenisnya.
- **Cara pakai:** download SVG dari situsnya atau paket
  `simple-icons`. Baca disclaimer-nya sebelum pakai. Pakai logo
  buat mengidentifikasi layanan itu (tombol "masuk dengan...",
  tautan profil), jangan ubah bentuknya, jangan jadikan bagian
  logo produkmu, jangan menyiratkan brand itu mendukungmu (RP-27).

## Iconify (pencari lintas set)

- **URL:** https://iconify.design
- **Lisensi:** framework-nya MIT, tapi lisensi itu **tidak**
  menaungi set ikonnya. Tiap set punya lisensi sendiri
  (MIT, Apache, CC BY, CC0, dan lain-lain) dan ditampilkan
  di halaman set-nya.
- **Buat apa:** mencari ikon lintas ratusan set sekaligus, dan
  memakai banyak set lewat satu sintaks komponen.
- **Cara pakai:** cari di katalognya, catat set asal ikonnya,
  lalu cek lisensi set itu sebelum dipakai (RP-26). Ikon dari
  Iconify tanpa catatan set asal adalah utang lisensi.

## Yang dihindari

- **Menggambar ulang ikon** pakai bentuk dasar (lingkaran + garis)
  padahal set di atas punya konsepnya. Hasilnya selalu terlihat
  asal dan tidak konsisten (RP-25).
- **Tier gratis ber-atribusi yang kreditnya lupa dipasang**
  (misalnya Flaticon/Freepik tier gratis): kalau kredit terlihat
  tidak bisa dipasang di hasil akhir, pakai set MIT/ISC/Apache/CC0
  di atas saja.
- **Mencampur gaya garis** dari beberapa set dalam satu layar
  tanpa alasan tertulis (RP-28).
