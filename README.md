# Amaw's Little Universe ♡

Game ulang tahun interaktif berbasis `index.html` dan `content.js`. Tidak membutuhkan npm, database, framework, atau internet. Model 3D Blender dimuat dari `amaw.bin`, `amaw.json`, `hael.bin`, dan `hael.json`.

## Cara main

1. Jalankan `python3 -m http.server 8000` dari folder project, lalu buka `http://localhost:8000` dengan browser modern yang mendukung WebGL 2. File `.bin` dan `.json` karakter perlu tersedia bersama `index.html`. Jika dibuka langsung melalui `file://`, browser mungkin memblokir pemuatan model; karakter sederhana akan tetap tampil.
2. Tekan **Mulai petualangan**.
3. Berjalan mengikuti jalan setapak dan kumpulkan **5 hati kenangan**. Hati berada di sepanjang jalan utama.
   Hati yang belum ditemukan menyala; saat sudah dekat, ketuk atau klik hati di dunia untuk membuka kartunya. Tombol **E / ♡** tetap bisa dipakai.
4. Setelah semuanya ditemukan, berjalan sampai **jembatan pink** untuk membuka kejutan ulang tahun.

Setelah hati kelima, kelinci berlari menuju jembatan. Hael yang lebih tinggi menunggu di sana dengan hadiah kecil; dekati dan tekan **E / ♡**, pilih pertanyaan untuk mendengar jawabannya, lalu buka kejutan ulang tahun.
Di kartu ulang tahun, tekan **Tiup lilin 🎂**: Hael menghadap Amaw sambil memegang kue, Amaw meniup lilin angka 25. Balon dialog Hael muncul di dekat kepalanya; tekan **Jawab Hael ♡** agar Amaw membalas. Mereka lalu berpelukan selama lima detik. Tombol **Tiup lagi** mengulang adegan.
Setelah adegan lilin dan pelukan selesai, kartu ulang tahun menampilkan potret berdua `couple.webp` (hasil kompresi `couple.png`) di atas surat.
Tekan **Peluk Hael ♡** di dialog jembatan untuk pindah ke adegan romantis selama lima detik: kamera menyorot keduanya mendekat dan saling merangkul, tanpa hati jembatan menutupi karakter. Dialog kembali setelah adegan, jadi hadiah masih bisa dibuka.

Setiap kartu hati memakai pose berbeda `hael-said-1.webp` hingga `hael-said-5.webp` sesuai urutan hati. Dialog di jembatan tetap memakai `hael-said.webp`. Semua gambar WebP dikompres dari PNG, menonjol dari tepi kartu tanpa terpotong bawahnya; nama pembicara mengikuti `from` di `content.js`.

Jalan setapak berkelok melewati lima hati; ikuti batu jalan, penanda krem di tengah, garis tepi kiri-kanan, atau minimap. Tikungan dihiasi gerbang hati dan bunga.
Lima batang berpita melintang di sela hati dan **wajib dilompati**; Amaw tidak bisa menerobos atau memutar lewat pinggir. Tabrakan hanya menghentikan langkah, tanpa kehilangan progress.

Mampir ke **air mancur** di sisi jalan dan tekan interaksi untuk mendengar pesan manis bergantian.

Kelinci kecil menemani di samping karakter, berkedip saat diam dan melompat senang setelah hati ditemukan.
Nama karakter tampil di atas kepala dan mengikuti kamera. Kaki model Blender melangkah bergantian saat berjalan dan berlari; tangan ikut bergerak saat berjalan dan mengelus kelinci. Model ringan cadangan tetap tersedia bila file karakter gagal dimuat.
Tekan **E / ♡** saat dekat kelinci untuk mengelusnya; Amaw berhenti dan menjulurkan tangan, kelinci mendekat, telinganya bergoyang, hati kecil muncul, dan pesannya berganti. Di dekat hati atau kejutan, interaksi cerita tetap diprioritaskan.

Tekan **📖** di bagian atas untuk membuka buku kenangan. Pesan hati yang sudah ditemukan bisa dibaca ulang; halaman lain tetap terkunci sampai ditemukan.

Tekan **📸** untuk mode foto: HUD tersembunyi, lalu tekan **Simpan PNG** untuk mengunduh foto dunia, karakter, dan kelinci. Tekan **Kembali** atau Escape untuk melanjutkan.

**Laptop:** W/A/S/D atau panah untuk bergerak, Shift untuk berlari, **Spasi** untuk lompat, E untuk interaksi, geser mouse untuk memutar kamera, scroll untuk zoom.

**HP:** Joystick kiri untuk bergerak, tombol panah kanan untuk berlari, **⤴** untuk lompat, tombol ♡ untuk interaksi. Geser area dunia untuk memutar kamera.
Di HP, ketuk baris misi **♡ 0/5 · Temukan hati** untuk membuka atau menutup detail misi; minimap tetap di kanan atas.

## Personalisasi

Buka **`content.js`** di editor teks. Semua teks cerita dan musik yang bisa diganti berada di sana:

- `player` dan `from` = nama penerima dan pengirim.
- `age` = angka lilin di kue, default `25`.
- `candleConversation` = ucapan Hael dan balasan Amaw setelah tombol **Jawab Hael ♡** ditekan.
- `openingTitle`, `openingSubtext`, `openingEyebrow`, `letterGreeting`, `letterLines`, `letterSignoff`, `enterLabel`, `continueLabel`, `tapHint` = teks layar pembuka (amplop & surat typewriter); `ending`, `letter`, `welcome`, `questStart`, `questFinish`, `help` = tulisan penutup, petunjuk, dan misi. `{player}` dan `{remaining}` adalah penanda yang akan diganti otomatis.
- `memories` = lima pesan hati; ubah `title`, `icon`, `text`, dan `photo`. Pertahankan lima entri. Isi `photo:'foto-1.jpg'` pada hati pertama setelah menaruh file foto di folder yang sama (atau gunakan `foto/foto-1.jpg` untuk subfolder). Jika kosong atau file tidak ditemukan, kartu menampilkan foto placeholder bernomor.
- `fountainMessages` = pesan air mancur.
- `haelGreeting` = ucapan Hael sebelum kejutan ulang tahun.
- `haelQuestions` = tombol pertanyaan (`question`) dan jawaban Hael (`answer`) di jembatan.
- `bunnyMessages` = reaksi kelinci saat dielus.
- `musicGame` = `main.mp3` saat menjelajah, `musicGift` = `kado.mp3` saat kartu hadiah dibuka dan adegan lilin. Ganti nama file di sini jika musik diganti; kosongkan untuk tanpa musik. Saat **Main lagi** atau **Lihat dunianya**, musik permainan kembali.

Layar pembuka memakai `amaw.webp` yang dikompres dari ilustrasi Amaw. Model 3D Amaw dan Hael mengikuti pakaian serta ciri visual `couple.png`; edit sumbernya di `characters_detail_master.blend` melalui `detail_characters_glb.py` dari Blender, lalu ekspor dengan `export_game_assets.py`; uji aset dengan `node check_characters.js`.
Di HP, foto pada layar pembuka tampil utuh. Ketuk fotonya untuk mengirim hati animasi sebelum memulai petualangan.
`favicon.png` menampilkan wajah Amaw di tab browser; `og-amaw.jpg` menjadi pratinjau saat link `https://amaw.mandiridev.my.id/` dibagikan. Unggah kedua file ke root domain bersama `index.html` agar pratinjau WhatsApp tersedia.

## Catatan

- Progress kelima hati disimpan di `localStorage` browser; tombol **Main lagi** mengulang cerita.
- Tombol ♫ menghidupkan atau mematikan lagu dan semua efek suara (langkah, hati, kelinci, air mancur, kejutan). Volume musik 20%, turun sesaat ke 8% saat efek penting berbunyi. Lagu dimulai setelah **Mulai petualangan**, berulang otomatis, dan berhenti sementara saat suara dimatikan.
- Render dunia berhenti saat tab tersembunyi atau layar pembuka tampil; animasi dekorasi mengikuti preferensi gerak perangkat.
- Game dan musik bisa dimainkan offline setelah file lagu tersedia.
- Browser atau perangkat yang tidak mendukung WebGL 2 tidak bisa menampilkan dunia 3D.

## Karakter V2 (perbaikan referensi)

Game memprioritaskan aset dalam `characters_v2/` dengan tekstur tampak depan berdasarkan `REFERENSI/` dan animasi berbobot kontinu. Aset lama tetap menjadi cadangan. Untuk informasi dan keterbatasan V2, baca `characters_v2/README.md`.


## V3 — Animasi peluk, tiup lilin, dan tekstur

- Karakter menggunakan aset V2 yang telah dikoreksi pada area rambut dan kulit agar proyeksi warna putih tidak menyebar ke samping. Motif bunga tetap dipertahankan.
- Pelukan menggunakan IK analitik dua segmen dengan bobot siku kontinu, langkah pendekatan, kemiringan tubuh/kepala, dan pelepasan pelukan.
- Tiup lilin menggunakan kue, meja, lilin angka, api, dan asap dalam ruang 3D; tubuh membungkuk sebelum api padam bertahap. Tidak ada rig wajah/morph bibir.
- Cache aset karakter memakai versi 3. Folder characters_v2 tetap dipakai untuk kompatibilitas.
- Untuk regenerasi aset: jalankan rebuild_characters_v2.py terlebih dahulu, lalu clean_character_textures_v3.py satu kali. File Blender sumber tidak berubah.
- Validasi: node --check (script inline), node check_characters.js, dan tes posisi pergelangan IK. Pengujian browser lokal tidak tersedia karena ERR_BLOCKED_BY_ADMINISTRATOR; perlu uji visual adegan di perangkat pengguna.
