"""
Test integrasi antara Client dan Server
"""
import subprocess
import time
import sys
import os

def start_server():
    """Start REST API server"""
    print("🚀 Starting API server...")
    
    # Navigasi ke folder api
    api_dir = os.path.join(os.path.dirname(__file__), '..', 'api')
    
    # Jalankan server di background
    server_process = subprocess.Popen(
        [sys.executable, 'server.py'],
        cwd=api_dir,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE
    )
    
    # Tunggu server startup
    time.sleep(3)
    return server_process

def test_client_connection():
    """Test koneksi dari client ke server"""
    print("\n🔗 Testing client-server connection...")
    
    try:
        import requests
        response = requests.get("http://localhost:5000/api/health", timeout=5)
        
        if response.status_code == 200:
            print("✅ Client dapat terhubung ke server")
            return True
        else:
            print("❌ Server tidak merespons dengan benar")
            return False
            
    except Exception as e:
        print(f"❌ Gagal terhubung: {str(e)}")
        return False

def test_streamlit_app():
    """Test bahwa Streamlit app dapat dijalankan"""
    print("\n🎨 Testing Streamlit app structure...")
    
    client_dir = os.path.join(os.path.dirname(__file__), '..', 'client')
    app_file = os.path.join(client_dir, 'app.py')
    
    if os.path.exists(app_file):
        print("✅ File Streamlit app ditemukan")
        
        # Cek apakah semua modul yang diperlukan ada
        try:
            import streamlit
            import requests
            import pandas
            import plotly
            print("✅ Semua dependency terinstall")
            return True
        except ImportError as e:
            print(f"❌ Dependency error: {str(e)}")
            return False
    else:
        print("❌ File app.py tidak ditemukan")
        return False

def test_full_integration():
    """Test integrasi penuh"""
    print("\n⚡ Testing full integration...")
    
    try:
        import requests
        
        # 1. Buat user via API
        print("1. Creating user via API...")
        user_data = {
            'id': 'integration_test_user',
            'nama': 'Integration Test User',
            'usia': 30,
            'berat': 70,
            'tinggi': 175
        }
        
        response = requests.post(
            "http://localhost:5000/api/user",
            json=user_data,
            headers={'Content-Type': 'application/json'}
        )
        
        if response.status_code != 200:
            print("❌ Gagal membuat user")
            return False
        
        print("✅ User created")
        
        # 2. Tambah konsumsi
        print("2. Adding food consumption...")
        konsumsi_data = {
            'user_id': 'integration_test_user',
            'tanggal': '2024-01-01',
            'makanan_id': 1,
            'porsi': 1.5
        }
        
        response = requests.post(
            "http://localhost:5000/api/konsumsi",
            json=konsumsi_data
        )
        
        if response.status_code != 200:
            print("❌ Gagal menambahkan konsumsi")
            return False
        
        print("✅ Consumption added")
        
        # 3. Dapatkan analisis
        print("3. Getting analysis...")
        response = requests.get(
            "http://localhost:5000/api/analisis/integration_test_user/2024-01-01"
        )
        
        if response.status_code != 200:
            print("❌ Gagal mendapatkan analisis")
            return False
        
        data = response.json()
        print(f"✅ Analysis received: {data['analisis']['status']}")
        
        return True
        
    except Exception as e:
        print(f"❌ Integration test failed: {str(e)}")
        return False

if __name__ == "__main__":
    print("=== TES INTEGRASI CLIENT-SERVER ===")
    
    server_process = None
    
    try:
        # Start server
        server_process = start_server()
        
        # Test koneksi
        if not test_client_connection():
            print("❌ Client-server connection test failed")
            sys.exit(1)
        
        # Test Streamlit app
        if not test_streamlit_app():
            print("❌ Streamlit app test failed")
            sys.exit(1)
        
        # Test integrasi penuh
        if not test_full_integration():
            print("❌ Full integration test failed")
            sys.exit(1)
        
        print("\n" + "="*50)
        print("🎉 SEMUA TES INTEGRASI BERHASIL!")
        print("Sistem client-server berfungsi dengan baik.")
        print("="*50)
        
    except KeyboardInterrupt:
        print("\n\n⚠️ Test dihentikan oleh user")
    except Exception as e:
        print(f"\n❌ Error selama testing: {str(e)}")
    finally:
        # Stop server jika masih berjalan
        if server_process:
            print("\n🛑 Stopping API server...")
            server_process.terminate()
            server_process.wait()