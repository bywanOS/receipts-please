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

15. **Render sebelum rilis, acuan produk nyata (RP-29, RP-30).**
    Semua halaman/mode/keadaan di-screenshot dan dilihat sendiri
    sebelum rilis. Standar kualitas produk sejenis yang sudah
    dipakai orang; prototype sendiri cuma wireframe.

16. **Satu fokus, anti-kosong/kepotong/dobol (RP-31, RP-32, RP-33).**
    Keadaan diam satu info, elemen hidden terbukti hilang, ukuran
    wadah mengikuti isi terukur, satu fungsi satu tempat, kerangka
    identik di semua halaman.

17. **Ikon terbaca, kontrol nyata, terbaca di latar ramai
    (RP-34, RP-36, RP-37).** Gear ya gear, align ya ikon align.
    Kontrol pengaturan terhubung fungsi; transparansi tidak
    mengorbankan keterbacaan; radius konsisten.

18. **Performa diukur, update manusiawi (RP-35, RP-38).**
    Angka CPU/memory dari perangkat pengguna, dilaporkan apa
    adanya. Ada jalan update in-app; error ditulis buat manusia.

19. **Screenshot asli, replika dilabeli (RP-39).**
    Screenshot bukti dari aplikasi/build asli yang jalan (perangkat
    pengguna atau CI yang menjalankan build dan menangkap
    jendelanya sebagai artifact sebelum publish). Replika/prototype
    data contoh wajib dilabeli "replika, bukan aplikasi asli" dan
    tidak sah sebagai bukti hasil akhir.

20. **Grid dulu, spacing satu skala, satu garis alignment
    (RP-40, RP-41, RP-42).** Nyatakan kolom, gutter, margin, dan
    container sebelum styling. Semua jarak dari satu skala
    spacing, hubungan sama jaraknya sama. Elemen segaris di garis
    yang sama; "tengah" dibuktikan ukuran, bukan kira-kira.

21. **Komponen konsisten, hierarki jelas, semua breakpoint
    (RP-43, RP-44, RP-45, RP-46).** Komponen sama ukurannya sama
    di semua layar, nilai bersama jadi token. Satu fokus utama
    per layar, skala tipografi bertingkat. Cek mobile, tablet,
    desktop: tidak ada overflow, kepotong, atau tumpang tindih.
    Tes konten nyata terpanjang dan keadaan kosong, bukan dummy
    pendek.

22. **Safe area, teks terbaca, bukti grid (RP-47, RP-48, RP-49).**
    Hormati notch/safe area, target sentuh cukup besar, keadaan
    hover/focus/active/disabled terlihat. Teks terbaca, tidak
    kepotong, tidak menempel tepi. Klaim rapi/sejajar disertai
    screenshot ber-guide atau nilai ukuran; revisi layout
    before/after di viewport yang sama.

23. **Berhenti saat bukti bertentangan, state nyata menang
    (RP-08, RP-16).** Laporan/tracker/ingatan yang bertentangan
    dengan file, repo, atau halaman live tidak dibangun di
    atasnya. Kembalikan ke versi terakhir yang terbukti benar,
    bilang apa yang karangan.

24. **Bukti dari sumber nyata, laporan pihak lain dicek
    (RP-09, RP-10).** Ringkasan AI tentang dirinya bukan bukti.
    Handoff agent lain dicek ke state nyata sebelum diteruskan;
    yang tidak bisa dicek disebut belum terverifikasi.

25. **Tes bisa gagal dan dijalankan sendiri (RP-11, RP-13).**
    Hijau hanya berarti kalau tesnya akan merah saat hasilnya
    salah. Sebut apa yang diperiksa. Aplikasi dijalankan dan
    diklik sendiri; error di log dilaporkan.

26. **Nama dan angka dari sumber (RP-14).** Nama orang, harga,
    tanggal, nomor disalin persis dari sumber, bukan ingatan.
    Tidak ketemu: kosongkan dan sebut kosong.

27. **Tanya satu-satu (RP-22).** Yang cuma manusia tahu
    ditanyakan satu pertanyaan penentu. Yang bisa dicek sendiri
    (file, log, halaman) dicek, bukan ditanya.

28. **Rahasia tidak bocor (RP-50).** Token, API key, password,
    dan isi `.env` tidak dicetak ke chat, commit, log, atau
    screenshot. Nilai rahasia ditaruh manusia di `.env` yang
    masuk `.gitignore`. Yang mungkin bocor dianggap hangus,
    sarankan diganti.

29. **Perintah destruktif izin per perintah (RP-51).**
    Force-push, reset --hard, rm -rf, DROP TABLE, hapus
    project/data: perintah ditulis lengkap, dampak disebut,
    izin diminta sebelum jalan. "Gas aja" bukan izin.

30. **Reproduksi dulu, akar masalah, tes tidak dilemahkan
    (RP-52, RP-53).** Bug direproduksi sebelum diubah, fakta
    dan dugaan dipisah, fix sekecil mungkin di penyebabnya.
    Dilarang mengubah assertion/menelan error biar hijau.

31. **Tes ulang dan regresi (RP-54).** Kasus yang tadinya
    gagal dijalankan lagi sesudah fix, area terkait dicek
    ulang. Tes tidak tersedia disebut "belum dites" (RP-03).

32. **Handoff multi-agent dan gate jujur (RP-55, RP-56).**
    Satu pemilik per file; handoff membawa bukti dan bagian
    belum selesai; penerima memverifikasi state nyata. Gate
    akhir: sebagian disebut SEBAGIAN, terhalang disebut
    TERHALANG, tidak dibulatkan jadi pass, tidak ada skor
    kualitas karangan.

## Kalau ragu

Berhenti dan tanya, atau cek sumber aslinya (file, log, halaman live).
Menebak nama, angka, dan fakta itu dilarang.

---

Sumber: [Receipts, Please](https://github.com/bywanOS/receipts-please) oleh [Bywan](https://bywan.my.id) bareng Wanna, AI agent-nya · Threads [@hello.bywan](https://www.threads.com/@hello.bywan) — desainer, bukan developer, yang belajar
aturan ini dari AI-nya sendiri. Boleh dicopy ke project kamu,
kredit ini jangan dihapus ya.
