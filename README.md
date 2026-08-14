# Sistem Rental Gadget

## Deskripsi Project

Sistem Rental Gadget adalah aplikasi berbasis web yang digunakan untuk melakukan proses penyewaan aset berupa kamera digital dan iPhone.

Aplikasi ini dibuat menggunakan bahasa pemrograman Python dengan framework Flask. Sistem dapat menampilkan daftar aset yang tersedia, melakukan proses penyewaan, menghitung total pembayaran, menampilkan informasi pembayaran QRIS, serta melakukan pengembalian aset.

---

## Fitur Program

Aplikasi ini memiliki beberapa fitur, yaitu:

- Menampilkan daftar aset yang tersedia.
- Menampilkan kamera digital dan iPhone yang dapat disewa.
- Melakukan proses penyewaan aset.
- Menginput nama pelanggan.
- Menginput durasi penyewaan.
- Memilih metode pembayaran.
- Menghitung biaya sewa.
- Menghitung deposit atau jaminan.
- Menampilkan total pembayaran.
- Menampilkan QRIS untuk pembayaran.
- Menampilkan aset yang sedang disewa.
- Melakukan pengembalian aset.
- Mengembalikan status aset menjadi tersedia.

---

## Konsep OOP yang Digunakan

Program ini menerapkan konsep Object Oriented Programming (OOP).

### 1. Class dan Object

Program menggunakan beberapa class untuk merepresentasikan data dalam sistem, seperti:

- `Pelanggan`
- `Gadget`
- `KameraDigital`
- `iPhone`
- `SistemRental`

### 2. Inheritance

Class `KameraDigital` dan `iPhone` merupakan turunan dari class `Gadget`.

```text
Gadget
├── KameraDigital
└── iPhone
3. Enkapsulasi

Setiap object memiliki atribut dan method untuk mengelola data serta proses penyewaan.

4. Polimorfisme

Setiap jenis gadget memiliki proses perhitungan biaya sewa sesuai dengan method yang digunakan pada class masing-masing.
Sewa Kamera Dan Iphone
│
├── static/
│   └── qris_palsu.jpg
│
├── templates/
│   ├── index.html
│   └── sewa.html
│
├── app.py
├── requirements.txt
└── README.md
Cara Menjalankan Program
1. Kloning atau Unduh Proyek

Download project, kemudian buka folder project menggunakan Visual Studio Code.

2. Instal Pustaka

Buka terminal pada folder project, lalu jalankan:
pip install -r requirements.txt
3. Jalankan Program

Jalankan perintah:
python app.py
4. Buka Browser

Buka alamat berikut:
http://127.0.0.1:5000
Cara Menggunakan Program
Buka halaman utama sistem.
Pilih kamera atau iPhone yang ingin disewa.
Klik tombol SEWA.
Masukkan nama pelanggan.
Masukkan durasi sewa.
Pilih metode pembayaran.
Klik tombol Konfirmasi Sewa & Daftar.
Sistem akan menampilkan detail transaksi dan total pembayaran.
Jika menggunakan QRIS, lakukan pembayaran melalui QRIS yang ditampilkan.
Aset yang telah selesai digunakan dapat dikembalikan.
Setelah dikembalikan, aset kembali berstatus tersedia.
Contoh Data Aset
ID Aset	Model	Harga per Hari
C01	Kamera Canon EOS R6	Rp 350.000
CO2	Sony A7 IV	Rp 400.000
C03	Panasonic GH6	Rp 110.000
IP01	iPhone 15 Pro	Rp 200.000
IP02	iPhone SE	Rp 120.000
IP03	iPhone 11 Pro Max	Rp 150.000
## Teknologi yang Digunakan

- Python
- Flask
- HTML
- CSS
- Pemrograman Berorientasi Objek (OOP)