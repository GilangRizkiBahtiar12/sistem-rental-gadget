from flask import Flask, render_template, render_template_string, request, url_for

# ==========================================================
# BAGIAN 1: DEFINISI KELAS OOP (Susunan yang Tepat)
# ==========================================================

class Pelanggan:
    """Kelas untuk merepresentasikan data Pelanggan."""
    def __init__(self, id_pelanggan, nama):
        self.id_pelanggan = id_pelanggan
        self.nama = nama
    def __str__(self):
        # Digunakan Flask untuk menampilkan nama pelanggan
        return self.nama

class Gadget:
    """Kelas Induk (Abstraksi) - Menyediakan properti dasar."""
    def __init__(self, id_aset, nama_model, harga_per_hari, deposit):
        self.id_aset = id_aset
        self.nama_model = nama_model
        self.harga_per_hari = harga_per_hari
        self.deposit = deposit
        self.is_tersedia = True # Enkapsulasi: status ketersediaan
        self.penyewa_id = None
    
    # Metode dasar yang akan di-override (Polimorfisme)
    def hitung_total_sewa(self, jumlah_hari):
        return self.harga_per_hari * jumlah_hari
        
    # Metode utilitas untuk memformat harga agar mudah dibaca di web
    def format_harga(self, harga):
        return f"Rp {harga:,.0f}".replace(",", ".")
    
    # Metode string untuk tampilan default di web
    def __str__(self):
        return self.nama_model

class KameraDigital(Gadget):
    """Subkelas untuk Kamera (Pewarisan & Polimorfisme)"""
    def __init__(self, id_aset, nama_model, harga_per_hari, deposit, resolusi):
        # Pewarisan: memanggil konstruktor kelas induk
        super().__init__(id_aset, nama_model, harga_per_hari, deposit)
        self.resolusi = resolusi
        self.biaya_kebersihan_sensor = 25000 
    
    # Polimorfisme: Override (menambah biaya kebersihan)
    def hitung_total_sewa(self, jumlah_hari):
        biaya_dasar = super().hitung_total_sewa(jumlah_hari)
        return biaya_dasar + self.biaya_kebersihan_sensor
        
    # Override string untuk tampilan spesifik di web
    def __str__(self):
        return f"Kamera: {self.nama_model} ({self.resolusi}MP)"

class iPhone(Gadget):
    """Subkelas untuk iPhone (Pewarisan & Polimorfisme)"""
    def __init__(self, id_aset, nama_model, harga_per_hari, deposit, kapasitas):
        super().__init__(id_aset, nama_model, harga_per_hari, deposit)
        self.kapasitas = kapasitas
        self.biaya_reset_admin = 15000
        
    # Polimorfisme: Override (menambah biaya reset admin)
    def hitung_total_sewa(self, jumlah_hari):
        biaya_dasar = super().hitung_total_sewa(jumlah_hari)
        return biaya_dasar + self.biaya_reset_admin
        
    def __str__(self):
        return f"iPhone: {self.nama_model} ({self.kapasitas}GB)"

class SistemRental:
    """Kelas Pengelola Utama untuk menyimpan semua data."""
    def __init__(self):
        self.daftar_aset = {}
        self.daftar_pelanggan = {}

    def tambah_data(self, objek):
        if isinstance(objek, Gadget):
            self.daftar_aset[objek.id_aset] = objek
        elif isinstance(objek, Pelanggan):
            self.daftar_pelanggan[objek.id_pelanggan] = objek
            
# ==========================================================
# BAGIAN 2: INISIALISASI DATA & APLIKASI FLASK
# ==========================================================

# Inisialisasi Sistem Rental
rental_app_oop = SistemRental()

# Tambah Data Aset
rental_app_oop.tambah_data(KameraDigital("C01", "Canon EOS R6", 350000, 1500000, "24.2"))
rental_app_oop.tambah_data(KameraDigital("C02", "Sony A7 IV", 400000, 1800000, "33"))
rental_app_oop.tambah_data(KameraDigital("C03", "Panasonic GH6", 110000, 1000000, "25MP"))
rental_app_oop.tambah_data(iPhone("IP01", "iPhone 15 Pro", 200000, 1000000, "256"))
rental_app_oop.tambah_data(iPhone("IP02", "iPhone SE", 120000, 500000, "64"))
rental_app_oop.tambah_data(iPhone("IP03", "iPhone 11 Pro Max", 150000, 80000, "256"))

# Tambah Data Pelanggan
rental_app_oop.tambah_data(Pelanggan("P001", "Budi Santoso"))
rental_app_oop.tambah_data(Pelanggan("P002", "Siti Aisyah"))

# Inisialisasi Aplikasi Flask
app = Flask(__name__)

# ==========================================================
# BAGIAN 3: ROUTING APLIKASI WEB (Menggunakan HTML Template)
# ==========================================================

# Rute Utama: Menampilkan Daftar Aset (Menggunakan index.html)
@app.route('/')
def index():
    aset_tersedia = [aset for aset in rental_app_oop.daftar_aset.values() if aset.is_tersedia]
    aset_disewa = [aset for aset in rental_app_oop.daftar_aset.values() if not aset.is_tersedia]

    # Pastikan Anda memiliki folder 'templates' dengan file 'index.html' di dalamnya
    return render_template('index.html', 
                           aset_tersedia=aset_tersedia, 
                           aset_disewa=aset_disewa, 
                           rental_app_oop=rental_app_oop)


# Rute Sewa Aset (Form dan Proses) - DIPERBARUI untuk Pembayaran
@app.route('/sewa/<id_aset>', methods=['GET', 'POST'])
def sewa_aset(id_aset):
    aset = rental_app_oop.daftar_aset.get(id_aset)
    if not aset or not aset.is_tersedia:
        return "Aset tidak valid atau tidak tersedia.", 404

    if request.method == 'POST':
        # --- PROSES UNTUK PELANGGAN BARU ---
        nama_pelanggan_baru = request.form['nama_pelanggan']
        via_pembayaran = request.form['via_pembayaran'] # <--- Menerima data baru
        try:
            jumlah_hari = int(request.form['jumlah_hari'])
        except (ValueError, KeyError):
            return "Input tidak valid.", 400
            
        # 1. Buat ID Pelanggan Baru
        next_id_number = len(rental_app_oop.daftar_pelanggan) + 1
        new_pelanggan_id = f"P{next_id_number:03d}"
        
        # 2. Daftarkan Pelanggan Baru ke Sistem OOP
        pelanggan_baru = Pelanggan(new_pelanggan_id, nama_pelanggan_baru)
        rental_app_oop.tambah_data(pelanggan_baru)

        # 3. Proses Transaksi
        total_sewa = aset.hitung_total_sewa(jumlah_hari)
        total_bayar = total_sewa + aset.deposit

        # Mengubah status aset
        aset.is_tersedia = False
        aset.penyewa_id = new_pelanggan_id

        # Mengirim data via_pembayaran ke HTML
        return render_template('sewa.html', 
                               aset=aset, 
                               jumlah_hari=jumlah_hari, 
                               total_sewa=total_sewa, 
                               total_bayar=total_bayar, 
                               pelanggan_id=pelanggan_baru,
                               via_pembayaran=via_pembayaran) 
        # --- END POST PROCESS ---

    # Tampilan Form Sewa (GET request)
    return render_template('sewa.html', aset=aset)
@app.route('/kembalikan/<id_aset>')
def kembalikan_aset(id_aset):
    aset = rental_app_oop.daftar_aset.get(id_aset)
    if not aset or aset.is_tersedia:
        # Jika aset tidak ditemukan atau sudah tersedia
        return render_template_string(
            """
            <div style="font-family: Arial, sans-serif; max-width: 600px; margin: 50px auto; padding: 20px; border: 1px solid #ffc107; background-color: #fff3cd; border-radius: 8px;">
                <h2 style="color: #856404;">⚠️ Gagal Pengembalian</h2>
                <p>Aset ID <b>{{ id_aset }}</b> tidak valid atau tidak sedang disewa.</p>
                <p><a href="{{ url_for('index') }}" style="color: #007bff; text-decoration: none;">&larr; Kembali ke Menu Utama</a></p>
            </div>
            """, 
            id_aset=id_aset
        )

    penyewa = rental_app_oop.daftar_pelanggan.get(aset.penyewa_id)

    # Proses Pengembalian
    aset.is_tersedia = True
    aset.penyewa_id = None
    
    # === STRUKTUR HTML BARU DENGAN CSS INLINE ===
    html_output = f"""
    <!DOCTYPE html>
    <html lang="id">
    <head>
        <title>Pengembalian Berhasil</title>
        <style>
            /* Gaya CSS Bernuansa Pink */
            body {{ font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; background-color: #fce4ec; color: #333; margin: 0; padding: 0; }}
            .container {{ max-width: 600px; margin: 50px auto; padding: 30px; border-radius: 12px; background-color: #ffffff; box-shadow: 0 4px 12px rgba(255, 105, 180, 0.2); text-align: center; }}
            h1 {{ color: #ff69b4; margin-bottom: 20px; border-bottom: 2px solid #ffb6c1; padding-bottom: 10px; }}
            .icon {{ font-size: 60px; color: #ff69b4; margin-bottom: 15px; }}
            .details {{ text-align: left; margin: 20px 0; padding: 15px; border: 1px dashed #f8bbd0; border-radius: 6px; background-color: #ffebee; }}
            .details strong {{ color: #880e4f; display: inline-block; width: 150px; }}
            .deposit {{ font-size: 1.1em; color: #dc3545; font-weight: bold; margin-top: 15px; }}
            .btn-back {{ display: inline-block; background-color: #ff69b4; color: white; padding: 10px 20px; text-decoration: none; border-radius: 5px; margin-top: 25px; transition: background-color 0.3s; }}
            .btn-back:hover {{ background-color: #db7093; }}
        </style>
    </head>
    <body>
        <div class="container">
            <div class="icon">✓</div>
            <h1>Pengembalian Berhasil!</h1>
            
            <div class="details">
                <p><strong>Aset Dikembalikan:</strong> {aset.nama_model} ({aset.id_aset})</p>
                <p><strong>Penyewa Sebelumnya:</strong> {penyewa.nama} ({penyewa.id_pelanggan})</p>
            </div>

            <h2>Detail Jaminan</h2>
            <div class="deposit">
                Deposit Sebesar: {aset.format_harga(aset.deposit)}
            </div>
            <p style="color: #6c757d; font-size: small;">Telah dikembalikan (asumsi aset tidak mengalami kerusakan).</p>
            
            <a href="{url_for('index')}" class="btn-back">Kembali ke Daftar Aset</a>
        </div>
    </body>
    </html>
    """
    return render_template_string(html_output)

# ==========================================================
# BAGIAN 4: EKSEKUSI APLIKASI
# ==========================================================
if __name__ == '__main__':
    # Jalankan aplikasi menggunakan 'py app.py' di Terminal
    app.run(debug=True)