"""
Test untuk modul OOP (models.py)
Menguji semua konsep dari soal bagian 1
"""
from api.models import Makanan, KonsumsiHarian, User

def test_oop_creation():
    """Test pembuatan objek OOP"""
    # Buat objek makanan
    nasi = Makanan(1, "Nasi Putih", 130, 2.7, 0.3, 28)
    
    assert nasi.id == 1
    assert nasi.nama == "Nasi Putih"
    assert nasi.kalori == 130
    print("✅ OOP creation passed")

def test_string_operation():
    """Test operasi string"""
    makanan = Makanan(1, "Ayam Goreng", 250)
    
    # Test __str__ method
    str_repr = str(makanan)
    assert "Ayam Goreng" in str_repr
    assert "kalori" in str_repr.lower()
    print("✅ String operation passed")

def test_percabangan():
    """Test percabangan"""
    # Makanan rendah kalori
    brokoli = Makanan(1, "Brokoli", 55)
    assert brokoli.cek_rendah_kalori() == "Rendah Kalori"
    
    # Makanan tinggi kalori
    burger = Makanan(2, "Burger", 500)
    assert burger.cek_rendah_kalori() == "Tinggi Kalori"
    
    # Test kategori berdasarkan nutrisi
    protein_bar = Makanan(3, "Protein Bar", 200, 20, 5, 10)
    assert protein_bar.get_kategori() == "High-Protein"
    
    print("✅ Percabangan passed")

def test_function():
    """Test function"""
    makanan = Makanan(1, "Test Food", 0, 10, 5, 20)
    
    # Hitung kalori dari makronutrien
    kalori_dari_makro = makanan.hitung_kalori_dari_makro()
    expected = (10*4) + (5*9) + (20*4)  # protein*4 + lemak*9 + karbo*4
    assert kalori_dari_makro == expected
    print("✅ Function passed")

def test_list_operations():
    """Test operasi list"""
    konsumsi = KonsumsiHarian("2024-01-01", "user123")
    
    # Awalnya kosong
    assert len(konsumsi.daftar_makanan) == 0
    
    # Tambah makanan
    nasi = Makanan(1, "Nasi", 130)
    ayam = Makanan(2, "Ayam", 165)
    
    konsumsi.tambah_makanan(nasi)
    konsumsi.tambah_makanan(ayam)
    
    # Sekarang ada 2 makanan
    assert len(konsumsi.daftar_makanan) == 2
    print("✅ List operations passed")

def test_perulangan():
    """Test perulangan"""
    konsumsi = KonsumsiHarian("2024-01-01", "user123")
    
    # Tambah beberapa makanan
    makanan_list = [
        Makanan(1, "Makanan 1", 100, 5, 2, 10),
        Makanan(2, "Makanan 2", 200, 10, 5, 20),
        Makanan(3, "Makanan 3", 150, 7, 3, 15)
    ]
    
    for makanan in makanan_list:
        konsumsi.tambah_makanan(makanan)
    
    # Hitung total dengan perulangan
    total = konsumsi.hitung_total_nutrisi()
    
    assert total['kalori'] == 450  # 100+200+150
    assert total['protein'] == 22  # 5+10+7
    print("✅ Perulangan passed")

def test_operasi_string_pencarian():
    """Test operasi string untuk pencarian"""
    konsumsi = KonsumsiHarian("2024-01-01", "user123")
    
    # Tambah makanan
    konsumsi.tambah_makanan(Makanan(1, "Nasi Putih", 130))
    konsumsi.tambah_makanan(Makanan(2, "Nasi Goreng", 250))
    konsumsi.tambah_makanan(Makanan(3, "Ayam Goreng", 165))
    
    # Cari dengan string
    hasil_nasi = konsumsi.cari_makanan("nasi")
    assert len(hasil_nasi) == 2
    
    hasil_ayam = konsumsi.cari_makanan("ayam")
    assert len(hasil_ayam) == 1
    
    # Case insensitive test
    hasil_NASA = konsumsi.cari_makanan("NASA")  # uppercase
    assert len(hasil_NASA) == 2
    print("✅ String search operation passed")

def test_user_class():
    """Test class User dengan semua konsep"""
    user = User("user123", "John Doe", 30, 70, 175)
    
    # Test function hitung BMR
    bmr = user.hitung_bmr()
    assert isinstance(bmr, float)
    assert bmr > 0
    
    # Test rekomendasi target dengan percabangan
    rekomendasi = user.rekomendasi_target()
    
    # Pastikan semua field ada
    assert 'target_kalori' in rekomendasi
    assert 'rekomendasi' in rekomendasi
    assert 'bmr' in rekomendasi
    
    # Test percabangan berdasarkan usia
    user_muda = User("user124", "Alice", 16, 55, 160)
    rekom_muda = user_muda.rekomendasi_target()
    assert "remaja" in rekom_muda['rekomendasi'].lower()
    
    user_tua = User("user125", "Bob", 65, 75, 170)
    rekom_tua = user_tua.rekomendasi_target()
    assert "lanjut" in rekom_tua['rekomendasi'].lower()
    
    print("✅ User class passed")

def test_integrated_scenario():
    """Test skenario terintegrasi menggunakan semua konsep"""
    print("\n🔍 Running integrated scenario test...")
    
    # 1. BUAT USER (OOP)
    user = User("test_user", "Test User", 25, 65, 170)
    
    # 2. BUAT MAKANAN (OOP)
    makanan1 = Makanan(1, "Sarapan: Oatmeal", 150, 5, 3, 27)
    makanan2 = Makanan(2, "Makan Siang: Nasi + Ayam", 450, 30, 15, 45)
    makanan3 = Makanan(3, "Snack: Apel", 95, 0.5, 0.3, 25)
    
    # 3. BUAT KONSUMSI HARIAN (LIST)
    konsumsi = KonsumsiHarian("2024-01-01", user.id)
    
    # 4. TAMBAH MAKANAN KE LIST (LIST OPERATION)
    konsumsi.tambah_makanan(makanan1)
    konsumsi.tambah_makanan(makanan2)
    konsumsi.tambah_makanan(makanan3)
    
    # 5. HITUNG TOTAL DENGAN PERULANGAN
    total = konsumsi.hitung_total_nutrisi()
    assert total['kalori'] == 695  # 150+450+95
    
    # 6. ANALISIS DENGAN PERCABANGAN
    analisis = konsumsi.analisis_konsumsi()
    assert 'status' in analisis
    assert 'rekomendasi' in analisis
    
    # 7. OPERASI STRING: CARI MAKANAN
    hasil_cari = konsumsi.cari_makanan("apel")
    assert len(hasil_cari) == 1
    
    # 8. FUNCTION: HITUNG KALORI DARI MAKRO
    kalori_makro = makanan2.hitung_kalori_dari_makro()
    
    print("✅ Integrated scenario passed - semua konsep berfungsi!")

if __name__ == "__main__":
    print("=== MENJALANKAN TES OOP & KONSEP DASAR ===")
    
    tests = [
        test_oop_creation,
        test_string_operation,
        test_percabangan,
        test_function,
        test_list_operations,
        test_perulangan,
        test_operasi_string_pencarian,
        test_user_class,
        test_integrated_scenario
    ]
    
    passed = 0
    failed = 0
    
    for test in tests:
        try:
            test()
            passed += 1
        except AssertionError as e:
            print(f"❌ {test.__name__} failed: {str(e)}")
            failed += 1
        except Exception as e:
            print(f"❌ {test.__name__} error: {str(e)}")
            failed += 1
    
    print("\n" + "="*50)
    print(f"📊 HASIL TES OOP: {passed} passed, {failed} failed")
    print("="*50)
    
    if failed == 0:
        print("🎉 SEMUA TES OOP BERHASIL!")
    else:
        print("⚠️ Beberapa tes OOP gagal")