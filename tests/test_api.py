"""
Test untuk REST API Server
Memenuhi soal bagian 2a: Pengujian API
"""
import pytest
import requests
import json
from datetime import datetime

BASE_URL = "http://localhost:5000/api"

def test_health_check():
    """Test endpoint health check"""
    response = requests.get(f"{BASE_URL}/health")
    assert response.status_code == 200
    data = response.json()
    assert data['status'] == 'healthy'
    print("✅ Health check passed")

def test_get_all_makanan():
    """Test mendapatkan semua makanan"""
    response = requests.get(f"{BASE_URL}/makanan")
    assert response.status_code == 200
    data = response.json()
    assert data['success'] == True
    assert isinstance(data['data'], list)
    print(f"✅ Get all makanan passed: {len(data['data'])} items")

def test_get_single_makanan():
    """Test mendapatkan satu makanan"""
    response = requests.get(f"{BASE_URL}/makanan/1")
    assert response.status_code == 200
    data = response.json()
    assert data['success'] == True
    assert 'nama' in data['data']
    print(f"✅ Get single makanan passed: {data['data']['nama']}")

def test_search_makanan():
    """Test pencarian makanan"""
    response = requests.get(f"{BASE_URL}/makanan/search?q=nasi")
    assert response.status_code == 200
    data = response.json()
    assert data['success'] == True
    print(f"✅ Search makanan passed: {data['count']} results")

def test_tambah_konsumsi():
    """Test menambahkan konsumsi"""
    payload = {
        'user_id': 'test_user',
        'tanggal': '2024-01-01',
        'makanan_id': 1,
        'porsi': 1.5
    }
    
    response = requests.post(
        f"{BASE_URL}/konsumsi",
        json=payload,
        headers={'Content-Type': 'application/json'}
    )
    
    assert response.status_code == 200
    data = response.json()
    assert data['success'] == True
    print("✅ Tambah konsumsi passed")

def test_get_konsumsi_harian():
    """Test mendapatkan konsumsi harian"""
    response = requests.get(f"{BASE_URL}/konsumsi/test_user/2024-01-01")
    assert response.status_code == 200
    data = response.json()
    assert data['success'] == True
    print("✅ Get konsumsi harian passed")

def test_create_user():
    """Test membuat user baru"""
    payload = {
        'id': 'new_user_123',
        'nama': 'John Doe',
        'usia': 30,
        'berat': 70,
        'tinggi': 175
    }
    
    response = requests.post(
        f"{BASE_URL}/user",
        json=payload,
        headers={'Content-Type': 'application/json'}
    )
    
    assert response.status_code == 200
    data = response.json()
    assert data['success'] == True
    print("✅ Create user passed")

def test_demo_oop_endpoint():
    """Test endpoint demo OOP"""
    response = requests.get(f"{BASE_URL}/demo/oop")
    assert response.status_code == 200
    data = response.json()
    
    # Verifikasi semua konsep ada
    assert data['demo_oop'] == True
    assert 'contoh_makanan' in data
    assert 'percabangan' in data
    assert 'perulangan_hitung_total' in data
    assert 'operasi_string_pencarian' in data
    assert 'function_hitung_kalori' in data
    assert 'list_operasi' in data
    
    print("✅ Demo OOP endpoint passed")

if __name__ == "__main__":
    print("=== MENJALANKAN TES API ===")
    
    # Jalankan semua test
    tests = [
        test_health_check,
        test_get_all_makanan,
        test_get_single_makanan,
        test_search_makanan,
        test_tambah_konsumsi,
        test_get_konsumsi_harian,
        test_create_user,
        test_demo_oop_endpoint
    ]
    
    passed = 0
    failed = 0
    
    for test in tests:
        try:
            test()
            passed += 1
        except Exception as e:
            print(f"❌ {test.__name__} failed: {str(e)}")
            failed += 1
    
    print("\n" + "="*50)
    print(f"📊 HASIL TES: {passed} passed, {failed} failed")
    print("="*50)
    
    if failed == 0:
        print("🎉 SEMUA TES BERHASIL!")
    else:
        print("⚠️ Beberapa tes gagal")