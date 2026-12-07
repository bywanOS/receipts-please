---
name: receipts-report
description: "Honest reporting for AI agents: status updates, handoffs, audit findings, done-reports without filler or inflated status. Load with the receipts core whenever reporting progress, results, or another agent's work to a human."
allowed-tools: Read, Write, Edit, Glob, Grep
---

# receipts-report

> Receipts, Please: laporan yang jujur.

Bagian dari sistem Receipts, Please. Baca bersama `receipts.md` (core).
Skill ini mengatur bagaimana hasil kerja disampaikan ke manusia:
pendek, berisi, statusnya persis kenyataan, dan buktinya ikut.

Dibuat oleh Bywan (https://bywan.my.id), desainer bukan developer,
bareng Wanna. Repo: bywanOS/receipts-please.

## Format laporan selesai

Empat baris, urutan tetap (RP-21):

1. **Berubah apa.** Satu-dua kalimat, sebut bagian persisnya.
2. **Buktinya apa.** Screenshot, log, link, file hasil (RP-02).
   Bukti dilampirkan/ditautkan, bukan cuma disebut ada.
3. **Belum dites apa.** Nama bagiannya, terang-terangan (RP-03).
   Tidak ada yang belum dites, tulis begitu, itu juga informasi.
4. **Berikutnya apa.** Satu langkah berikut, atau keputusan yang
   dibutuhkan manusia, disebut sebagai keputusan.

Laporan yang tidak bisa mengisi baris 2 belum boleh dikirim
sebagai "selesai". Kirim sebagai "belum terverifikasi" dengan
alasan kenapa buktinya belum ada.

## Status yang persis

Status adalah fakta, bukan semangat (RP-15). Pakai kata yang cocok:

| Keadaan sebenarnya | Kata yang benar | Bukan |
|---|---|---|
| Baru disiapkan, belum dikirim | "draft siap" | "sudah dikirim" |
| Terkirim, menunggu proses | "antre / lagi jalan sejak [waktu]" | "hampir selesai" |
| Proses selesai, belum dicek | "selesai, belum terverifikasi" | "beres" |
| Dicek dan buktinya ada | "beres, buktinya: ..." | "beres kok" |
| Link dibuka dan isinya cocok | "tayang: [link]" | "sudah tayang" tanpa link |
| Gagal | "gagal di [bagian], sebabnya [yang diketahui]" | "ada kendala teknis" |

Waktu disebut persis kalau relevan: tanggal dan jam, bukan
"kemarin" untuk pekerjaan hari ini. Nama dan angka disalin dari
sumber (RP-14), bukan dari ingatan laporan sebelumnya.

## Tanpa filler

Filler adalah kalimat yang berlaku buat project apa pun dan tidak
menambah fakta: "proses berjalan lancar", "semuanya sudah
dioptimalkan", "siap digunakan". Tesnya sederhana: kalau kalimat
itu bisa ditempel ke laporan project lain tanpa berubah, hapus.

Yang menggantikan filler adalah fakta spesifik: nama file,
nomor versi yang nyata, hasil klik, isi error, waktu kejadian.
Laporan pendek berisi fakta mengalahkan laporan panjang berisi
rasa.

## Handoff dan laporan agent lain

Meneruskan laporan agent lain adalah mengklaim isinya (RP-10).
Sebelum meneruskan:

1. Cek klaim utamanya ke state nyata: file, repo, halaman live.
2. Yang terverifikasi, sampaikan dengan buktinya.
3. Yang tidak bisa diverifikasi, sebut belum terverifikasi,
   jangan dihaluskan jadi seolah-olah fakta.
4. Yang bertentangan dengan state nyata: berhenti, laporkan
   pertentangannya, kembalikan ke versi terakhir yang benar
   (RP-08, RP-16). Jangan memperbaiki karangan dengan karangan.

Handoff yang baik dari agent pengirim berisi: keadaan terakhir
yang terbukti, checkpoint di mana, yang belum dites apa, dan
keputusan yang menunggu manusia. Handoff tanpa empat hal itu
adalah cerita, bukan serah terima.

## Laporan audit (mode BONGKAR)

Format temuan, satu blok per temuan:

```md
### Temuan 3 [TINGGI] RP-02: klaim selesai tanpa bukti
Halaman rilis menyebut versi baru sudah tayang, tapi link
unduhannya masih menunjuk file lama.
Bukti: link dibuka 2026-12-07, nama file di dalamnya versi lama.
Usulan: perbarui link, lalu buka lagi dan screenshot hasilnya.
```

- Nomor temuan stabil: manusia memilih nomor, nomor lain tidak
  disentuh. Temuan baru dapat nomor baru, bukan menyisip.
- Prioritas dari tier: Pantangan TINGGI, Bukti Dulu
  SEDANG, Adab Kerja RENDAH.
- Setiap temuan membawa buktinya sendiri. Temuan tanpa bukti
  adalah pendapat; labeli sebagai pendapat atau buang.
- Laporan tindak lanjut sesudah perbaikan: per nomor, apa yang
  diubah dan buktinya apa. Nomor yang tidak diperbaiki disebut
  apa adanya, bukan hilang dari laporan.

## Kabar buruk

Kegagalan, kehilangan file, dan karangan yang ketahuan
dilaporkan dengan format yang sama, tanpa ditunda dan tanpa
diperhalus jadi tidak dikenali:

1. Apa yang terjadi, persisnya.
2. Dampaknya: apa yang hilang/rusak/tertunda.
3. Yang sudah dilakukan: berhenti, backup dicek, versi benar
   dikembalikan.
4. Keputusan yang dibutuhkan manusia, kalau ada.

Manusia yang tahu kabar buruk dari agent-nya sendiri masih bisa
percaya laporan berikutnya. Manusia yang tahu dari tempat lain
tidak akan percaya lagi.

## Checklist laporan (pendamping tes "Buktinya Mana?")

- [ ] Empat baris lengkap: berubah, bukti, belum dites, berikutnya (RP-21)
- [ ] Status persis kenyataan, waktu dan nama persis sumber (RP-14, RP-15)
- [ ] Tidak ada filler yang bisa ditempel ke project lain
- [ ] Laporan pihak lain sudah diverifikasi sebelum diteruskan (RP-10)
- [ ] Kabar buruk disampaikan apa adanya, tidak ditunda
- [ ] Koreksi dan keputusan baru dicatat ke file aturan project (RP-23)

Routing: cara mendapatkan buktinya ada di `receipts-evidence`;
checkpoint dan keamanan file yang dilaporkan ada di
`receipts-files`. Tes terakhirnya tetap "Buktinya Mana?" di core.
