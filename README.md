# Laviska - Aplikasi Preloved Pakaian Wanita
Aplikasi desktop berbasis GUI menggunakan bahasa pemrograman Python untuk menampilkan katalog pakaian wanita, menyaring kategori koleksi, mengelola keranjang belanja, serta mencatat riwayat penjualan secara otomatis.

## Fitur Aplikasi
- Halaman pembuka yang dilengkapi tombol navigasi menuju halaman login
- Sistem autentikasi pengguna (Login dan Buat Akun Baru) dengan penyimpanan data akun ke dalam file `akun.txt` (dilengkapi akun bawaan `admin` / `12345` apabila file belum tersedia)
- Filter kategori pakaian berdasarkan tab *Semua koleksi*, *Atasan*, dan *Bawahan*
- Tampilan 24 produk pakaian yang dapat di-scroll, lengkap dengan gambar, nama, kategori, harga, ukuran (ALL SIZE), serta tombol aksi
- Jendela pop-up detail produk untuk memilih aksi *Beli Sekarang* atau *+ Masukkan Keranjang*
- Ikon keranjang di pojok kanan atas dengan indikator jumlah barang yang tersimpan
- Penyimpanan data keranjang ke dalam file `keranjang.txt` sehingga daftar belanja tidak hilang saat aplikasi ditutup
- Pemilihan item tertentu di dalam keranjang menggunakan tombol bulat dengan perhitungan total barang dan harga yang terhitung secara otomatis
- Penghapusan item yang batal dibeli dari daftar keranjang melalui tombol hapus (✕)
- Tampilan struk pembayaran otomatis setelah transaksi selesai, memuat nama pembeli, tanggal dan waktu transaksi, rincian produk (nama, ukuran, dan harga), serta total pembayaran
- Pencatatan otomatis produk yang sudah terjual beserta identitas pembeli ke dalam file `terjual.txt` sehingga produk tersebut tidak lagi muncul di katalog

## Cara Menjalankan
1. Instal library Pillow melalui terminal atau CMD:
   pip install pillow
   (Jika pip terblokir kebijakan Windows, gunakan python -m pip install pillow)
2. Pastikan file laviska.py dan seluruh aset gambar berada dalam satu folder yang sama
3. Jalankan program langsung dari dalam folder proyek melalui salah satu cara berikut:
   - *Open in Integrated Terminal (VS Code):* Klik kanan pada folder tempat laviska.py disimpan di panel Explorer sebelah kiri > pilih *Open in Integrated Terminal*, lalu jalankan python laviska.py.
   - *Open Folder langsung (VS Code):* Pilih menu *File > Open Folder..., buka langsung folder tempat laviska.py dan aset gambar berada, lalu klik tombol **Run (▶️)* di pojok kanan atas.
   - *Pengaturan Execute In File Dir (VS Code):* Buka *Settings* (Ctrl + ,), cari dan centang *Python > Terminal: Execute In File Dir, lalu klik tombol **Run (▶️)*.
   - *CMD / File Explorer Windows:* Buka folder proyek, klik kolom alamat (address bar) di bagian atas, ketik cmd, tekan *Enter*, lalu jalankan python laviska.py.

Catatan: Apabila ingin mengatur ulang data ke kondisi awal (semua produk muncul kembali dan keranjang kosong), silakan hapus file terjual.txt dan keranjang.txt di dalam folder proyek.
