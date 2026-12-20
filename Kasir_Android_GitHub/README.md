# Kasir Sederhana (Aplikasi HP) - Kelompok 3

Aplikasi kasir untuk HP Android. Fitur: tambah barang, keranjang, diskon otomatis 10%
(belanja minimal Rp100.000), kode promo `UNDAR1965` (tambahan diskon 5%), pembayaran,
kembalian, dan struk.

Anggota:
- Ahmad Khusnul Alfiansyah (262355201007)
- Aura Aulia (262355201013)
- Kevin Aprilliano Darmawan (262355201016)

---

## Cara membuat APK lewat GitHub (langkah demi langkah)

APK dibuat otomatis oleh komputer milik GitHub. Laptopmu tidak perlu install apa-apa.

### Langkah 1 - Buat akun GitHub
1. Buka **github.com**, klik **Sign up**.
2. Isi email, password, username. Verifikasi email.

### Langkah 2 - Buat repository (tempat menyimpan proyek)
1. Setelah masuk, klik tanda **+** di pojok kanan atas, pilih **New repository**.
2. **Repository name**: tulis `kasir-sederhana`.
3. Pilih **Public** (wajib, supaya orang lain bisa download dan build gratis).
4. Klik **Create repository**.

### Langkah 3 - Upload isi folder ini
1. **Ekstrak dulu** ZIP yang kamu terima, sampai terlihat folder `src`, `tests`, `.github`,
   file `pyproject.toml`, dan `README.md`.
2. Di halaman repository yang baru, klik link **uploading an existing file**.
3. Buka folder hasil ekstrak, **pilih semua isinya** (`Ctrl+A`), lalu **seret** ke halaman GitHub.
   Pastikan folder `.github` ikut terbawa. Kalau tidak terlihat, aktifkan
   *File Explorer > View > Show > Hidden items*.
4. Tunggu sampai semua file muncul di daftar, lalu klik **Commit changes** (tombol hijau).

> Kalau folder `.github` gagal ter-upload, buat manual: klik **Add file > Create new file**,
> pada kolom nama ketik `.github/workflows/build-apk.yml` (garis miring otomatis membuat folder),
> lalu salin isi file `build-apk.yml` dari ZIP ke kotak isi, dan **Commit changes**.

### Langkah 4 - Tunggu APK dibuat
1. Klik tab **Actions** di bagian atas repository.
2. Akan ada proses bernama **Build APK** (lingkaran kuning berputar).
3. Tunggu sekitar **10-30 menit**. Kalau sudah selesai, berubah jadi **centang hijau**.
4. Jika tidak ada proses yang jalan: klik **Build APK** di sisi kiri, lalu tombol **Run workflow**.

### Langkah 5 - Ambil file APK
1. Klik proses **Build APK** yang berhasil (centang hijau).
2. Gulir ke bawah sampai bagian **Artifacts**.
3. Klik **kasir-apk** untuk mengunduh (berupa file ZIP).
4. Ekstrak ZIP itu. Di dalamnya ada file berakhiran **.apk**.

### Langkah 6 - Bagikan ke semua orang
Cara A - **Releases** (disarankan, link bisa dibuka siapa saja):
1. Di halaman utama repository, klik **Releases** (kanan), lalu **Create a new release**.
2. Pada **Choose a tag** ketik `v1.0`, lalu klik **Create new tag**.
3. Seret file **.apk** ke kotak *Attach binaries*.
4. Klik **Publish release**.
5. Kirim link halaman Releases itu ke teman atau dosen.

Cara B - Google Drive: upload file .apk, atur akses "Siapa saja yang memiliki link".

### Langkah 7 - Pasang di HP Android
1. Download file .apk di HP.
2. Buka file itu. Kalau diminta, izinkan **Install dari sumber tidak dikenal**.
3. Klik **Install**. Jika muncul peringatan Play Protect, pilih **Tetap instal**.
   Itu normal karena aplikasi tidak dari Play Store.

---

## Kalau build gagal (tanda silang merah)
1. Klik proses **Build APK** yang merah, lalu klik **build-apk** di sisi kiri.
2. Buka langkah yang merah, salin sekitar 30 baris terakhir pesan error.
3. Kirim pesan itu ke Claude untuk diperbaiki.

## Coba di laptop (opsional)
```
pip install flet==1.1.4
cd src
flet run main.py
```

## Menjalankan tes
```
pip install flet==1.1.4
python -m unittest discover -s tests -v
```

## Struktur folder
```
src/main.py        tampilan aplikasi
src/logic.py       aturan hitung (diskon, promo, kembalian, struk)
tests/test_app.py  tes otomatis
pyproject.toml     pengaturan aplikasi dan build
.github/workflows/build-apk.yml   perintah build APK otomatis
```
