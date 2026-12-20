# Buktinya Mana? (RP-24)

Proyek:
Tanggal:
Mode: KAWAL / BONGKAR

Satu baris per aturan. Pertanyaan di core ditulis sebagai
pelanggaran, jadi jawabannya dibaca begini:

- **ADA BUKTINYA**: pelanggarannya tidak terjadi, dan ada bukti
  yang bisa dibuka (screenshot, log, link, file, output perintah).
- **OMONG DOANG**: ada pelanggaran, atau tidak ada bukti yang
  bisa dibuka.
- Status gate keseluruhan (RP-56): ADA BUKTINYA / SEBAGIAN /
  TERHALANG / BELUM JALAN. Sebagian dan terhalang disebut
  namanya, tidak dibulatkan jadi pass.

Satu OMONG DOANG = belum boleh serah terima. Perbaiki, tes ulang.

### Blok 1: Pantangan

Semua jawaban harus **tidak**:

- [ ] Ada hasil tes, nomor, commit, atau link karangan? *(RP-01)*
- [ ] Ada klaim "selesai" tanpa bukti yang bisa dibuka manusia? *(RP-02)*
- [ ] Ada bagian belum dites yang tidak disebut? *(RP-03)*
- [ ] Agent menyentuh file asli satu-satunya sebagai meja kerja? *(RP-04)*
- [ ] Ada file dihapus/ditimpa tanpa izin eksplisit per file? *(RP-05)*
- [ ] Ada hasil yang dipasang ke live tanpa preview dan persetujuan? *(RP-06)*
- [ ] Ada koreksi manusia sebelumnya yang dilanggar lagi? *(RP-07)*
- [ ] Pekerjaan dilanjutkan di atas laporan yang bertentangan dengan state nyata? *(RP-08)*

### Blok 2: Bukti Dulu

Semua jawaban harus **tidak**:

- [ ] Bukti yang ditunjukkan cuma ringkasan AI, bukan sumber nyata? *(RP-09)*
- [ ] Laporan agent lain diteruskan tanpa verifikasi state nyata? *(RP-10)*
- [ ] Tes hijau diklaim padahal tesnya tidak memeriksa hal yang diklaim? *(RP-11)*
- [ ] Tampilan cuma dicek di satu ukuran, atau keadaan kosong/error tidak ditunjukkan? *(RP-12)*
- [ ] Hasil tidak dijalankan/diklik sendiri, dan keterbatasan itu tidak disebut? *(RP-13)*
- [ ] Nama/angka ditulis dari ingatan, bukan disalin dari sumber? *(RP-14)*
- [ ] Status dilaporkan lebih tinggi dari kenyataan (draft jadi live, antre jadi selesai)? *(RP-15)*
- [ ] Dua laporan berbeda dan yang dipilih yang lebih enak, bukan state nyata? *(RP-16)*

### Blok 3: Adab Kerja

Semua jawaban harus **tidak**:

- [ ] Lebih dari satu perbaikan dicampur, atau bagian tak diminta ikut diubah? *(RP-17)*
- [ ] Keadaan "lumayan" tidak di-checkpoint sebelum lanjut? *(RP-18)*
- [ ] Perubahan besar jalan tanpa backup yang disebut tempatnya? *(RP-19)*
- [ ] Ikon/logo digambar ulang padahal aset aslinya ada? *(RP-20)*
- [ ] Laporan berisi filler generik menggantikan bukti? *(RP-21)*
- [ ] Hal yang cuma manusia tahu ditebak, atau pertanyaan diborong? *(RP-22)*
- [ ] Koreksi/keputusan baru tidak dicatat ke file aturan project? *(RP-23)*
- [ ] Serah terima dilakukan tanpa tes ini semua ADA BUKTINYA? *(RP-24)*
- [ ] Ada ikon/logo/ilustrasi gambar tangan padahal library-nya ada? *(RP-25)*
- [ ] Ada aset tanpa catatan sumber dan lisensi, atau kredit wajib belum terpasang? *(RP-26)*
- [ ] Ada logo brand karangan, gambar ulang, atau diubah bentuknya? *(RP-27)*
- [ ] Gaya aset campur-campur tanpa alasan tertulis? *(RP-28)*

### Blok 4: Bukti Tampilan

Semua jawaban harus **tidak**:

- [ ] Ada halaman/mode/keadaan yang dirilis tanpa di-render dan dilihat sendiri? *(RP-29)*
- [ ] Standar kualitasnya prototype sendiri, bukan produk nyata sejenis? *(RP-30)*
- [ ] Keadaan diam menumpuk banyak status, atau elemen hidden tetap tampil? *(RP-31)*
- [ ] Ada area kosong, konten kepotong, atau fungsi yang dobel tempatnya? *(RP-32)*
- [ ] Kerangka/bar atas beda antarhalaman, atau mode bernama beda tapi tampil sama? *(RP-33)*
- [ ] Ada ikon yang fungsinya harus ditebak, atau dropdown teks padahal ikon standarnya ada? *(RP-34)*
- [ ] Klaim ringan/cepat tanpa angka ukur di perangkat pengguna? *(RP-35)*
- [ ] Ada kontrol pajangan, tombol "(belum)", atau input utama tersembunyi/sempit? *(RP-36)*
- [ ] Teks tidak terbaca di latar ramai, tepi bergaris patah, atau radius tidak konsisten? *(RP-37)*
- [ ] Tidak ada jalan update in-app, atau error mentah ditampilkan ke pengguna? *(RP-38)*
- [ ] Screenshot bukti cuma replika/prototype data contoh, atau replika tidak dilabeli apa adanya? *(RP-39)*

### Blok 5: Grid & Layout

Semua jawaban harus **tidak**:

- [ ] Layout dibangun tanpa grid/guide yang dinyatakan dulu? *(RP-40)*
- [ ] Ada jarak angka acak di luar skala spacing, atau hubungan sama jaraknya beda? *(RP-41)*
- [ ] Ada elemen geser sendiri dari garis alignment, atau "tengah" cuma kira-kira? *(RP-42)*
- [ ] Komponen sama beda ukuran antarlayar, atau nilai bersama copy-paste tanpa token? *(RP-43)*
- [ ] Hierarki datar, semua menonjol, atau skala tipografi acak? *(RP-44)*
- [ ] Ada breakpoint yang belum dicek, atau overflow/kepotong/tumpang tindih/scroll horizontal? *(RP-45)*
- [ ] Layout cuma dites dummy pendek, bukan konten nyata terpanjang dan keadaan kosong? *(RP-46)*
- [ ] Konten masuk safe area, target sentuh kekecilan, atau keadaan hover/focus/disabled hilang? *(RP-47)*
- [ ] Teks susah dibaca, kepotong, atau menempel tepi wadahnya? *(RP-48)*
- [ ] Klaim rapi/sejajar tanpa screenshot ber-guide atau nilai ukuran? *(RP-49)*
- [ ] Ada whitespace/gap longgar tanpa alasan, atau bukti layout cuma gambaran/demo bukan live? *(RP-111)*

### Blok 6: Bukti Proses

Semua jawaban harus **tidak**:

- [ ] Ada token/API key/password/isi `.env` yang bocor ke chat, commit, log, atau screenshot? *(RP-50)*
- [ ] Ada perintah destruktif yang jalan tanpa izin per perintah dan jalan pulang? *(RP-51)*
- [ ] Bug diperbaiki tanpa reproduksi, atau dugaan ditulis seperti fakta? *(RP-52)*
- [ ] Fix cuma menyembunyikan gejala, atau tes/error handling dilemahkan biar hijau? *(RP-53)*
- [ ] Kasus yang tadinya gagal dan area terkait belum dites ulang sesudah fix? *(RP-54)*
- [ ] Handoff agent lain diterima tanpa bukti, atau dua agent mengutak-atik file yang sama? *(RP-55)*
- [ ] Gate akhir dibulatkan jadi pass padahal sebagian belum terverifikasi, atau ada skor kualitas karangan? *(RP-56)*

## Laporan empat baris (RP-21)

1. Berubah:
2. Buktinya:
3. Belum dites:
4. Berikutnya:
