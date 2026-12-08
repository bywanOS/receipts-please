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
