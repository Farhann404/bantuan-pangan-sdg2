# Sistem Distribusi Bantuan Pangan Berbasis SDG 2

## Identitas
- Nama: Farhan Muhammad Dzakwan
- Kelas: X RPL
- Mata pelajaran: Pemrograman Berorientasi Objek (PBO)
- Project: Sistem Distribusi Bantuan Pangan (SDG 2)

## 01. Masalah dan poin SDG
Masalah: Penyaluran paket bantuan pangan kepada penerima atau posko membutuhkan pencatatan yang rapi agar jumlah paket dan status penyaluran mudah dipantau tanpa data tercecer.

Poin SDG yang diangkat:
- **SDG 2 - Tanpa Kelaparan:** Memastikan akses pangan yang cukup dan terdistribusi dengan tepat kepada penerima yang membutuhkan.

## 02. Fitur
1. Lihat semua data bantuan pangan (nama penerima/posko, jenis paket, jumlah, status)
2. Tambah data bantuan pangan baru
3. Ubah data bantuan berdasarkan ID
4. Hapus data bantuan berdasarkan ID
5. Lihat rekap jumlah data dan total paket per status (`Antri`, `Proses`, `Selesai`)
6. Penanganan error: input bukan angka, angka nol atau negatif, ID tidak ditemukan, serta file `data.json` hilang atau rusak
7. Data tersimpan secara persisten dalam file `data.json`

## 03. Cara menjalankan
1. Pastikan Python 3 sudah terinstall.
2. Masuk ke folder proyek:
```bash
cd bantuan-pangan-sdg2
```
3. Jalankan program:
```bash
python main.py
```
4. Pilih menu sesuai kebutuhan. Data akan otomatis tersimpan di `data.json`.

## 04. Tabel uji
| No | Skenario | Hasil yang diharapkan | Hasil aktual |
| :---: | :--- | :--- | :---: |
| 1 | Input jumlah berupa huruf | Program menampilkan pesan error dan meminta input ulang | Berhasil |
| 2 | Input jumlah 0 atau negatif | Program menampilkan pesan harus lebih dari 0 dan meminta ulang | Berhasil |
| 3 | Pilih ID yang tidak ada untuk ubah/hapus | Program menampilkan pesan ID tidak ditemukan | Berhasil |
| 4 | File `data.json` dihapus | Program tetap berjalan, data dimulai kosong | Berhasil |
| 5 | File `data.json` rusak (bukan JSON valid) | Program tetap berjalan, data dimulai kosong | Berhasil |
| 6 | Tambah, lihat, ubah, hapus data | CRUD berjalan dan data tersimpan di `data.json` | Berhasil |
| 7 | Lihat rekap | Menampilkan jumlah data dan total paket per status (`Antri`, `Proses`, `Selesai`) | Berhasil |

## 05. Keputusan desain
1. **Pemisahan tiga berkas:** `main.py` menangani menu, input, dan tampilan; `logika.py` menangani validasi, operasi data, dan rekap (`list` of `dictionary`); `db_manager.py` menangani baca dan simpan file `data.json`.
2. **Status baku (`Antri`, `Proses`, `Selesai`):** Memudahkan proses rekap jumlah data dan total paket per status secara konsisten.

## 06. Link Video Presentasi
(https://drive.google.com/file/d/1VyKUQ0TEW8azoAeemUfX2yBtRHIMHrFJ/view?usp=sharing)
