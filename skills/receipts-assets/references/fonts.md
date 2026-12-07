# Indeks library: font

Bagian dari skill `receipts-assets` (Receipts, Please oleh Bywan,
https://bywan.my.id). Lisensi diverifikasi dari sumbernya saat
indeks ini ditulis (Desember 2026); cek ulang sebelum rilis
komersial (RP-26).

Pelajaran utamanya: **gratis download tidak sama dengan gratis
komersial.** Font "free for personal use" yang dipakai di project
klien, logo, kemasan, atau video monetisasi adalah pelanggaran
lisensi. Kalau halaman font-nya tidak bilang boleh komersial,
anggap tidak boleh.

## Google Fonts

- **URL:** https://fonts.google.com
- **Lisensi:** semua keluarga di katalognya open license, kebanyakan
  SIL Open Font License (OFL) 1.1, sebagian Apache 2.0 atau lisensi
  terbuka lain; lisensi tiap keluarga ditampilkan di halaman
  keluarganya. Komersial boleh: website, aplikasi, cetak, logo.
- **Buat apa:** titik mulai paling aman buat hampir semua project.
  Embedding web, self-hosting, dan bundling ke aplikasi ditanggung
  OFL, dengan teks lisensi ikut disertakan.
- **Cara pakai:** muat lewat CSS Google Fonts, atau download file
  keluarganya buat desain/desktop dan self-hosting. Catat nama
  keluarga + lisensinya di file kredit project (RP-26).
- **Catatan OFL:** font-nya tidak boleh dijual sendirian sebagai
  file font; versi modifikasi tidak boleh memakai reserved font
  name. Memakai font-nya di desain dan produk boleh.

## Fontshare

- **URL:** https://fontshare.com
- **Lisensi:** gratis personal dan komersial. Dua jalur lisensi:
  keluarga ITF di bawah ITF Free Font License, dan keluarga
  open-source di bawah SIL OFL. Cek lisensi keluarga yang dipilih
  di halamannya.
- **Buat apa:** font berkualitas foundry yang tidak terasa seperti
  pilihan default semua orang: branding, editorial, website.
  Contoh keluarga yang dikenal: Satoshi, General Sans, Clash Display.
- **Cara pakai:** download kit-nya (desktop + web) atau pakai CSS
  API-nya. 
- **Batas penting:** file font Fontshare tidak boleh dijual atau
  didistribusikan ulang sebagai file. Jangan meneruskan file-nya
  ke klien/agensi/percetakan; mereka download sendiri dari
  Fontshare. Ini beda dari OFL, dan sering kelewat.

## Mencari pasangan font

Pasangan dicari dari sumber pasangan, lalu **dites pakai teks asli
project di ukuran asli**. Contoh di situs pasangan tidak membuktikan
teks aslimu terbaca.

- **Fontpair** (https://fontpair.co): pasangan Google Fonts
  terkurasi, heading + body. Buat daftar pendek awal.
  Catatan: layanannya freemium; font-nya sendiri dari Google Fonts
  dan lisensinya mengikuti Google Fonts.
- **Typewolf** (https://www.typewolf.com): referensi tipografi
  dari website nyata, rekomendasi pasangan dan alternatif font.
  Buat melatih mata dan arah, bukan tempat download. Ada panduan
  berbayar; sebagian isinya gratis.
- **Fontshare Pairs**: pasangan siap pakai di dalam katalog
  Fontshare sendiri, di situs Fontshare. Lisensi font-nya
  mengikuti Fontshare di atas.
- **Google Fonts sendiri**: halaman tiap keluarga menyarankan
  pasangan populer buat keluarga itu. Mulai dari sini kalau satu
  font-nya sudah pasti.

## Aturan pakai font di Receipts, Please

1. Maksimal dua keluarga per project: satu display/heading,
   satu body/UI. Keluarga ketiga butuh alasan tertulis (RP-28).
2. Lisensi keluarga yang dipakai dicatat di file kredit:
   nama, sumber, lisensi (RP-26).
3. Font buat logo: pastikan lisensinya mengizinkan pemakaian
   komersial dan logo. OFL dan Fontshare mengizinkan; font
   "personal use" tidak.
4. Jangan mengubah file font (subset, rename, convert) kecuali
   lisensinya mengizinkan; OFL mengizinkan dengan syarat,
   lisensi Fontshare membatasi. Ragu, pakai file apa adanya.
5. Teks contoh buat menilai font adalah teks asli project:
   judul terpanjang, label tombol, angka, dan bahasa yang
   benar-benar dipakai user, termasuk karakter khususnya.
