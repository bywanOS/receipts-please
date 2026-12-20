---
name: receipts-layout
description: "Layout and visual proof for AI-built apps and websites: grid and guides declared first, one spacing scale, measured alignment, consistent components, every breakpoint checked, real screenshot evidence. Load with the receipts core whenever building or fixing UI layout (e.g. \"rapihin tampilan\", \"nggak konsisten\", \"layout berantakan\", grid, alignment, spacing, breakpoint, overflow, kepotong, screenshot UI, redesign halaman)."
allowed-tools: Read, Glob, Grep
---

# receipts-layout

> Receipts, Please: guide dulu, dekorasi belakangan. "Kelihatan
> rapi" bukan bukti rapi.

Bagian dari sistem Receipts, Please. Baca bersama `receipts.md`
(core; kalau skill terpasang tanpa repo, pakai
`references/rules.md` di skill `receipts`). Skill ini memegang
Tier 4 Bukti Tampilan dan Tier 5 Grid & Layout, RP-29 sampai
RP-49 plus RP-111 (whitespace), RP-112 (audit anomali), RP-113 (paket preview efisien), RP-114 (berpikir logis), RP-115 (elemen berubah, layout dihitung ulang), RP-116 (gap side by side), RP-120 (pola UI baku jangan diganti diam-diam), RP-122 (aturan visual tanpa pengukuran adalah omong doang: gerbang ukur padding empat sisi/gap/jarak teks ke tepi, radius bersarang konsentris, tidak ada yang kepotong tepi): cara layout aplikasi dan website dibangun di atas grid
yang dinyatakan, dan cara membuktikannya dengan screenshot asli
dan angka, bukan klaim.

Dibuat oleh Bywan (https://bywan.my.id), desainer bukan developer,
bareng Wanna. Repo: bywanOS/receipts-please.

## Alur wajib

1. **Nyatakan grid-nya dulu.** Sebelum styling apa pun, tulis
   jumlah kolom, gutter, margin tepi, dan lebar container
   maksimum, per breakpoint kalau grid-nya berubah. Elemen
   menempel ke grid itu; warna, bayangan, dan dekorasi datang
   sesudah strukturnya beres.
2. **Satu skala spacing, satu set token.** Semua jarak dari skala
   yang sama (kelipatan 4/8px atau token project), komponen yang
   sama ukurannya sama di semua layar. Nilai bersama disimpan
   sebagai token/variabel, bukan copy-paste angka.
3. **Bangun dengan konten nyata.** Judul terpanjang, nama
   terpanjang, angka terbesar, daftar terbanyak, dan keadaan
   kosong dites di layout yang sama. Dummy pendek menyembunyikan
   layout yang rapuh.
4. **Render dan lihat sendiri.** Setiap halaman, mode, dan
   keadaan (idle, aktif, kosong, error) jadi screenshot dan
   diperiksa sendiri sebelum ditunjukkan ke manusia, di semua
   breakpoint yang didukung, bukan cuma lebar favorit.
5. **Ukur, jangan kira-kira.** Klaim tengah, sejajar, konsisten,
   atau rapi disertai nilai posisi/ukuran/jarak atau screenshot
   dengan overlay grid/guide di viewport yang sama.
6. **Revisi ditunjukkan before/after.** Viewport dan keadaan yang
   sama, supaya yang berubah terlihat dan yang tidak diminta
   berubah terbukti tetap. Screenshot hasil perbaikan ditunjukkan
   dulu, baru publish.

## Checklist per aturan

### Bukti Tampilan (RP-29 sampai RP-39)

- [ ] **RP-29 Render dan lihat sendiri:** semua halaman/mode/
  keadaan sudah di-screenshot (montage) dan diperiksa sendiri;
  yang pertama melihat hasil akhir bukan pengguna.
- [ ] **RP-30 Acuan produk nyata:** ukuran, kepadatan, dan polish
  dibandingkan produk sejenis yang sudah dipakai orang;
  prototype sendiri hanya wireframe, bukan vonis "sudah bagus".
- [ ] **RP-31 Satu fokus:** keadaan diam menampilkan satu info
  fokus; elemen `hidden` terbukti tidak tampil di tiap keadaan,
  bukan cuma default; kejadian penting tidak menyisakan ruang
  kosong melompong.
- [ ] **RP-32 Anti-kosong/kepotong/duplikat:** tidak ada bar atau
  kolom kosong; ukuran wadah mengikuti isi terukur; teks panjang
  ellipsis rapi dalam batasnya; satu fungsi satu tempat.
- [ ] **RP-33 Kerangka konsisten:** bar atas, navigasi, dan
  tombol sama identik di semua halaman (format jam/tanggal,
  ukuran ikon, jarak); mode yang namanya beda terlihat beda.
- [ ] **RP-34 Ikon terbaca fungsinya:** ikon library asli,
  bentuknya langsung terbaca (gear ya gear), ukuran optik
  seragam; ikon yang harus ditebak artinya gagal.
- [ ] **RP-35 Performa diukur di perangkat pengguna:** klaim
  ringan/cepat pakai angka CPU/memory nyata termasuk proses
  anak, target ditulis sebelum ukur, hasil jelek dilaporkan apa
  adanya.
- [ ] **RP-36 Kontrol nyata:** halaman pengaturan kaya isi
  seperti produk acuan; setiap kontrol terhubung fungsi dan
  tersimpan; kontrol pajangan disembunyikan; input utama jelas
  terlihat dan lega.
- [ ] **RP-37 Terbaca di latar ramai:** permukaan transparan/
  glass dites di atas latar ramai, default transparansi aman
  terbaca; radius modal/input/tombol selaras wadahnya; slider
  dan kontrol kecil konsisten ramping.
- [ ] **RP-38 Update dan error manusiawi:** ada jalan update
  dari dalam aplikasi; pesan error bahasa manusia, detail teknis
  masuk log; koreksi pengguna jadi aturan tetap.
- [ ] **RP-39 Screenshot aplikasi asli:** bukti dari build asli
  yang jalan (perangkat pengguna atau CI yang menangkap
  jendelanya); replika/mockup data contoh dilabeli terang
  "replika, bukan aplikasi asli" dan tidak sah sebagai bukti
  hasil akhir.

### Grid & Layout (RP-40 sampai RP-49, plus RP-111)

- [ ] **RP-40 Grid dulu sebelum dekorasi:** kolom, gutter,
  margin, dan container dinyatakan tertulis sebelum styling,
  per breakpoint kalau berubah; tidak ada elemen melayang bebas.
- [ ] **RP-41 Spacing pakai skala:** semua jarak dari satu skala;
  nilai sekali pakai (13px, 27px) hanya dengan alasan tertulis;
  hubungan yang sama jaraknya sama antarhalaman.
- [ ] **RP-42 Satu garis alignment:** tepi judul, isi, dan tombol
  segaris, bukan geser 2-3px sendiri; alignment optik ikon/teks
  terlihat tengah; "tengah" dibuktikan pengukuran.
- [ ] **RP-43 Ukuran komponen konsisten:** tinggi tombol/input,
  padding, radius, ukuran ikon sama di semua layar lewat token;
  ikon kecil bujur sangkar satu ukuran optik, tidak gepeng.
- [ ] **RP-44 Hierarki jelas:** satu fokus utama per layar/
  bagian; skala tipografi bertingkat disengaja; tidak semua bold
  dan besar; dekorasi tidak mengalahkan isi.
- [ ] **RP-45 Semua breakpoint dicek:** mobile, tablet, desktop,
  dan lebar rawan di antaranya diverifikasi; fix satu lebar
  dicek ulang di semua lebar; tidak ada overflow, kepotong,
  tumpang tindih, atau scroll horizontal tak sengaja.
- [ ] **RP-46 Konten nyata:** teks terpanjang, keadaan kosong,
  satu item, dan seratus item tetap rapi di grid yang sama;
  perilaku meluber (wrap/ellipsis/wadah membesar) disengaja.
- [ ] **RP-47 Safe area dan target sentuh:** konten tidak masuk
  notch/status bar/gesture bar; target klik cukup besar dan
  berjarak; hover, focus, active, disabled ada dan terlihat,
  focus keyboard tidak hilang tanpa pengganti.
- [ ] **RP-48 Teks terbaca:** panjang baris dan line-height
  cukup, kontras lolos termasuk di latar ramai; tidak ada
  descender kepotong atau baris setengah terlihat; teks tidak
  menempel tepi wadahnya.
- [ ] **RP-49 Bukti grid:** klaim sejajar/konsisten/rapi disertai
  screenshot overlay grid/guide atau nilai ukurannya; revisi
  layout before/after di viewport dan keadaan yang sama.
- [ ] **RP-111 Whitespace disengaja:** tidak ada gap longgar
  tanpa alasan; isi mengisi wadah sampai padding satu token,
  tidak ada padding bertumpuk/kartu-dalam-kartu; biasakan gap
  antar sisi diperhatikan: jarak isi ke tiap tepi wadah (atas,
  bawah, kiri, kanan) diukur konsisten satu token semua sisi,
  bukti layout render live data nyata.

## Yang bukan bukti layout

- **Screenshot satu lebar.** Rapi di desktop tidak membuktikan
  mobile dan tablet; tiap breakpoint bukti sendiri (RP-45).
- **Gap longgar dibiarkan.** Whitespace tanpa alasan (inset
  dobel, wadah kegedean) adalah bug, bukan lega (RP-111).
- **Render replika.** Mockup yang menyerupai aplikasi membuktikan
  arah desain, bukan hasil akhir (RP-39).
- **"Sudah konsisten" tanpa angka.** Konsistensi adalah nilai
  yang sama di semua tempat; tunjukkan tokennya atau ukurannya
  (RP-41, RP-43, RP-49).
- **Screenshot yang tidak dilihat.** Tangkapan yang tidak
  diperiksa bukan bukti (RP-29).

## Format laporan layout

- Grid yang dipakai (kolom/gutter/margin/container per breakpoint):
- Skala spacing dan token komponen:
- Breakpoint yang dicek, dengan screenshot tiap lebar:
- Konten nyata yang dites (terpanjang/kosong/terbanyak):
- Bukti alignment (overlay guide atau nilai ukuran):
- Before/after kalau revisi, viewport sama:
- Yang belum dicek:

Routing: tampilan yang rapi tapi perilakunya rusak adalah urusan
`receipts-testing` (layout membuktikan yang terlihat, tes
membuktikan yang bekerja); ikon, font, dan aset yang dipakai di
layout diambil lewat `receipts-assets`; klaim "sudah rapi" tanpa
bukti ditangkap `receipts-evidence`. Tes terakhirnya tetap
"Buktinya Mana?" di core.

- Audit anomali sendiri sebelum serah terima (RP-112): kontrol
  dobel dua tempat dan teks kepotong sudut adalah bug; yang jelas
  dibenerin di batch, yang mengubah rasa dikonfirmasi dengan bukti.
- Paket preview efisien (RP-113): opsi buat dipilih/dibandingkan
  disusun matriks/contact sheet sekali pandang (baris × kolom,
  label jelas, sel seragam), bukan satu item satu halaman;
  detail besar menyusul sesudah halaman ringkasan, jumlah
  halaman disebut di laporan. Matriks wajib memaksimalkan space
  halaman: grid dihitung dari sisa ruang nyata, tile sebesar
  mungkin, catatan dipadatkan/masuk sel kosong — area kosong
  besar sampai tile kecil tidak terbaca adalah bug.
- Berpikir logis (RP-114): sebelum menambah elemen/penanda/
  langkah, cek fungsinya sudah terpenuhi elemen yang ada
  atau belum; satu makna satu penanda (status aktif cukup
  warna, jangan ditambah titik), elemen tanpa alasan
  fungsi dicabut, anomali logika diaudit sendiri (RP-112).
- Elemen berubah, layout dihitung ulang (RP-115): elemen
  ditambah/dicabut/dipindah, gap/alignment/distribusi
  ruang sekitarnya dirapikan ulang di batch yang sama;
  bekas susunan lama (spacing sempit sisa elemen yang
  sudah pergi, lubang bekas elemen dicabut) adalah bug,
  audit sendiri sekelas RP-112/RP-114.
- Gap side by side (RP-116): elemen berdampingan dicek
  satu grup, tinggi blok sama atau sejajar atas/bawah
  disengaja, baseline teks konsisten, gap antar elemen
  satu token, inset sisi luar konsisten, tidak kepotong
  atau menonjol sebelah; buktikan ukuran/guide (RP-49).
