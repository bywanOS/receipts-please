# Prompt siap pakai

Copy-paste ke AI agent kamu. Ganti bagian dalam kurung siku.

## Mulai project

> Aku bukan developer. Kerjakan [tugas] satu langkah kecil dulu,
> jangan ubah bagian lain. Sebelum mulai, backup dulu keadaan sekarang
> sebagai checkpoint. Setelah selesai, tunjukkan buktinya:
> screenshot hasilnya dan log tesnya. Kalau ada yang belum dites,
> bilang terang-terangan.

## Minta bukti (RP-02)

> Buktinya mana? Tunjukkan screenshot / log / link-nya,
> jangan cuma bilang sudah beres.

## Satu fix saja (RP-17)

> Perbaiki [masalah] saja, yang lain jangan diubah dulu.
> Setelah itu tunjukkan hasil sebelum dan sesudahnya.

## Checkpoint (RP-18)

> Hasilnya lumayan. Simpan versi ini sebagai checkpoint dulu
> sebelum lanjut ke perubahan berikutnya. Sebutkan nama checkpoint-nya.

## Preview sebelum pasang (RP-06)

> Kirim dulu hasil generate / desainnya ke aku.
> Jangan pasang ke website/aplikasi sebelum aku setujui.

## Cek semua ukuran (RP-12)

> Cek tampilan ini di HP, tablet, dan laptop.
> Kirim screenshot ketiganya. Fix di satu ukuran nggak boleh
> merusak ukuran lain.

## Laporan jujur (RP-21)

> Laporkan pendek saja: apa yang berubah, buktinya apa,
> apa yang belum dites, dan langkah berikutnya apa.
> Jangan ngarang nomor versi, commit, atau hasil tes.

## Aset dari library (RP-25 sampai RP-28)

> Ikon, logo, font, dan ilustrasinya ambil dari library beneran,
> jangan gambar ulang. Satu set ikon saja buat project ini.
> Catat sumber dan lisensi tiap aset di file kredit, dan pasang
> kredit yang wajib. Logo brand ambil dari Simple Icons atau
> sumber resminya, jangan diubah bentuknya.

## Audit hasil yang sudah ada

> Pakai Receipts, Please mode BONGKAR. Audit hasil ini, kasih daftar
> temuan bernomor dengan aturan yang dilanggar dan buktinya.
> Jangan ubah apa pun dulu, aku yang pilih nomor mana yang
> diperbaiki.

## Tes beneran (RP-54)

> Jalankan tes yang relevan pakai perintah dari project ini.
> Tunjukkan perintah dan log hasilnya, sebut apa yang diperiksa.
> Sesudah fix, jalankan ulang kasus yang tadinya gagal dan cek
> regresi area terkait. Yang belum dites sebut namanya.

## Debugging (RP-52, RP-53)

> Reproduksi dulu bug-nya dengan langkah minimal, tangkap error
> persisnya, pisahkan fakta dan dugaan. Perbaiki akar masalahnya
> dengan perubahan sekecil mungkin. Jangan lemahkan tes atau
> telan error biar terlihat hijau.

## Keamanan (RP-50, RP-51)

> Cek tidak ada token, API key, atau isi `.env` yang bocor ke
> chat, commit, log, atau screenshot. Perintah destruktif apa pun
> tulis lengkap perintah dan dampaknya, minta izinku dulu per
> perintah. Nama paket yang kamu sarankan cek dulu ada di
> registry resminya.

## Handoff multi-agent (RP-55)

> Bagi tugasnya dengan satu pemilik per file. Setiap agent
> mengembalikan perubahan, ringkasan, bukti yang bisa dibuka,
> tes yang dijalankan, dan yang belum selesai. Kamu verifikasi
> dari state nyata sebelum meneruskan ke aku.

## Gate akhir (RP-56)

> Sebelum bilang siap rilis, jalankan gate akhir: scope, bukti,
> tes, regresi, keamanan, konsistensi versi/dokumentasi, dan
> handoff. Statusnya jujur: sebagian sebut SEBAGIAN, terhalang
> sebut TERHALANG. Build berhasil bukan berarti tes lolos dan
> UI sudah dicoba.

---

Sumber: [Receipts, Please](https://github.com/bywanOS/receipts-please) oleh [Bywan](https://bywan.my.id) bareng Wanna, AI agent-nya · Threads [@hello.bywan](https://www.threads.com/@hello.bywan).

## Minta opsi keputusan (RP-59, RP-60)

> Jangan tanya mentah. Siapkan 2-3 opsi yang sudah kamu cek,
> konsekuensi tiap opsi, dan rekomendasimu. Aku tinggal pilih.

## Progres apa adanya (RP-67 sampai RP-74)

> Laporkan progres per tahap: antre, build, CI, publish, install,
> vonisku. Sebut nomor dan jam persisnya, persen hanya kalau ada
> basisnya, dan blokirnya apa.

## Revisi satu batch (RP-75, RP-76)

> Catat semua revisiku, kerjakan satu batch, lalu laporan selesai
> sebut lagi revisi apa saja yang kuminta dan status tiap butir.

## Aturan umum (RP-83 sampai RP-92)

> Kata-kataku jangan dikarang, dummy labeli dummy, capability
> yang tidak ada bilang tidak ada, dan aturan platform jangan
> diakali.

## Build experience (RP-93 sampai RP-110)

> Sebelum rilis: tes di perangkatku, manifest terakhir, unduhan
> verifikasi checksum, update tidak boleh downgrade, dan klaim
> ringan pakai angka idle total.
