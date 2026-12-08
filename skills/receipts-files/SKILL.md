---
name: receipts-files
description: "File safety for AI agents: never work on originals, backups, checkpoints, delete/overwrite permission, preview before applying to live. Load with the receipts core whenever an agent touches a real project folder."
allowed-tools: Read, Glob, Grep
---

# receipts-files

> Receipts, Please: keamanan file.

Bagian dari sistem Receipts, Please. Baca bersama aturan inti
(`receipts.md` di root repo; kalau skill terpasang tanpa repo,
pakai `references/rules.md` di skill `receipts`).
Skill ini memegang satu kenyataan sederhana: agent AI bisa
menghapus file, dan file yang hilang tidak peduli niatnya baik.
Aturan di sini mencegah kehilangan yang tidak bisa dibatalkan.

Dibuat oleh Bywan (https://bywan.my.id), desainer bukan developer,
bareng Wanna. Repo: bywanOS/receipts-please. Skill ini ada karena
file project asli pernah hilang di tangan agent.

## Tiga zona file

Sebelum menyentuh folder apa pun, petakan isinya ke tiga zona:

| Zona | Isinya | Aturan |
|---|---|---|
| **Asli** | File project satu-satunya, file klien, data yang tidak bisa dibuat ulang | Agent tidak bekerja di sini. Baca boleh, ubah tidak (RP-04) |
| **Kerja** | Copy-an project, folder build, hasil generate | Di sinilah agent bebas bekerja |
| **Arsip** | Backup, checkpoint, export versi bagus | Agent menulis ke sini, tidak menimpa yang lama |

Kalau zona sebuah file tidak jelas, perlakukan sebagai **Asli**
sampai manusia bilang sebaliknya.

## Sebelum agent memegang folder

Checklist masuk, jalankan sekali per project:

1. **Ada backup di tempat lain?** Drive, repo online, disk lain.
   Belum ada, buat dulu sebelum perubahan pertama (RP-19).
2. **Folder kerja adalah copy-an?** Kalau agent akan mengubah file,
   yang diubah copy-annya. Aslinya tetap utuh buat dibandingkan.
3. **Jalan pulangnya apa?** Sebutkan: checkpoint terakhir di mana,
   cara kembali ke sana bagaimana. Tidak ada jalan pulang,
   perubahan besar tidak boleh jalan.
4. **Apa yang tidak boleh disentuh?** Minta manusia menyebutnya,
   catat di file aturan project (RP-23). Daftar larangan yang
   tertulis mengalahkan ingatan agent.

## Checkpoint

Checkpoint adalah keadaan bagus yang disimpan sebelum lanjut,
supaya "kemarin masih bagus" bisa dikembalikan beneran.

- **Kapan:** manusia bilang "lumayan"/"bagus" (RP-18), sebelum
  perubahan besar (RP-19), sebelum memperbaiki temuan audit,
  dan sebelum mengganti sesuatu yang sudah live.
- **Bentuknya:** commit dengan pesan jelas, zip bertanggal,
  atau copy folder bernama versi. Bentuk apa pun boleh, asal
  bisa dikembalikan tanpa agent yang membuatnya.
- **Laporannya:** nama checkpoint dan tempatnya disebut ke manusia.
  Checkpoint yang cuma agent yang tahu letaknya bukan checkpoint.

## Hapus dan timpa

- Hapus/timpa file penting hanya dengan izin eksplisit yang
  menyebut file persisnya (RP-05). "Gas aja", "lanjut", dan
  persetujuan rencana umum bukan izin menghapus.
- Sebelum menghapus, tunjukkan daftarnya: nama file, ukuran,
  kenapa dianggap tidak perlu. Manusia menyetujui daftar itu,
  bukan idenya.
- Lebih aman: pindahkan ke folder arsip bertanggal daripada
  hapus permanen. Hapus permanen adalah langkah terakhir,
  setelah manusia melihat arsipnya dan tetap bilang hapus.
- File yang baru saja dibuat agent sendiri di folder kerja
  boleh dibersihkan agent; file yang sudah ada sebelum agent
  datang tidak.

## Preview sebelum pasang

- Hasil generate (gambar, desain, teks) ditunjukkan dulu,
  dipasang sesudah manusia setuju (RP-06). Berlaku juga buat
  perubahan kecil di permukaan yang sudah live.
- Pasang berarti menimpa yang dilihat orang. Urutannya selalu:
  buat di zona kerja, tunjukkan, setujui, baru pasang, lalu
  buka yang live dan buktikan hasilnya (RP-02, RP-15).
- Cache bisa menipu dua arah: manusia bisa melihat versi lama
  padahal yang baru sudah terpasang, dan sebaliknya. Verifikasi
  yang benar-benar tersaji, sebut kalau cache mungkin terlibat.

## Rahasia dan perintah destruktif

- File rahasia (`.env`, kunci, token) masuk zona **Asli** plus
  satu aturan ekstra: isinya tidak pernah dicetak ke chat,
  commit, log, atau screenshot (RP-50). Pastikan `.gitignore`
  menutupnya sebelum commit pertama.
- Perintah yang menghapus di luar file (force-push, reset
  --hard, DROP TABLE, hapus project) ikut aturan hapus yang
  sama: ditulis lengkap, dampak disebut, izin per perintah
  (RP-51). Detailnya di `receipts-security`.

## Aset asli

- Ikon dari library ikon, logo dari file logo aslinya (RP-20).
  Menggambar ulang ikon pakai bentuk dasar saat library-nya ada
  menghasilkan ikon yang terlihat asal-asalan dan membuang waktu.
- Aset manusia tidak diganti versi "mirip" tanpa izin. Kalau
  formatnya tidak cocok, laporkan masalah formatnya, jangan
  diam-diam menggambar ulang.
- Hasil crop dari karya manusia sendiri adalah sumber yang jujur;
  sebut apa adanya, jangan menyamar jadi render baru.

## Kalau file terlanjur hilang atau rusak

1. **Berhenti.** Jangan lanjut mengubah apa pun di folder itu.
2. **Bilang terus terang:** file apa, kapan, oleh tindakan apa.
   Menyembunyikan kehilangan adalah pelanggaran RP-01.
3. **Cari jalan pulang:** backup, checkpoint, arsip, export lama,
   file terkirim ke orang lain. Sebutkan yang ketemu dan yang tidak.
4. **Catat pelajarannya** di file aturan project (RP-23) supaya
   zona dan larangannya jelas buat sesi berikutnya.

## Checklist file (pendamping tes "Buktinya Mana?")

- [ ] Agent bekerja di copy-an, bukan file asli satu-satunya (RP-04)
- [ ] Backup ada di tempat lain sebelum perubahan pertama (RP-19)
- [ ] Checkpoint terakhir disebut nama dan tempatnya (RP-18)
- [ ] Tidak ada hapus/timpa tanpa izin eksplisit per file (RP-05)
- [ ] Hasil baru di-preview dan disetujui sebelum dipasang ke live (RP-06)
- [ ] Ikon/logo memakai aset asli, bukan gambar ulang (RP-20)
- [ ] Tidak ada rahasia bocor, perintah destruktif izin per perintah (RP-50, RP-51)

Routing: membuktikan file hasil benar-benar ada dan jalan adalah
urusan `receipts-evidence`; melaporkan kehilangan, checkpoint,
dan status file ke manusia ada di `receipts-report`.
