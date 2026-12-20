# Checklist "beres" — versi non-developer

Pakai ini setiap AI bilang pekerjaannya selesai.
Semua kotak harus ke-centang sebelum kamu percaya.

## Bukti

- [ ] Ada screenshot / file hasil / link yang bisa aku buka sendiri (RP-02)
- [ ] Hasil tesnya ditunjukkan (log hijau), bukan cuma dibilang "lolos" (RP-11)
- [ ] Nomor versi / build / commit yang disebut beneran ada (RP-01)
- [ ] Yang belum dites disebut terang-terangan (RP-03)
- [ ] Status sesuai kenyataan: "draft" tidak ditulis "live", "antre" tidak ditulis "selesai" (RP-15)
- [ ] Laporan dari AI/agent lain sudah dicek ke hasil nyatanya, bukan cuma diteruskan (RP-10)

## Keamanan file

- [ ] File asli / file klien nggak ditimpa atau dihapus (RP-04, RP-05)
- [ ] Ada backup atau checkpoint versi bagus terakhir, disebut tempatnya (RP-18, RP-19)
- [ ] Perubahan yang live sudah aku lihat dan setujui dulu (RP-06)
- [ ] Koreksiku yang dulu nggak dilanggar lagi, dan sudah dicatat di file aturan project (RP-07, RP-23)

## Hasil

- [ ] Dicek di HP, tablet, dan laptop (kalau tampilan) (RP-12)
- [ ] Bagian lain yang nggak diminta berubah tetap sama (RP-17)
- [ ] Ikon/logo yang dipakai asli dari library, bukan gambar ulang (RP-25, RP-27)
- [ ] Aku coba sendiri dan beneran jalan, bukan cuma di screenshot AI (RP-13)

## Aset

- [ ] Setiap ikon/font/ilustrasi/foto tercatat sumber dan lisensinya (RP-26)
- [ ] Kredit yang wajib (misalnya Storyset gratis, Hero Patterns) benar-benar terpasang
- [ ] Satu set ikon, satu gaya garis, maksimal dua keluarga font (RP-28)
- [ ] Logo brand dari sumber resmi/Simple Icons, bentuknya tidak diubah (RP-27)

## Tampilan (dari build Nomad)

- [ ] Semua halaman/mode/keadaan sudah di-render dan dilihat AI sendiri sebelum rilis (RP-29)
- [ ] Acuan kualitasnya produk nyata sejenis, bukan prototype sendiri (RP-30)
- [ ] Keadaan diam cuma satu fokus, tidak ada status menumpuk (RP-31)
- [ ] Tidak ada area kosong, konten kepotong, atau fungsi dobel (RP-32)
- [ ] Bar atas/kerangka sama di semua halaman (RP-33)
- [ ] Semua ikon terbaca fungsinya tanpa ditebak (RP-34)
- [ ] Angka CPU/memory diukur di perangkatku, bukan diklaim (RP-35)
- [ ] Semua kontrol pengaturan beneran jalan, input utama jelas tempatnya (RP-36)
- [ ] Teks terbaca di latar ramai, radius konsisten (RP-37)
- [ ] Ada update dari dalam aplikasi, pesan error manusiawi (RP-38)
- [ ] Screenshot-nya aplikasi/build asli yang jalan, replika dilabeli replika (RP-39)

## Grid & Layout

- [ ] Grid-nya dinyatakan dulu: kolom, gutter, margin, container (RP-40)
- [ ] Semua jarak dari satu skala spacing, tidak ada angka acak (RP-41)
- [ ] Elemen segaris di satu garis alignment, yang tengah terbukti ukur (RP-42)
- [ ] Komponen yang sama ukurannya sama di semua layar (RP-43)
- [ ] Satu fokus utama per layar, hierarki teks bertingkat jelas (RP-44)
- [ ] Dicek di semua breakpoint, tidak ada overflow/kepotong/tumpang tindih (RP-45)
- [ ] Dites konten nyata terpanjang dan keadaan kosong, bukan dummy pendek (RP-46)
- [ ] Aman dari notch/safe area, tombol cukup besar ditekan (RP-47)
- [ ] Teks terbaca, tidak kepotong, tidak menempel tepi (RP-48)
- [ ] Klaim rapi dibuktikan screenshot ber-guide atau nilai ukuran (RP-49)
- [ ] Tidak ada whitespace/gap longgar tanpa alasan; isi mengisi wadah sampai padding satu token, gap antar sisi diukur konsisten satu token semua tepi wadah, bukti layout live bukan gambaran (RP-111)
- [ ] Anomali sejenis diaudit sendiri sebelum serah terima: tidak ada kontrol/fungsi dobel dua tempat, teks/ikon tidak kepotong sudut, temuan jelas dibenerin di batch atau dikonfirmasi dengan bukti (RP-112)
- [ ] Paket preview buat memilih/membandingkan berupa matriks/contact sheet sekali pandang, bukan satu item satu halaman; matriks memaksimalkan space halaman (tidak ada area kosong besar, tile sebesar mungkin terbaca); jumlah halaman disebut (RP-113)
- [ ] Berpikir logis: tidak ada penanda dobel (status aktif cukup satu tanda), tiap elemen/langkah punya alasan fungsi, anomali logika diaudit sendiri (RP-114)
- [ ] Elemen ditambah/dicabut/dipindah: layout sekitarnya dihitung ulang (gap, alignment, distribusi ruang), tidak ada bekas susunan lama (RP-115)
- [ ] Elemen berdampingan side by side dicek satu grup: tinggi blok sama/sejajar disengaja, baseline konsisten, gap antar elemen satu token, inset sisi luar konsisten, tidak kepotong/menonjol sebelah (RP-116)
- [ ] Urutan putaran benar: fungsi terbukti dulu, demo disetujui, install sekali, audit live, baru poles, checkpoint sesudah ACC (RP-121)
- [ ] Gerbang ukur visual lolos: padding empat sisi/gap/jarak teks ke tepi diukur angkanya dari screenshot live diperbesar, radius bersarang konsentris, stroke konsisten, tidak ada yang menyentuh/kepotong tepi (RP-122)
- [ ] Yang sudah fix/ACC tidak berubah diam-diam; permukaan disentuh dibandingkan lawan checkpoint terakhir, regresi dibenerin sebelum laporan (RP-123)

## Proses & keamanan

- [ ] Tidak ada token/API key/password/isi `.env` yang bocor ke chat, commit, log, atau screenshot (RP-50)
- [ ] Perintah destruktif (force-push, reset, hapus data) izinnya per perintah, dampaknya disebut (RP-51)
- [ ] Bug direproduksi dulu sebelum diperbaiki, fakta dan dugaan dipisah (RP-52)
- [ ] Fix di akar masalah, tes tidak dilemahkan biar hijau (RP-53)
- [ ] Kasus yang tadinya gagal dan area terkait sudah dites ulang (RP-54)
- [ ] Handoff agent lain ada buktinya dan sudah diverifikasi, satu pemilik per file (RP-55)
- [ ] Gate akhir jujur: sebagian disebut sebagian, tidak ada skor kualitas karangan (RP-56)

## Ikon & taste

- [ ] Ikon universal (tong sampah, play, pause, pensil, plus, silang) tanpa label teks, tooltip tetap ada (RP-57)
- [ ] Tidak ada ikon dobel, layout rapi terukur, sudah direview mata AI sendiri (RP-58)

## Ask: cara AI bertanya

- [ ] Opsi yang diajukan sudah tercek, ada konsekuensi dan rekomendasi (RP-59)
- [ ] Pilihanku bisa satu tap dan dicatat (RP-60)
- [ ] Izin yang kuminta tidak dipakai buat lapisan lain (preview bukan publish) (RP-61)
- [ ] Penolakan/hold-ku dihormati, tidak diakali (RP-62)
- [ ] Aku tidak ditanya ulang soal yang belum kujawab (RP-63)
- [ ] Permukaan yang dikerjakan disebut persis (app/prototype/website) (RP-64)
- [ ] Install/restart di laptopku dikabari dulu (RP-65)
- [ ] Rahasia/identitas kuisi sendiri di tempat resmi, tidak lewat chat (RP-66)

## Progress: laporan kemajuan

- [ ] Aku dikabari saat selesai/jatuh tempo, tidak dobel (RP-67)
- [ ] Nomor build, waktu, dan nama jalur (CI/Build/Release) persis (RP-68)
- [ ] Status tidak dicampur: build jadi bukan live, portable bukan installer (RP-69)
- [ ] Persen kemajuan ada basisnya, publish dilaporkan terpisah (RP-70)
- [ ] Antrean/blokir disebut sebabnya (RP-71)
- [ ] Hasil dilaporkan per bagian dan penyebab, bukan "overall merah" (RP-72)
- [ ] Angka performa sebut metrik dan kondisinya, kekurangan disebut (RP-73)
- [ ] Kegagalan ada dampak dan langkah berikutnya (RP-74)

## Revision: koreksiku

- [ ] Semua revisiku dicatat dan dikerjakan satu batch (RP-75)
- [ ] Laporan selesai merekap revisiku item-by-item (RP-76)
- [ ] Revisi lamaku tidak hilang di versi baru (RP-77)
- [ ] Editanku dikirim verbatim, tidak diubah AI (RP-78)
- [ ] Bagian yang sudah ku-ACC tidak disentuh (RP-79)
- [ ] Bug yang sama diaudit di semua permukaan sejenis (RP-80)
- [ ] Sudah direview lawan versi sebelumnya, push satu kali sesudah vonisku (RP-81)
- [ ] Paket review bisa kunilai, revisi selesai sesudah kucoba di perangkatku (RP-82)

## General

- [ ] Kata-kataku tidak dikarang, bahasa output sesuai penerima (RP-83)
- [ ] Yang cuma aku tahu tidak ditebak AI (RP-84)
- [ ] Redesign berdasarkan riset original, stand-in AI dilabeli (RP-85)
- [ ] Dummy/fallback dilabeli, tidak menyamar asli (RP-86)
- [ ] Capability yang tidak ada disebut tidak ada (RP-87)
- [ ] Tidak ada identitas/sesi/antrean dobel (RP-88)
- [ ] Aturan platform dibaca dan tidak diakali (RP-89)
- [ ] Jalur buntu dicarikan jalan sah lain (RP-90)
- [ ] Memori bersama terkurasi, topik tidak tercampur (RP-91)
- [ ] Fondasi stabil dipakai ulang, file generate tidak diedit tangan (RP-92)

## Build Experience

- [ ] Gestur editor dites gerakannya, deliverable bisa kuedit, aset asli (RP-93, RP-94)
- [ ] Web dibuktikan dari yang tersaji, bukan yang baru diupload (RP-95)
- [ ] Desktop dites di sesi layarku, kerja di laptopku senyap (RP-96)
- [ ] Rilis berurutan, manifest terakhir, unduhan terverifikasi checksum (RP-97)
- [ ] Update tidak downgrade, dataku bertahan (RP-98)
- [ ] Ringan diukur idle total di perangkatku (RP-99)
- [ ] Paket dites mesin bersih/perangkat tertua, media benar-benar berputar (RP-100)
- [ ] Alat cek dibaca angkanya, tes tidak jalan bukan lulus (RP-101)
- [ ] Lingkungan dan fondasi dijaga sebelum perubahan besar (RP-102)
- [ ] Proses panjang ada batas dan tombol batal yang bekerja (RP-103)
- [ ] Status di UI tidak bohong, probe bukan bukti (RP-104)
- [ ] Overflow dirancang, geometri dipaku, kontras dihitung (RP-105)
- [ ] Keadaan selesai/kosong tetap benar sesudah jendela dibuka lagi (RP-106)
- [ ] Platform sekunder tidak dianaktirikan, paritas tidak diklaim (RP-107)
- [ ] Data dan rahasia backend dijaga, fitur dites runtime (RP-108)
- [ ] Metadata dikunci sebelum upload, teks dibuat tool deterministik (RP-109)
- [ ] Format file persis, cleanup terukur, hapus dibedakan (RP-110)

## Kalau ada yang nggak ke-centang

Tanya satu kalimat ini:

> Buktinya mana?

Lalu tunggu buktinya, bukan penjelasan panjangnya.

---

Sumber: [Receipts, Please](https://github.com/bywanOS/receipts-please) oleh [Bywan](https://bywan.my.id) bareng Wanna, AI agent-nya · Threads [@hello.bywan](https://www.threads.com/@hello.bywan).
