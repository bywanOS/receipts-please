# Kandidat aturan (belum jadi RP)

Prinsip repo ini: setiap aturan menutup satu lubang yang pernah
kejadian. Daftar ini kandidat yang belum punya kejadian nyata
yang cukup kuat di project Bywan, jadi belum jadi aturan resmi.
Satu kandidat naik jadi RP berikutnya kalau kejadiannya nyata
dan dicatat, bukan karena kedengarannya bagus.

Sudah naik dari daftar ini:

- K1 rahasia tidak boleh bocor → **RP-50** (API key, token, dan
  secret update pernah hidup di project nyata; sekali bocor
  tidak bisa ditarik kembali).
- K2 perintah destruktif butuh izin per perintah → **RP-51**
  (agent pernah menghapus file project asli satu-satunya;
  generalisasi RP-05 ke luar file).

Kalau kandidat lain disetujui, yang disentuh: `receipts.md`
(aturan + blok "Buktinya Mana?"), salinannya di
`skills/receipts/references/rules.md` (jalankan
`scripts/sync-rules.sh`), `AGENTS.md`, `CHECKLIST.md`, angka
jumlah aturan di README, README.en, GUIDE, dan skill yang
relevan. Lalu jalankan `python3 scripts/check.py`.

## K3: Paket dan dependensi dicek nyata

Nama paket yang disarankan AI diperiksa ada di registry resminya
(npm, PyPI), populer atau tidak, dan ejaannya persis, sebelum
di-install. Nama paket karangan bisa dipasangi paket jahat oleh
orang lain. Alur pemeriksaannya sudah hidup di skill
`receipts-security` di bawah RP-01 dan RP-14; yang belum ada
adalah kejadian nyata paket karangan di project Bywan.
Tier yang cocok: Bukti Dulu.

## K4: Data pengguna dan database butuh backup sendiri

Migrasi database atau perubahan data nyata hanya setelah ada
export yang bisa dikembalikan dan diuji. Backup file project
(RP-19) tidak otomatis mencakup isi database. Belum ada kejadian
data hilang di project Bywan; kandidat ini menunggu kejadian
atau keputusan manusia.
Tier yang cocok: Adab Kerja, perluasan RP-19.

## Draft RP-121: Fungsi jalan dulu, tampilan dipoles sesudahnya

Status: NAIK RESMI jadi RP-121 di receipts.md 2026-12-12 atas perintah Mr Wan "perbarui receipt", bareng RP-122 gerbang ukur visual dan RP-123 kunci regresi. Masih draft lokal v0.4.0, belum publish. Teks di bawah ini arsip draft aslinya.
Lahir dari Nomad: revisi datang beruntun semalaman, tampilan dan
fungsi dikerjakan campur, akibatnya demo menumpuk, install ditahan
lama, dan banyak hal baru ketahuan belum jalan setelah dilihat
pengguna. Kata Mr Wan: "jalanin dulu aja semua fungsi-fungsinya,
tampilannya setelah itu" dan workflow harus efektif, tidak
ngulang-ngulang, bukan vibe-vibe yang penting jadi.

### Workflow satu putaran

1. **Kunci daftar fungsi.** Tulis fungsi yang harus jalan sebagai
   daftar cek, bukan kesan. Tiap fungsi punya cara bukti: diklik,
   didengar, diukur, atau dilihat datanya berubah. Fungsi tanpa
   cara bukti belum siap dikerjakan.
2. **Satu batch revisi.** Koreksi yang datang beruntun dicatat
   semua, dikerjakan satu batch. Batch ditutup sebelum batch
   berikutnya dibuka; koreksi baru masuk antrean, bukan menyela
   batch yang sedang dibuktikan, kecuali memblokir fungsi.
3. **Fungsi dulu, tampilan seadanya.** Bangun sampai fungsi jalan
   dengan tampilan cukup terbaca. Jangan poles spacing, ikon, dan
   animasi di permukaan yang fungsinya belum terbukti, karena
   poles itu akan diulang kalau alurnya berubah.
4. **Demo sebelum install.** Tunjukkan demo render/preview satu
   paket matriks. Yang tidak bisa didemo (klik asli, bunyi,
   hover, topmost, glitch) ditulis jujur BELUM ADA DEMO beserta
   bukti live yang dibutuhkan. Demo bukan bukti fungsi.
5. **Install sekali.** Sesudah demo disetujui, install satu kali
   senyap, data dan setting pengguna utuh, versi dan hash
   diverifikasi. Bukan install tiap revisi kecil.
6. **Audit fungsi live.** Di perangkat pengguna, jalankan daftar
   cek langkah 1 satu-satu. Hasilnya tiga status saja: jalan,
   belum terbukti, gagal. Yang gagal kembali ke batch berikut
   dengan akar masalah, bukan tambalan.
7. **Baru poles visual.** Fungsi yang sudah jalan dan tidak akan
   berubah alurnya baru dipoles: grid, gap satu token, ikon,
   kontras, semua breakpoint. Rasa visual desainer dipakai di
   tahap ini, di atas alur yang sudah tetap.
8. **Checkpoint.** Pengguna bilang lumayan/ACC: simpan keadaan
   itu (commit/backup + catatan versi) sebelum putaran berikut.
   Tanpa checkpoint, putaran berikut tidak mulai.

### Yang membuat tidak ngulang

- Satu permukaan satu pemilik, satu batch satu penutup.
- Revisi lama dibawa ke versi berikut dan direkap item-by-item;
  yang sudah ACC dikunci, tidak dibuka lagi tanpa alasan.
- Audit anomali sejenis di batch yang sama, supaya pengguna
  tidak menemukan cacat yang sama satu-satu.
- Bukti dibedakan: demo render, tes lokal, dan bukti live di
  perangkat pengguna tidak pernah dicampur dalam satu klaim.
- Persentase kemajuan dari daftar cek yang terhitung, publish
  dihitung terpisah; angka tidak naik dari demo.
- Berhenti di gerbang: fungsi belum jalan berarti belum poles,
  demo belum disetujui berarti belum install, audit live belum
  jalan berarti belum checkpoint.

### Peran

Pengguna desainer memegang rasa visual dan vonis; agent memegang
daftar fungsi, bukti, dan audit. Tidak perlu jadi UI/UX designer
untuk workflow ini: alur dan fungsi dibuktikan dulu, visual
dipoles sesudahnya oleh mata yang memang desainer.
