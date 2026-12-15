# Karakter Hael & Amaw V2

Aset game baru dibuat dari mesh asli di `GLB/`, dengan warna wajah/pakaian yang diproyeksikan dari dua gambar di `REFERENSI/`. Bagian belakang dan samping diberi warna perkiraan karena referensi hanya menyediakan tampak depan. Tekstur bukan hasil rekonstruksi multiview; bentuk wajah asli Meshy dipertahankan.

`index.html` memuat V2 secara otomatis, menggunakan mesh indexed, tekstur PNG dan empat bobot sendi kontinu untuk animasi tangan/kaki. Model lama tetap menjadi fallback bila V2 gagal dimuat. Cerita, kontrol, aset suara dan desain dunia asli tidak diubah.

## Menjalankan

Dari root project: `python3 -m http.server 8000`, lalu buka `http://localhost:8000`.
Jangan membuka `index.html` langsung melalui file:// karena fetch aset dapat diblokir.

## Aset

- `*.vertices`, `*.indices`, `*.json`, `amaw.png`, `hael.png`: aset yang dibaca renderer baru.
- `*_colored.glb`: alternatif impor Blender dengan vertex colors, tanpa armature dan tanpa tekstur PNG detail seperti renderer game. Di Blender gunakan material vertex color atau viewport color type Attribute.
- `*_front.png`, `*_angle.png`, `*_back.png`: preview software dari mesh dan tekstur game V2 dalam pose A, bukan screenshot game.
- `rebuild_characters_v2.py` dan `render_character_utils.py` di root: generator aset; membutuhkan Python, numpy, scipy, pillow, opencv-python, trimesh, numba.
- File `.blend` dan GLB sumber tetap asli, belum diedit. Skrip Blender lama hanya mengubah aset V1.

## Validasi

`node check_characters.js` memeriksa V1 dan V2. Pemeriksaan sintaks JavaScript dan integritas buffer V2 dilakukan. Browser lokal tidak dapat diakses dari lingkungan pengerjaan; animasi dan performa di perangkat nyata masih perlu diuji. Pembobotan sendi V2 bersifat heuristik, bukan rig Blender profesional.


V3: file PNG, buffer warna, GLB berwarna dan preview diperbarui. Preview sisi adalah render software A-pose, bukan screenshot adegan. Jalankan koreksi V3 hanya setelah regenerasi V2.
