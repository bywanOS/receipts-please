# Panduan pasang Receipts, Please, dari nol

Buat non-developer. Tidak ada yang perlu di-install pakai terminal
kalau kamu tidak mau. Receipts, Please itu file teks berisi aturan;
AI kamu yang membacanya.

Dibuat oleh Bywan (https://bywan.my.id), desainer bukan developer,
bareng Wanna. Threads: [@hello.bywan](https://www.threads.com/@hello.bywan).
Repo: bywanOS/receipts-please.

## Dulu, ini sebenarnya apa

AI agent (Claude Code, Cursor, Antigravity, Codex, dan sejenisnya)
membaca file aturan di folder project kamu setiap sesi mulai.
File itu biasanya bernama `AGENTS.md`, `CLAUDE.md`, atau
`GEMINI.md`, tergantung tool-nya.

Receipts, Please adalah isi aturan itu: 124 aturan supaya AI kamu
membuktikan hasil kerjanya, menjaga file dan rahasia kamu,
melaporkan dengan jujur, memakai library aset beneran, membangun
layout di atas grid yang rapi di semua ukuran layar, dan
mengetes serta men-debug dengan bukti. Kamu tidak perlu bisa
membaca code buat memakainya; buktinya berbentuk screenshot,
link, log, dan file yang bisa kamu buka sendiri.

## Tiga jalur pasang, pilih satu

### Jalur 1: Satu file (paling gampang)

1. Download `receipts.md` dari repo ini.
2. Taruh di folder project kamu.
3. Bilang ke AI kamu: "Baca receipts.md dan ikuti aturannya.
   Pakai mode KAWAL."

Selesai. File inti itu lengkap sendirian: aturan, dua mode,
tes "Buktinya Mana?". Skill tambahan di jalur 2 cuma menambah kedalaman
per urusan.

### Jalur 2: Skill pack (paling lengkap)

Kalau tool AI kamu mendukung skill (folder berisi `SKILL.md`),
pasang dari repo ini:

```bash
npx skills add bywanOS/receipts-please
```

Perintah itu membaca folder `skills/` di repo ini dan memasang
skill-nya ke tool kamu. Yang terpasang:

- `receipts`: skill inti, routing ke skill lain.
- `receipts-evidence`: bukti dan verifikasi klaim.
- `receipts-files`: keamanan file, backup, checkpoint.
- `receipts-report`: laporan jujur dan audit.
- `receipts-assets`: library ikon/font/ilustrasi/foto/3D,
  lengkap dengan indeks referensinya.
- `receipts-layout`: grid dan guide, spacing satu skala,
  alignment terukur, cek semua breakpoint, bukti screenshot
  asli.
- `receipts-motion`: gerak beralasan ala Emil Kowalski, angka
  easing/durasi, bukti video, review Before/After/Why.
- `receipts-testing`: tes beneran dan regresi area terkait.
- `receipts-debugging`: reproduksi dulu, akar masalah.
- `receipts-security`: rahasia, dependensi, perintah destruktif.
- `receipts-orchestration`: koordinasi multi-agent dan handoff.
- `receipts-quality`: gate akhir sebelum serah terima/rilis.
- `receipts-ask`: bertanya dan minta keputusan tanpa membebani.
- `receipts-progress`: kemajuan dan antrean apa adanya.
- `receipts-revision`: koreksi beruntun ditangani tuntas.
- `receipts-general`: aturan umum lintas tugas plus indeks
  Build Experience.

Jujur soal batasnya: tidak ada paket installer `npx receipts`
atau sejenisnya. Jalur resminya cuma tiga di panduan ini.
Kalau tool kamu tidak mendukung skill, pakai jalur 1 atau 3,
hasil aturannya sama.

### Jalur 3: Copy AGENTS.md manual

1. Download `AGENTS.md` dari repo ini.
2. Taruh di folder project kamu. Kalau project kamu sudah punya
   `AGENTS.md`, jangan timpa: tambahkan isi Receipts, Please-nya di
   bagian bawah file yang sudah ada.
3. Mulai sesi baru di AI kamu. File aturan dibaca saat sesi mulai,
   jadi aturan baru berlaku dari sesi berikutnya.

`CHECKLIST.md` dan `PROMPTS.md` di repo ini buat kamu sendiri:
checklist sebelum percaya kata "beres", dan prompt siap copy
buat minta bukti.

## Sesudah terpasang, yang terjadi

Di awal sesi, AI kamu menentukan mode:

- **KAWAL**: aturan jalan sambil membangun. Ini pilihan normal
  buat pekerjaan baru.
- **BONGKAR**: AI mengaudit hasil yang sudah ada, memberi daftar
  temuan bernomor, kamu pilih nomor mana yang diperbaiki.

Kalau AI bertanya mau mode mana, jawab 1 buat KAWAL, 2 buat BONGKAR.
Sesudah itu, setiap AI bilang selesai, kamu berhak melihat
laporan tes "Buktinya Mana?": daftar cek ADA BUKTINYA / OMONG DOANG dengan bukti per baris.
Tidak ada gate, belum selesai.

## Simpan pilihan mode (opsional)

Biar AI tidak bertanya mode tiap sesi, simpan pilihanmu di
`~/.config/receipts-please/settings.json` (Windows:
`%APPDATA%\receipts-please\settings.json`):

```json
{ "mode": "kawal" }
```

Isinya `kawal`, `bongkar`, atau `ask` (tanya tiap sesi). Contoh
file ada di `skills/receipts/assets/settings.example.json`.
Instruksi sesi ("audit dulu, jangan edit") selalu menang atas
file ini.

## Tiga kalimat yang paling sering kamu pakai

> Buktinya mana?

> Itu saja yang diubah, yang lain jangan dulu. Checkpoint dulu
> sebelum lanjut.

> Ikonnya ambil dari library beneran, jangan gambar ulang.
> Catat sumber dan lisensinya.

## Update

Receipts, Please tidak update sendiri. Buat update: download ulang
`receipts.md` dan folder `skills/` dari repo yang sama, ganti
copy lama, mulai sesi baru. Versi yang kamu punya tertulis di
file `VERSION` di repo ini.

## Kalau macet

- **AI tidak mengikuti aturannya:** pastikan file-nya ada di folder
  project yang benar dan sesi-nya sesi baru. Lalu sebut aturan
  yang dilanggar pakai nomornya, misalnya "itu melanggar RP-02,
  mana buktinya?" Nomor aturan memang dibuat buat ditunjuk.
- **AI bilang tidak bisa membuktikan:** itu jawaban yang sah
  menurut RP-03, asal disebut terang-terangan bagian mana yang
  belum dites dan kenapa.
- **Hasilnya tetap kacau:** pakai mode BONGKAR, minta audit bernomor,
  perbaiki satu nomor satu waktu (RP-17).
