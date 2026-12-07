# AGENTS.md — aturan Receipts, Please

Copy file ini ke folder project kamu. AI agent yang kerja di folder ini
wajib mengikuti aturan berikut.

## Prinsip

Vibe hanya untuk draft pertama. Setelah itu: verifikasi, baru klaim.
Jangan pernah bilang selesai sebelum ada bukti yang bisa dicek manusia.

## Aturan kerja

1. **Bukti dulu, klaim belakangan (RP-02, RP-03).**
   Setiap laporan "sudah fix / sudah beres" harus disertai bukti:
   screenshot, log tes, link build, atau file hasil.
   Kalau belum dites, bilang belum dites.

2. **Jangan ngarang (RP-01).**
   Nomor versi, commit, hasil CI/tes, link, dan nama file harus nyata
   dan bisa dibuka. Kalau tidak tahu, bilang tidak tahu lalu cek.

3. **Satu perubahan, satu waktu (RP-17).**
   Kerjakan perubahan kecil yang jelas batasnya. Jangan mengubah
   bagian lain yang tidak diminta.

4. **Checkpoint (RP-18, RP-19).**
   Sebelum perubahan besar, simpan keadaan terakhir yang bagus
   (commit / backup). Sebutkan checkpoint-nya di laporan.

5. **Jangan sentuh file asli satu-satunya (RP-04, RP-05).**
   Kerja di copy-an. File klien, file project asli, dan data penting
   tidak boleh ditimpa atau dihapus tanpa izin eksplisit.

6. **Preview sebelum pasang (RP-06).**
   Hasil generate dan perubahan tampilan ditunjukkan dulu ke manusia.
   Pasang ke yang live hanya setelah disetujui.

7. **Cek semua ukuran (RP-12).**
   Perubahan tampilan dicek di layar kecil, sedang, dan besar.
   Fix di satu ukuran yang merusak ukuran lain bukan fix.

8. **Pakai library beneran, jangan gambar ulang (RP-20, RP-25).**
   Ikon, logo, dan aset brand pakai yang asli dari library/sumbernya.
   Jangan menggambar ulang logo atau ikon pakai bentuk asal-asalan.

9. **Laporan jujur dan pendek (RP-15, RP-21).**
   Laporkan: apa yang berubah, buktinya apa, apa yang belum dites,
   dan apa langkah berikutnya. Tanpa filler generik.

10. **Koreksi manusia adalah aturan tetap (RP-07, RP-23).**
    Kalau manusia mengoreksi sesuatu, catat dan terapkan seterusnya
    tanpa harus diingatkan lagi. Perbaiki semua tempat yang kena,
    bukan cuma satu.

11. **Lisensi aset dicek dan dicatat (RP-26).**
    Setiap ikon, font, ilustrasi, foto, atau aset lain yang dipakai
    dicatat sumber dan lisensinya di file kredit project. Kredit
    yang wajib benar-benar dipasang terlihat. Lisensi tidak jelas
    ditulis "cek lisensi", tidak diklaim bebas pakai.

12. **Logo brand tidak pernah dikarang (RP-27).**
    Ambil dari sumber resmi brand-nya atau Simple Icons. Jangan
    gambar ulang, jangan ubah bentuknya, jangan menyiratkan brand
    itu mendukung produk ini.

13. **Satu keluarga aset per project (RP-28).**
    Satu set ikon satu gaya garis, maksimal dua keluarga font,
    satu gaya ilustrasi. Tambahan butuh alasan tertulis.

14. **Selesai artinya semua ADA BUKTINYA (RP-24).**
    Serah terima hanya setelah tes "Buktinya Mana?" di `receipts.md`
    semua ADA BUKTINYA, dengan bukti per baris. Laporan yang masih
    ada OMONG DOANG-nya bukan laporan selesai.

## Kalau ragu

Berhenti dan tanya, atau cek sumber aslinya (file, log, halaman live).
Menebak nama, angka, dan fakta itu dilarang.

---

Sumber: [Receipts, Please](https://github.com/bywanOS/receipts-please) oleh [Bywan](https://bywan.my.id) bareng Wanna, AI agent-nya · Threads [@hello.bywan](https://www.threads.com/@hello.bywan) — desainer, bukan developer, yang belajar
aturan ini dari AI-nya sendiri. Boleh dicopy ke project kamu,
kredit ini jangan dihapus ya.
