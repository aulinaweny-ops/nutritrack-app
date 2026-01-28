"""
Modul ini berisi implementasi OOP, percabangan, perulangan, function, list, dan string
sesuai dengan soal bagian 1.
"""

class Makanan:
    """Class untuk merepresentasikan makanan dengan nutrisinya"""
    
    def __init__(self, id_makanan: int, nama: str, kalori: float, 
                 protein: float = 0, lemak: float = 0, karbohidrat: float = 0):
        """Inisialisasi objek makanan dengan OOP"""
        self.id = id_makanan
        self.nama = nama
        self.kalori = kalori
        self.protein = protein
        self.lemak = lemak
        self.karbohidrat = karbohidrat
    
    def __str__(self):
        """String representation - OPERASI STRING"""
        return f"{self.nama}: {self.kalori} kalori"
    
    def hitung_kalori_dari_makro(self):
        """Function untuk menghitung kalori dari makronutrien"""
        # 1g protein = 4 kalori, 1g karbohidrat = 4 kalori, 1g lemak = 9 kalori
        return (self.protein * 4) + (self.karbohidrat * 4) + (self.lemak * 9)
    
    def cek_rendah_kalori(self):
        """PERCABANGAN: Cek apakah makanan rendah kalori"""
        if self.kalori < 100:
            return "Rendah Kalori"
        elif 100 <= self.kalori <= 300:
            return "Kalori Sedang"
        else:
            return "Tinggi Kalori"
    
    def get_kategori(self):
        """PERCABANGAN: Tentukan kategori makanan berdasarkan nutrisi dominan"""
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
        self.daftar_makanan = []  # LIST untuk menyimpan makanan
        self.target_kalori = 2000  # Target default
    
    def tambah_makanan(self, makanan: Makanan):
        """Menambahkan makanan ke daftar konsumsi"""
        self.daftar_makanan.append(makanan)
    
    def hitung_total_nutrisi(self):
        """PERULANGAN: Hitung total nutrisi dari semua makanan"""
        total_kalori = 0
        total_protein = 0
        total_lemak = 0
        total_karbohidrat = 0
        
        # PERULANGAN melalui list makanan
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
        """FUNCTION dengan percabangan untuk analisis"""
        total = self.hitung_total_nutrisi()
        kalori_hari_ini = total['kalori']
        
        # PERCABANGAN kompleks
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
        """OPERASI STRING: Cari makanan berdasarkan nama"""
        hasil = []
        keyword = keyword.lower()  # Konversi ke lowercase
        
        for makanan in self.daftar_makanan:
            # Pencarian string case-insensitive
            if keyword in makanan.nama.lower():
                hasil.append(makanan)
        
        return hasil
    
    def get_makanan_tertinggi(self, nutrisi: str):
        """Function dengan list comprehension"""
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
        self.riwayat = {}  # Dictionary untuk riwayat harian
    
    def hitung_bmr(self):
        """Function menghitung Basal Metabolic Rate"""
        # Formula Mifflin-St Jeor
        bmr = (10 * self.berat) + (6.25 * self.tinggi) - (5 * self.usia) + 5
        return bmr
    
    def rekomendasi_target(self, aktivitas_level=1.2):
        """PERCABANGAN: Rekomendasi target berdasarkan level aktivitas"""
        bmr = self.hitung_bmr()
        target = bmr * aktivitas_level
        
        # Rekomendasi berdasarkan usia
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