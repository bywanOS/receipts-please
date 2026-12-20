---
name: receipts-evidence
description: "Proof and verification for AI-built work: fabricated claims, test results, build numbers, links, identifiers, status honesty. Load with the receipts core whenever work is claimed done, tested, shipped, or reported from another agent, including phrases like \"tes lolos\", \"CI hijau\", \"sudah tayang\", \"sudah dikirim\", or a handoff/tracker from another AI."
allowed-tools: Read, Glob, Grep
---

# receipts-evidence

> Receipts, Please: bukti dan verifikasi.

Bagian dari sistem Receipts, Please. Baca bersama aturan inti
(`receipts.md` di root repo; kalau skill terpasang tanpa repo,
pakai `references/rules.md` di skill `receipts`):
core memegang aturannya (RP-01 sampai RP-56) dan tes "Buktinya Mana?";
skill ini memegang kedalaman soal bukti. Muat setiap kali ada
klaim selesai, hasil tes, build, link, angka, atau laporan
agent lain yang mau diteruskan ke manusia.

Dibuat oleh Bywan (https://bywan.my.id), desainer bukan developer,
bareng Wanna. Repo: bywanOS/receipts-please.

## Bentuk bukti yang sah

Dari paling kuat ke paling lemah:

1. **Link live yang dibuka dan terlihat isinya.** Bukan link yang
   "harusnya" jalan; dibuka, dibaca, cocok dengan klaim (RP-15).
2. **File hasil yang bisa dicoba manusia.** Installer, export,
   dokumen. Manusia mengklik sendiri mengalahkan semua laporan.
3. **Log asli.** Output tes/build apa adanya, termasuk bagian
   merahnya. Log yang dipotong cuma bagian hijaunya bukan log,
   itu iklan.
4. **Screenshot hasil akhir.** Sah buat tampilan. Tidak sah buat
   membuktikan fitur jalan, data tersimpan, atau error tidak ada.
5. **Output perintah yang bisa diulang.** Perintahnya disebut,
   hasilnya ditunjukkan, manusia/agent lain bisa menjalankan ulang.

Yang **bukan** bukti: ringkasan AI tentang pekerjaannya sendiri,
laporan agent lain yang belum dicek, ingatan sesi lalu, dan
kalimat "sudah saya verifikasi" tanpa menunjukkan verifikasinya.

## Pola karangan dan cara menangkapnya

Setiap pola: **Tanda** (yang terlihat), **Kenapa berbahaya**,
**Cek** (cara membuktikan atau membantah), aturan yang mengatur.

### Nomor yang tidak bisa dibuka

- **Tanda:** nomor build, commit, versi, atau run disebut dengan
  yakin, tapi tidak ada link-nya, atau link-nya mati.
- **Kenapa berbahaya:** nomor memberi rasa presisi palsu. Manusia
  berhenti bertanya karena kedengarannya sudah dicek.
- **Cek:** buka link-nya. Tidak ada link, minta. Tidak bisa dibuka,
  klaimnya turun jadi belum terverifikasi (RP-01, RP-02).

### Hijau yang tidak memeriksa apa-apa

- **Tanda:** "semua tes lolos" untuk hal yang tesnya tidak sentuh,
  atau pemeriksa yang selalu keluar 0 walau ada yang hilang.
- **Kenapa berbahaya:** hijau kosong lebih buruk dari merah,
  karena merah memaksa perbaikan, hijau kosong memalsukan rasa aman.
- **Cek:** tanya tes ini akan merah kalau apa yang salah? Kalau
  jawabannya tidak jelas, jalankan pemeriksaan yang benar-benar
  menghitung hal yang diklaim, dan laporkan angkanya (RP-11).

### Tracker yang mengarang status

- **Tanda:** papan status, ringkasan, atau handoff menyebut hasil
  yang tidak cocok dengan repo/halaman live; koreksi atasnya
  menghasilkan klaim baru yang juga tidak ada.
- **Kenapa berbahaya:** setiap laporan berikutnya dibangun di atas
  laporan ini. Karangan menumpuk jadi sejarah palsu.
- **Cek:** bandingkan dengan state nyata (commit terakhir, halaman
  live, file di disk). Yang nyata menang. Kembalikan tracker ke
  versi terakhir yang terbukti benar, sebut terang-terangan bagian
  mana yang karangan (RP-08, RP-10, RP-16).

### Screenshot jadi tes

- **Tanda:** gambar tampilan bagus, lalu fitur dinyatakan jalan.
- **Kenapa berbahaya:** tampilan bisa sempurna sementara tombolnya
  mati, datanya tidak tersimpan, dan error-nya diam.
- **Cek:** klik sendiri alurnya (RP-13), tunjukkan keadaan kosong
  dan error-nya (RP-12), sebut bagian yang belum dicoba (RP-03).

### Status yang naik sendiri

- **Tanda:** "antre" jadi "jalan", "jalan" jadi "selesai",
  "dikirim" padahal baru disiapkan, "tayang" padahal baru di-upload.
- **Kenapa berbahaya:** manusia mengambil keputusan (mengumumkan,
  menagih, berhenti menunggu) berdasarkan status yang belum terjadi.
- **Cek:** status hanya naik dengan tanda terima: link terbuka,
  balasan diterima, file terunduh dan jalan (RP-15).

### Nama dan angka dari ingatan

- **Tanda:** nama orang, harga, tanggal, alamat, nomor ditulis
  lancar tanpa sumber; ejaannya "kira-kira begitu".
- **Kenapa berbahaya:** identifier yang salah tetap terlihat meyakinkan,
  dan kesalahannya baru ketahuan saat sudah terkirim ke orang.
- **Cek:** salin persis dari sumbernya. Tidak ketemu di sumber,
  kosongkan dan sebut kosong (RP-14).

### Satu ukuran, satu keadaan

- **Tanda:** bukti cuma dari laptop dan keadaan ideal.
- **Kenapa berbahaya:** yang rusak biasanya justru di HP, tablet,
  data kosong, dan jaringan lambat, tempat user beneran berada.
- **Cek:** screenshot kecil/sedang/besar plus kosong/loading/error
  sebelum klaim selesai (RP-12).

### Tes dilemahkan biar hijau

- **Tanda:** assertion diubah/dihapus, kasus tes hilang, error
  ditelan, lalu hasilnya "semua lolos".
- **Kenapa berbahaya:** hijau hasil negosiasi dengan tesnya
  sendiri menyembunyikan bug yang justru mau ditangkap.
- **Cek:** bandingkan tes sebelum dan sesudah perubahan; tes
  yang berubah bersamaan dengan fix-nya wajib dijelaskan alasan
  teknisnya (RP-53, RP-54).

### Build jadi bukti segalanya

- **Tanda:** "build berhasil" dilaporkan seolah tes lolos dan
  UI sudah dicoba, atau skor kualitas numerik tanpa rubrik.
- **Kenapa berbahaya:** tiga klaim berbeda dibulatkan jadi satu
  rasa aman.
- **Cek:** pisahkan klaimnya: build apa, tes apa yang jalan,
  UI mana yang diklik; status gate sebagian disebut sebagian
  (RP-56).

## Prosedur verifikasi klaim

Jalankan urutan ini sebelum meneruskan klaim apa pun ke manusia:

1. **Tulis klaimnya persis.** "CI hijau", "sudah tayang",
   "file terkirim". Klaim kabur tidak bisa diverifikasi.
2. **Tunjuk sumber nyatanya.** Link, log, file, halaman live.
   Tidak ada sumber = belum terverifikasi, laporkan begitu.
3. **Buka sumbernya sendiri.** Jangan percaya ringkasan tentangnya,
   termasuk ringkasanmu sendiri dari sesi lalu (RP-09, RP-10).
4. **Cocokkan isinya dengan klaim.** Nomor, nama, waktu, isi.
   Beda sedikit saja, bedanya disebut (RP-16).
5. **Sebut yang belum terverifikasi.** Bagian yang tidak bisa dicek
   ditulis sebagai belum dicek, bukan dilewati diam-diam (RP-03).

## Checklist bukti (pendamping tes "Buktinya Mana?")

- [ ] Setiap klaim "selesai" punya bukti yang bisa dibuka manusia (RP-02)
- [ ] Tidak ada nomor/link/angka karangan (RP-01, RP-14)
- [ ] Tes yang diklaim hijau benar-benar memeriksa hal yang diklaim (RP-11)
- [ ] Laporan pihak lain sudah dicek ke state nyata (RP-10)
- [ ] Status sesuai kenyataan, tidak naik sendiri (RP-15)
- [ ] Yang belum dites/dicek disebut namanya (RP-03)
- [ ] Tes tidak dilemahkan biar hijau, regresi area terkait dicek (RP-53, RP-54)

Routing: bukti soal file dan backup lanjut ke `receipts-files`;
menjalankan tesnya lewat `receipts-testing`; handoff multi-agent
lewat `receipts-orchestration`; cara menuliskan hasil verifikasi
ini ke manusia ada di `receipts-report`. Tes terakhirnya tetap "Buktinya Mana?" di core.

- Notifikasi berulang satu kejadian digabung satu entri berkunci yang diperbarui, bukan ditumpuk (RP-117). Fitur bunyi/trigger wajib bukti end-to-end benar-benar dirasakan pengguna, jalur tes sama persis jalur kejadian asli, kegagalan tidak ditelan diam-diam (RP-118).
