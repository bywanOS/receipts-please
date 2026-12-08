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
