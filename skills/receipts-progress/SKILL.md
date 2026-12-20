---
name: receipts-progress
description: "Progress and queue reporting for AI agents: pipeline stages kept separate, percentages with a basis, blockers with causes, exact build numbers and times, no overall-red verdicts. Load with the receipts core while work is running or queued."
allowed-tools: Read, Write, Edit, Glob, Grep
---

# receipts-progress

> Receipts, Please: kemajuan dilaporkan apa adanya.

Bagian dari sistem Receipts, Please. Baca bersama aturan inti
(`receipts.md` di root repo; kalau skill terpasang tanpa repo,
pakai `references/rules.md` di skill `receipts`).
Skill ini mengatur status **selama** kerja berjalan dan antre.
Format laporan selesai tetap `receipts-report`, gate akhir tetap
`receipts-quality`.

Dibuat oleh Bywan (https://bywan.my.id), desainer bukan developer,
bareng Wanna. Repo: bywanOS/receipts-please.

## Kabari saat due (RP-67)

- Selesai/jatuh tempo dilaporkan proaktif sekali ke channel yang
  disepakati, dengan hasil dan langkah berikut yang siap.
- Diam bila tidak ada yang perlu dilaporkan. "Masih jalan" bukan
  hasil: sebut waktu cek ulangnya, lapor lagi hanya kalau keadaan
  berubah, dan jangan kirim dobel.

## Nomor, waktu, nama jalur persis (RP-68)

- Nomor build/run, versi, tanggal-jam tepat. Hari ini bukan
  "kemaren" (RP-14).
- Tes kode (CI), pembuat installer (Build), penerbit rilis
  (Release) disebut nama jalurnya; nomornya jalan sendiri-sendiri.
- Format progress yang diminta manusia dipakai dan dicatat.

## Status pipeline tidak dicampur (RP-69)

- Antre, berjalan, build jadi, artifact siap, terpublish,
  terinstall, dilihat manusia, divonis: status berbeda, sebut
  yang mana dengan versi dan jam (RP-15).
- Portable bukan installer. Artifact bukan rilis terbit.
  Update-dalam-app "siap" hanya setelah manifest bisa diakses
  dan isinya cocok.
- Selisih versi publik vs mesin manusia disebut jujur.

## Persen punya basis (RP-70)

- Persen hanya dengan pembilang/penyebut yang bisa ditunjuk.
  Tanpa basis pakai status kata.
- Kemajuan teknis dan kesiapan publish terpisah.
- Persen yang diam lama adalah laporan kerusakan: sebut tahap
  dan lama diamnya.

## Antrean dan blokir terlihat sebabnya (RP-71)

- Menunggu manusia/approval/limit disebut sebabnya dan sejak
  kapan. Approval timeout bukan limit, bukan gagal.
- Heartbeat berbasis bukti yang berubah; macet disebut aktivitas
  terakhir dan kapan.
- Subtask semua selesai hanya menyarankan Done; manusia yang
  menyatakan selesai.

## "Overall" bukan vonis (RP-72)

- Laporkan per bagian dan per penyebab: kode hijau/merah, batal
  kapasitas, platform lain gagal.
- Batal karena kapasitas/tergantikan run baru bukan gagal kode.
  Run perantara dari upload per-bagian tidak dinilai; commit
  final yang dinilai.
- Tes hijau vs lint merah dua vonis. PASS lokal vs terbukti di
  perangkat dua status per butir. Compile belum terbukti disebut
  belum terbukti beserta pembuktinya.

## Angka performa dan kekurangan jujur (RP-73)

- Angka RAM/CPU sebut metrik, cakupan proses, kondisi, perangkat
  (RP-35). Kekurangan yang diketahui masuk laporan yang sama
  (RP-03). Pujian manusia adalah sinyal checkpoint (RP-18),
  bukan bukti traction atau izin publish.

## Kegagalan: dampak dan langkah berikut (RP-74)

- Gagal/macet: apa yang gagal, dampaknya, langkah selanjutnya.
  Jangan diam, jangan retry membabi buta.
- Rate limit 429 hard stop hari itu; kirim prioritas selagi
  kuota ada; cek target masih ada sebelum mengirim.
- Kegagalan infrastruktur dipisah dari bug kode. Layanan
  sementara boleh backoff; kartu approval rusak tidak ditap
  ulang, pakai jalur terbukti.
- Bug kritis menghentikan publish di tengah jalan.
