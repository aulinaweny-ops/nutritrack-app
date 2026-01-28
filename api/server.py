"""
REST API Server menggunakan Flask
Memenuhi soal bagian 2a: Pembuatan dan pengujian API
"""
from flask import Flask, jsonify, request
from flask_cors import CORS
import json
from datetime import datetime

# ============ IMPOR MODUL LOKAL ============
# Untuk menghindari import error, kita akan definisikan class langsung di sini

# Class OOP - ditempatkan di file yang sama
class Makanan:
    """Class untuk merepresentasikan makanan dengan nutrisinya"""
    
    def __init__(self, id_makanan: int, nama: str, kalori: float, 
                 protein: float = 0, lemak: float = 0, karbohidrat: float = 0):
        self.id = id_makanan
        self.nama = nama
        self.kalori = kalori
        self.protein = protein
        self.lemak = lemak
        self.karbohidrat = karbohidrat
    
    def __str__(self):
        return f"{self.nama}: {self.kalori} kalori"
    
    def hitung_kalori_dari_makro(self):
        return (self.protein * 4) + (self.karbohidrat * 4) + (self.lemak * 9)
    
    def cek_rendah_kalori(self):
        if self.kalori < 100:
            return "Rendah Kalori"
        elif 100 <= self.kalori <= 300:
            return "Kalori Sedang"
        else:
            return "Tinggi Kalori"
    
    def get_kategori(self):
        if self.protein >= max(self.karbohidrat, self.lemak):
            return "High-Protein"
        elif self.karbohidrat >= max(self.protein, self.lemak):
            return "High-Carb"
        else:
            return "High-Fat"


class KonsumsiHarian:
    """Class untuk mencatat konsumsi makanan harian"""
    
    def __init__(self, tanggal: str, user_id: str):
        self.tanggal = tanggal
        self.user_id = user_id
        self.daftar_makanan = []
        self.target_kalori = 2000
    
    def tambah_makanan(self, makanan: Makanan):
        self.daftar_makanan.append(makanan)
    
    def hitung_total_nutrisi(self):
        total_kalori = 0
        total_protein = 0
        total_lemak = 0
        total_karbohidrat = 0
        
        for makanan in self.daftar_makanan:
            total_kalori += makanan.kalori
            total_protein += makanan.protein
            total_lemak += makanan.lemak
            total_karbohidrat += makanan.karbohidrat
        
        return {
            'kalori': total_kalori,
            'protein': total_protein,
            'lemak': total_lemak,
            'karbohidrat': total_karbohidrat
        }
    
    def analisis_konsumsi(self):
        total = self.hitung_total_nutrisi()
        kalori_hari_ini = total['kalori']
        
        if kalori_hari_ini < self.target_kalori * 0.8:
            status = "Di bawah target"
            rekomendasi = "Tambah porsi makan sehat"
        elif kalori_hari_ini <= self.target_kalori:
            status = "Pada target"
            rekomendasi = "Pertahankan!"
        else:
            status = "Melebihi target"
            rekomendasi = "Kurangi porsi atau olahraga lebih"
        
        return {
            'status': status,
            'rekomendasi': rekomendasi,
            'persentase': (kalori_hari_ini / self.target_kalori) * 100,
            'detail': total
        }
    
    def cari_makanan(self, keyword: str):
        hasil = []
        keyword = keyword.lower()
        
        for makanan in self.daftar_makanan:
            if keyword in makanan.nama.lower():
                hasil.append(makanan)
        
        return hasil
    
    def get_makanan_tertinggi(self, nutrisi: str):
        if not self.daftar_makanan:
            return None
        
        if nutrisi == 'kalori':
            return max(self.daftar_makanan, key=lambda x: x.kalori)
        elif nutrisi == 'protein':
            return max(self.daftar_makanan, key=lambda x: x.protein)
        
        return None


class User:
    """Class untuk pengguna"""
    
    def __init__(self, user_id: str, nama: str, usia: int, berat: float, tinggi: float):
        self.id = user_id
        self.nama = nama
        self.usia = usia
        self.berat = berat
        self.tinggi = tinggi
    
    def hitung_bmr(self):
        bmr = (10 * self.berat) + (6.25 * self.tinggi) - (5 * self.usia) + 5
        return bmr
    
    def rekomendasi_target(self, aktivitas_level=1.2):
        bmr = self.hitung_bmr()
        target = bmr * aktivitas_level
        
        if self.usia < 18:
            rekomendasi = "Target disesuaikan untuk remaja"
        elif self.usia < 30:
            rekomendasi = "Target untuk dewasa muda"
        elif self.usia < 50:
            rekomendasi = "Target untuk dewasa"
        else:
            rekomendasi = "Target disesuaikan untuk usia lanjut"
        
        return {
            'target_kalori': round(target),
            'rekomendasi': rekomendasi,
            'bmr': round(bmr)
        }


# Database sederhana
MAKANAN_DATABASE = [
    {
        "id": 1,
        "nama": "Nasi Putih",
        "kalori": 130,
        "protein": 2.7,
        "lemak": 0.3,
        "karbohidrat": 28
    },
    {
        "id": 2,
        "nama": "Ayam Goreng",
        "kalori": 250,
        "protein": 25,
        "lemak": 15,
        "karbohidrat": 0
    },
    {
        "id": 3,
        "nama": "Telur Rebus",
        "kalori": 78,
        "protein": 6.3,
        "lemak": 5.3,
        "karbohidrat": 0.6
    },
    {
        "id": 4,
        "nama": "Brokoli Rebus",
        "kalori": 55,
        "protein": 3.7,
        "lemak": 0.6,
        "karbohidrat": 11
    },
    {
        "id": 5,
        "nama": "Pisang",
        "kalori": 105,
        "protein": 1.3,
        "lemak": 0.4,
        "karbohidrat": 27
    }
]

# In-memory storage
makanan_db = {item["id"]: item for item in MAKANAN_DATABASE}
users_db = {}
konsumsi_db = {}


# Fungsi database helper
def get_all_makanan():
    return list(makanan_db.values())


def get_makanan_by_id(makanan_id):
    return makanan_db.get(makanan_id)


def search_makanan(keyword):
    hasil = []
    keyword = keyword.lower()
    
    for makanan in makanan_db.values():
        if keyword in makanan["nama"].lower():
            hasil.append(makanan)
    
    return hasil


def add_konsumsi(user_id, tanggal, makanan_id, porsi=1):
    if user_id not in konsumsi_db:
        konsumsi_db[user_id] = {}
    
    if tanggal not in konsumsi_db[user_id]:
        konsumsi_db[user_id][tanggal] = []
    
    makanan = get_makanan_by_id(makanan_id)
    if makanan:
        makanan_copy = makanan.copy()
        for key in ['kalori', 'protein', 'lemak', 'karbohidrat']:
            if key in makanan_copy:
                makanan_copy[key] *= porsi
        
        konsumsi_db[user_id][tanggal].append(makanan_copy)
        return True
    
    return False


def get_konsumsi_harian(user_id, tanggal):
    return konsumsi_db.get(user_id, {}).get(tanggal, [])


def create_user(user_data):
    user_id = user_data["id"]
    users_db[user_id] = user_data
    return user_id


# ============ INISIALISASI FLASK APP ============
app = Flask(__name__)
CORS(app)  # Untuk izin cross-origin

# ============ ENDPOINT API ============

@app.route('/')
def home():
    """Redirect ke halaman utama API"""
    return '''
    <html>
        <head><title>NutriTrack API</title></head>
        <body>
            <h1>🚀 NutriTrack REST API</h1>
            <p>API berjalan dengan baik!</p>
            <h3>Endpoint yang tersedia:</h3>
            <ul>
                <li><a href="/api/health">/api/health</a> - Cek kesehatan server</li>
                <li><a href="/api/makanan">/api/makanan</a> - Dapatkan semua makanan</li>
                <li><a href="/api/demo/oop">/api/demo/oop</a> - Demo OOP concepts</li>
            </ul>
        </body>
    </html>
    '''


@app.route('/api/health', methods=['GET'])
def health_check():
    """Endpoint untuk cek kesehatan server"""
    return jsonify({
        'status': 'healthy',
        'message': 'NutriTrack API is running',
        'timestamp': datetime.now().isoformat(),
        'endpoints': [
            '/api/makanan',
            '/api/makanan/search?q=<keyword>',
            '/api/konsumsi',
            '/api/user',
            '/api/demo/oop'
        ]
    })


@app.route('/api/makanan', methods=['GET'])
def get_all_makanan_endpoint():
    """GET: Mendapatkan semua makanan"""
    makanan_list = get_all_makanan()
    return jsonify({
        'success': True,
        'count': len(makanan_list),
        'data': makanan_list
    })


@app.route('/api/makanan/<int:makanan_id>', methods=['GET'])
def get_makanan_endpoint(makanan_id):
    """GET: Mendapatkan makanan berdasarkan ID"""
    makanan = get_makanan_by_id(makanan_id)
    if makanan:
        return jsonify({
            'success': True,
            'data': makanan
        })
    return jsonify({
        'success': False,
        'message': 'Makanan tidak ditemukan'
    }), 404


@app.route('/api/makanan/search', methods=['GET'])
def search_makanan_endpoint():
    """GET: Pencarian makanan berdasarkan nama"""
    keyword = request.args.get('q', '')
    if not keyword:
        return jsonify({
            'success': False,
            'message': 'Parameter q diperlukan'
        }), 400
    
    hasil = search_makanan(keyword)
    return jsonify({
        'success': True,
        'count': len(hasil),
        'data': hasil
    })


@app.route('/api/konsumsi', methods=['POST'])
def tambah_konsumsi():
    """POST: Menambahkan konsumsi makanan"""
    try:
        data = request.get_json()
        if not data:
            return jsonify({
                'success': False,
                'message': 'Data JSON diperlukan'
            }), 400
        
        # Validasi input
        required_fields = ['user_id', 'tanggal', 'makanan_id']
        for field in required_fields:
            if field not in data:
                return jsonify({
                    'success': False,
                    'message': f'Field {field} diperlukan'
                }), 400
        
        # Tambah ke database
        success = add_konsumsi(
            user_id=data['user_id'],
            tanggal=data['tanggal'],
            makanan_id=data['makanan_id'],
            porsi=data.get('porsi', 1)
        )
        
        if success:
            return jsonify({
                'success': True,
                'message': 'Konsumsi berhasil ditambahkan'
            })
        else:
            return jsonify({
                'success': False,
                'message': 'Gagal menambahkan konsumsi'
            }), 400
            
    except Exception as e:
        return jsonify({
            'success': False,
            'message': f'Error: {str(e)}'
        }), 500


@app.route('/api/konsumsi/<user_id>/<tanggal>', methods=['GET'])
def get_konsumsi_harian_endpoint(user_id, tanggal):
    """GET: Mendapatkan konsumsi harian"""
    konsumsi = get_konsumsi_harian(user_id, tanggal)
    
    # Hitung total nutrisi menggunakan OOP Class
    konsumsi_obj = KonsumsiHarian(tanggal, user_id)
    
    for item in konsumsi:
        makanan = Makanan(
            id_makanan=item['id'],
            nama=item['nama'],
            kalori=item['kalori'],
            protein=item.get('protein', 0),
            lemak=item.get('lemak', 0),
            karbohidrat=item.get('karbohidrat', 0)
        )
        konsumsi_obj.tambah_makanan(makanan)
    
    total_nutrisi = konsumsi_obj.hitung_total_nutrisi()
    analisis = konsumsi_obj.analisis_konsumsi()
    
    return jsonify({
        'success': True,
        'tanggal': tanggal,
        'total_makanan': len(konsumsi),
        'konsumsi': konsumsi,
        'total_nutrisi': total_nutrisi,
        'analisis': analisis
    })


@app.route('/api/user', methods=['POST'])
def create_user_endpoint():
    """POST: Membuat user baru"""
    try:
        data = request.get_json()
        if not data:
            return jsonify({
                'success': False,
                'message': 'Data JSON diperlukan'
            }), 400
        
        # Validasi
        if 'id' not in data or 'nama' not in data:
            return jsonify({
                'success': False,
                'message': 'ID dan nama diperlukan'
            }), 400
        
        # Buat user menggunakan OOP Class
        user_obj = User(
            user_id=data['id'],
            nama=data['nama'],
            usia=data.get('usia', 25),
            berat=data.get('berat', 65),
            tinggi=data.get('tinggi', 170)
        )
        
        # Simpan ke database
        create_user({
            'id': data['id'],
            'nama': data['nama'],
            'usia': data.get('usia', 25),
            'berat': data.get('berat', 65),
            'tinggi': data.get('tinggi', 170),
            'bmr': user_obj.hitung_bmr(),
            'target': user_obj.rekomendasi_target()
        })
        
        return jsonify({
            'success': True,
            'message': 'User berhasil dibuat',
            'user_id': data['id'],
            'data': {
                'bmr': user_obj.hitung_bmr(),
                'target_rekomendasi': user_obj.rekomendasi_target()
            }
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'message': f'Error: {str(e)}'
        }), 500


@app.route('/api/analisis/<user_id>/<tanggal>', methods=['GET'])
def analisis_konsumsi_endpoint(user_id, tanggal):
    """GET: Analisis lengkap konsumsi harian"""
    konsumsi = get_konsumsi_harian(user_id, tanggal)
    
    if not konsumsi:
        return jsonify({
            'success': False,
            'message': 'Tidak ada data konsumsi'
        }), 404
    
    # Gunakan OOP untuk analisis
    konsumsi_obj = KonsumsiHarian(tanggal, user_id)
    
    # PERULANGAN untuk menambahkan makanan
    for item in konsumsi:
        makanan = Makanan(
            id_makanan=item['id'],
            nama=item['nama'],
            kalori=item['kalori'],
            protein=item.get('protein', 0),
            lemak=item.get('lemak', 0),
            karbohidrat=item.get('karbohidrat', 0)
        )
        konsumsi_obj.tambah_makanan(makanan)
    
    # Dapatkan analisis
    analisis = konsumsi_obj.analisis_konsumsi()
    makanan_tertinggi = konsumsi_obj.get_makanan_tertinggi('kalori')
    
    # PERCABANGAN untuk rekomendasi tambahan
    rekomendasi_tambahan = ""
    if analisis['persentase'] > 120:
        rekomendasi_tambahan = "Pertimbangkan untuk mengurangi porsi makan berikutnya"
    elif analisis['persentase'] < 80:
        rekomendasi_tambahan = "Tambah asupan protein untuk menjaga massa otot"
    
    return jsonify({
        'success': True,
        'analisis': analisis,
        'rekomendasi_tambahan': rekomendasi_tambahan,
        'makanan_kalori_tertinggi': {
            'nama': makanan_tertinggi.nama if makanan_tertinggi else 'Tidak ada',
            'kalori': makanan_tertinggi.kalori if makanan_tertinggi else 0
        },
        'ringkasan': {
            'total_makanan': len(konsumsi),
            'kategori_makanan': [m.cek_rendah_kalori() for m in konsumsi_obj.daftar_makanan]
        }
    })


@app.route('/api/demo/oop', methods=['GET'])
def demo_oop():
    """Endpoint khusus untuk mendemonstrasikan OOP, percabangan, perulangan"""
    # Contoh penggunaan semua konsep dari soal bagian 1
    
    # 1. BUAT OBJEK OOP
    nasi = Makanan(1, "Nasi Merah", 110, 2.5, 0.9, 23)
    ayam = Makanan(2, "Ayam Panggang", 165, 31, 3.6, 0)
    
    # 2. PERCABANGAN
    kategori_nasi = nasi.cek_rendah_kalori()
    kategori_ayam = ayam.get_kategori()
    
    # 3. BUAT KONSUMSI HARIAN
    konsumsi = KonsumsiHarian("2024-01-01", "user123")
    konsumsi.tambah_makanan(nasi)
    konsumsi.tambah_makanan(ayam)
    
    # 4. PERULANGAN untuk hitung total
    total = konsumsi.hitung_total_nutrisi()
    
    # 5. OPERASI STRING
    hasil_pencarian = konsumsi.cari_makanan("ayam")
    
    # 6. FUNCTION
    kalori_dari_makro = nasi.hitung_kalori_dari_makro()
    
    return jsonify({
        'demo_oop': True,
        'contoh_makanan': [
            str(nasi),
            str(ayam)
        ],
        'percabangan': {
            'nasi_kategori_kalori': kategori_nasi,
            'ayam_kategori_nutrisi': kategori_ayam
        },
        'perulangan_hitung_total': total,
        'operasi_string_pencarian': [str(m) for m in hasil_pencarian],
        'function_hitung_kalori': {
            'nasi_kalori_dari_makro': kalori_dari_makro
        },
        'list_operasi': {
            'jumlah_makanan': len(konsumsi.daftar_makanan),
            'nama_makanan': [m.nama for m in konsumsi.daftar_makanan]
        }
    })


if __name__ == '__main__':
    print("=" * 60)
    print("🚀 NUTRITRACK REST API SERVER")
    print("=" * 60)
    print("\n📡 Endpoint yang tersedia:")
    print("1. GET  /              - Halaman utama")
    print("2. GET  /api/health    - Cek kesehatan server")
    print("3. GET  /api/makanan   - Dapatkan semua makanan")
    print("4. GET  /api/makanan/<id> - Dapatkan makanan by ID")
    print("5. GET  /api/makanan/search?q=<keyword> - Cari makanan")
    print("6. POST /api/konsumsi  - Tambah konsumsi makanan")
    print("7. GET  /api/konsumsi/<user>/<date> - Konsumsi harian")
    print("8. POST /api/user      - Buat user baru")
    print("9. GET  /api/analisis/<user>/<date> - Analisis nutrisi")
    print("10.GET /api/demo/oop   - Demo semua konsep OOP")
    print("\n✅ Server berjalan di: http://localhost:5000")
    print("   • API Health: http://localhost:5000/api/health")
    print("   • Demo OOP:   http://localhost:5000/api/demo/oop")
    print("=" * 60)
    
    app.run(debug=True, port=5000)