"""
Streamlit Client Application
Aplikasi frontend untuk mengakses REST API
"""
import streamlit as st
import requests
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime, date
import json

# Konfigurasi
st.set_page_config(
    page_title="NutriTrack - Pencatat Kalori",
    page_icon="🍎",
    layout="wide"
)

# URL API Server
API_BASE_URL = "http://localhost:5000/api"

# ============ FUNGSI HELPER ============
def check_api_health():
    """Cek koneksi ke API server"""
    try:
        response = requests.get(f"{API_BASE_URL}/health", timeout=5)
        return response.status_code == 200
    except:
        return False

def get_all_makanan():
    """Mendapatkan semua makanan dari API"""
    try:
        response = requests.get(f"{API_BASE_URL}/makanan")
        if response.status_code == 200:
            data = response.json()
            return data['data']
        return []
    except:
        return []

def tambah_konsumsi(user_id, tanggal, makanan_id, porsi=1):
    """Mengirim data konsumsi ke API"""
    payload = {
        'user_id': user_id,
        'tanggal': tanggal,
        'makanan_id': makanan_id,
        'porsi': porsi
    }
    
    try:
        response = requests.post(
            f"{API_BASE_URL}/konsumsi",
            json=payload,
            headers={'Content-Type': 'application/json'}
        )
        return response.json()
    except:
        return {'success': False, 'message': 'Gagal terhubung ke server'}

def get_konsumsi_harian(user_id, tanggal):
    """Mendapatkan konsumsi harian dari API"""
    try:
        response = requests.get(f"{API_BASE_URL}/konsumsi/{user_id}/{tanggal}")
        if response.status_code == 200:
            return response.json()
        return None
    except:
        return None

def get_analisis(user_id, tanggal):
    """Mendapatkan analisis dari API"""
    try:
        response = requests.get(f"{API_BASE_URL}/analisis/{user_id}/{tanggal}")
        if response.status_code == 200:
            return response.json()
        return None
    except:
        return None

# ============ APLIKASI STREAMLIT ============
def main():
    # Sidebar Navigasi
    st.sidebar.title("🍎 NutriTrack")
    st.sidebar.markdown("---")
    
    menu = st.sidebar.radio(
        "Menu Utama",
        ["🏠 Dashboard", "📝 Input Makanan", "📊 Analisis Harian", "🍽️ Database Makanan", "⚙️ Profil"]
    )
    
    # Input User ID
    user_id = st.sidebar.text_input("User ID", value="user123")
    tanggal = st.sidebar.date_input("Tanggal", value=date.today())
    tanggal_str = tanggal.strftime("%Y-%m-%d")
    
    # Cek koneksi API
    if not check_api_health():
        st.sidebar.error("⚠️ Tidak dapat terhubung ke API Server")
        st.sidebar.info("Pastikan server berjalan di http://localhost:5000")
        st.sidebar.markdown("""
        **Langkah perbaikan:**
        1. Buka PowerShell baru
        2. `cd api`
        3. `python server.py`
        4. Tunggu hingga server berjalan
        """)
    else:
        st.sidebar.success("✅ Terhubung ke API Server")
    
    st.sidebar.markdown("---")
    st.sidebar.info("Aplikasi Pencatat Kalori dengan REST API")
    
    # Main Content
    if menu == "🏠 Dashboard":
        show_dashboard(user_id, tanggal_str)
    
    elif menu == "📝 Input Makanan":
        show_input_makanan(user_id, tanggal_str)
    
    elif menu == "📊 Analisis Harian":
        show_analisis(user_id, tanggal_str)
    
    elif menu == "🍽️ Database Makanan":
        show_database_makanan()
    
    elif menu == "⚙️ Profil":
        show_profil()

def show_dashboard(user_id, tanggal_str):
    """Halaman Dashboard"""
    st.title("📊 Dashboard NutriTrack")
    st.markdown("---")
    
    # Kolom untuk statistik
    col1, col2, col3, col4 = st.columns(4)
    
    # Ambil data konsumsi
    data_konsumsi = get_konsumsi_harian(user_id, tanggal_str)
    
    if data_konsumsi and data_konsumsi['success']:
        total_nutrisi = data_konsumsi['total_nutrisi']
        analisis = data_konsumsi['analisis']
        
        with col1:
            st.metric(
                label="Total Kalori",
                value=f"{total_nutrisi['kalori']:.0f}",
                delta=f"{analisis['persentase']:.1f}% dari target"
            )
        
        with col2:
            st.metric(
                label="Protein",
                value=f"{total_nutrisi['protein']:.1f}g",
                delta=""
            )
        
        with col3:
            st.metric(
                label="Lemak",
                value=f"{total_nutrisi['lemak']:.1f}g",
                delta=""
            )
        
        with col4:
            st.metric(
                label="Karbohidrat",
                value=f"{total_nutrisi['karbohidrat']:.1f}g",
                delta=""
            )
        
        # Progress bar kalori
        st.subheader("🎯 Progress Kalori Harian")
        target_kalori = 2000
        persentase = min(100, (total_nutrisi['kalori'] / target_kalori) * 100)
        
        st.progress(persentase / 100)
        st.caption(f"{total_nutrisi['kalori']:.0f} / {target_kalori} kalori ({persentase:.1f}%)")
        
        # Visualisasi pie chart
        st.subheader("📈 Distribusi Makronutrien")
        
        if total_nutrisi['kalori'] > 0:
            # Hitung persentase kalori dari masing-masing makro
            kalori_protein = total_nutrisi['protein'] * 4
            kalori_lemak = total_nutrisi['lemak'] * 9
            kalori_karbo = total_nutrisi['karbohidrat'] * 4
            
            fig = px.pie(
                values=[kalori_protein, kalori_lemak, kalori_karbo],
                names=['Protein', 'Lemak', 'Karbohidrat'],
                color=['Protein', 'Lemak', 'Karbohidrat'],
                color_discrete_map={'Protein':'green', 'Lemak':'red', 'Karbohidrat':'blue'}
            )
            
            fig.update_traces(textposition='inside', textinfo='percent+label')
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.info("Belum ada data konsumsi hari ini")
        
        # Tabel makanan hari ini
        st.subheader("🍽️ Konsumsi Hari Ini")
        if data_konsumsi['konsumsi']:
            df = pd.DataFrame(data_konsumsi['konsumsi'])
            st.dataframe(df[['nama', 'kalori', 'protein', 'lemak', 'karbohidrat']])
        else:
            st.info("Belum ada makanan yang dicatat hari ini")
    
    else:
        st.info("Mulai dengan mencatat makanan pertama Anda!")
        st.button("📝 Input Makanan Pertama")

def show_input_makanan(user_id, tanggal_str):
    """Halaman Input Makanan"""
    st.title("📝 Input Makanan Harian")
    st.markdown("---")
    
    # Daftar makanan dari API
    semua_makanan = get_all_makanan()
    
    if not semua_makanan:
        st.error("Tidak dapat memuat daftar makanan. Pastikan API server berjalan.")
        return
    
    # Form input
    col1, col2 = st.columns(2)
    
    with col1:
        # Pilih makanan
        makanan_options = {f"{m['nama']} ({m['kalori']} kal)": m['id'] for m in semua_makanan}
        selected_food_name = st.selectbox(
            "Pilih Makanan",
            options=list(makanan_options.keys())
        )
        
        # Porsi
        porsi = st.slider("Porsi", min_value=0.5, max_value=3.0, value=1.0, step=0.5)
    
    with col2:
        # Tampilkan info nutrisi makanan terpilih
        if selected_food_name:
            makanan_id = makanan_options[selected_food_name]
            makanan_info = next((m for m in semua_makanan if m['id'] == makanan_id), None)
            
            if makanan_info:
                st.subheader("📋 Informasi Nutrisi")
                st.write(f"**Nama:** {makanan_info['nama']}")
                st.write(f"**Kalori:** {makanan_info['kalori']} per porsi")
                st.write(f"**Protein:** {makanan_info.get('protein', 0)}g")
                st.write(f"**Lemak:** {makanan_info.get('lemak', 0)}g")
                st.write(f"**Karbohidrat:** {makanan_info.get('karbohidrat', 0)}g")
                
                # Hitung untuk porsi yang dipilih
                kalori_total = makanan_info['kalori'] * porsi
                st.success(f"**Total kalori untuk {porsi} porsi:** {kalori_total:.1f}")
    
    # Tombol submit
    if st.button("➕ Tambahkan ke Konsumsi Harian", type="primary"):
        if selected_food_name:
            makanan_id = makanan_options[selected_food_name]
            
            # Kirim ke API
            with st.spinner("Menambahkan ke konsumsi..."):
                result = tambah_konsumsi(user_id, tanggal_str, makanan_id, porsi)
                
                if result.get('success'):
                    st.success("✅ Makanan berhasil ditambahkan!")
                    st.balloons()
                    st.rerun()
                else:
                    st.error(f"❌ Gagal: {result.get('message', 'Unknown error')}")
        else:
            st.warning("Silakan pilih makanan terlebih dahulu")
    
    # Daftar makanan yang sudah ditambahkan hari ini
    st.markdown("---")
    st.subheader("🍽️ Makanan yang Sudah Ditambahkan Hari Ini")
    
    data_konsumsi = get_konsumsi_harian(user_id, tanggal_str)
    if data_konsumsi and data_konsumsi['success'] and data_konsumsi['konsumsi']:
        df = pd.DataFrame(data_konsumsi['konsumsi'])
        st.dataframe(df[['nama', 'kalori', 'protein', 'lemak', 'karbohidrat']])
    else:
        st.info("Belum ada makanan yang ditambahkan hari ini")

def show_analisis(user_id, tanggal_str):
    """Halaman Analisis"""
    st.title("📊 Analisis Nutrisi Harian")
    st.markdown("---")
    
    # Ambil data analisis dari API
    with st.spinner("Mengambil data analisis..."):
        data_analisis = get_analisis(user_id, tanggal_str)
    
    if data_analisis and data_analisis['success']:
        analisis = data_analisis['analisis']
        
        # Status
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("📈 Status Harian")
            
            # Warna berdasarkan status
            status_color = {
                "Di bawah target": "blue",
                "Pada target": "green",
                "Melebihi target": "orange"
            }.get(analisis['status'], "gray")
            
            st.markdown(f"""
            <div style='padding: 20px; border-radius: 10px; background-color: {status_color}20; border-left: 5px solid {status_color}'>
                <h3 style='color: {status_color}; margin-top: 0;'>{analisis['status']}</h3>
                <p>{analisis['rekomendasi']}</p>
                <p><strong>Progress:</strong> {analisis['persentase']:.1f}% dari target</p>
            </div>
            """, unsafe_allow_html=True)
        
        with col2:
            st.subheader("🎯 Rekomendasi")
            st.info(data_analisis.get('rekomendasi_tambahan', 'Tidak ada rekomendasi tambahan'))
            
            if data_analisis.get('makanan_kalori_tertinggi'):
                makanan_tinggi = data_analisis['makanan_kalori_tertinggi']
                st.warning(f"**Makanan kalori tertinggi:** {makanan_tinggi['nama']} ({makanan_tinggi['kalori']} kalori)")
        
        # Detail nutrisi
        st.subheader("🔍 Detail Nutrisi")
        
        if analisis.get('detail'):
            detail = analisis['detail']
            
            # Bar chart untuk makronutrien
            fig = go.Figure(data=[
                go.Bar(
                    name='Jumlah (g)',
                    x=['Protein', 'Lemak', 'Karbohidrat'],
                    y=[detail['protein'], detail['lemak'], detail['karbohidrat']],
                    marker_color=['green', 'red', 'blue']
                )
            ])
            
            fig.update_layout(
                title='Makronutrien Harian',
                xaxis_title='Nutrisi',
                yaxis_title='Gram (g)'
            )
            
            st.plotly_chart(fig, use_container_width=True)
            
            # Tabel detail
            st.subheader("📋 Detail Numerik")
            detail_df = pd.DataFrame([detail])
            st.dataframe(detail_df)
    
    else:
        st.info("Belum ada data analisis. Tambahkan makanan terlebih dahulu.")

def show_database_makanan():
    """Halaman Database Makanan"""
    st.title("🍽️ Database Makanan")
    st.markdown("---")
    
    # Ambil data dari API
    semua_makanan = get_all_makanan()
    
    if semua_makanan:
        st.success(f"✅ Ditemukan {len(semua_makanan)} makanan dalam database")
        
        # Tampilkan sebagai tabel
        df = pd.DataFrame(semua_makanan)
        
        # Fitur pencarian
        search_term = st.text_input("🔍 Cari makanan:", "")
        
        if search_term:
            df = df[df['nama'].str.contains(search_term, case=False, na=False)]
            st.info(f"Ditemukan {len(df)} makanan dengan kata kunci '{search_term}'")
        
        # Tampilkan tabel
        st.dataframe(df)
        
        # Statistik
        st.subheader("📊 Statistik Database")
        col1, col2, col3 = st.columns(3)
        
        with col1:
            avg_calories = df['kalori'].mean()
            st.metric("Rata-rata Kalori", f"{avg_calories:.1f}")
        
        with col2:
            total_foods = len(df)
            st.metric("Total Makanan", total_foods)
        
        with col3:
            max_calories = df['kalori'].max()
            st.metric("Kalori Tertinggi", f"{max_calories:.0f}")
    
    else:
        st.error("Tidak dapat memuat database makanan")
        st.info("Pastikan API server berjalan di http://localhost:5000")

def show_profil():
    """Halaman Profil"""
    st.title("⚙️ Profil Pengguna")
    st.markdown("---")
    
    st.subheader("Informasi Akun")
    
    with st.form("profil_form"):
        nama = st.text_input("Nama Lengkap", "John Doe")
        usia = st.number_input("Usia", min_value=10, max_value=100, value=25)
        berat = st.number_input("Berat Badan (kg)", min_value=30.0, max_value=200.0, value=65.0, step=0.1)
        tinggi = st.number_input("Tinggi Badan (cm)", min_value=100.0, max_value=250.0, value=170.0, step=0.1)
        
        level_aktivitas = st.selectbox(
            "Level Aktivitas",
            ["Sedentary (jarang olahraga)", "Light (olahraga ringan 1-3x/minggu)", 
             "Moderate (olahraga 3-5x/minggu)", "Active (olahraga 6-7x/minggu)", 
             "Very Active (olahraga berat setiap hari)"]
        )
        
        submitted = st.form_submit_button("Simpan Profil")
        
        if submitted:
            st.success("✅ Profil berhasil disimpan!")
            
            # Hitung BMR dan target kalori
            bmr = (10 * berat) + (6.25 * tinggi) - (5 * usia) + 5
            
            # Faktor aktivitas
            faktor = {
                "Sedentary (jarang olahraga)": 1.2,
                "Light (olahraga ringan 1-3x/minggu)": 1.375,
                "Moderate (olahraga 3-5x/minggu)": 1.55,
                "Active (olahraga 6-7x/minggu)": 1.725,
                "Very Active (olahraga berat setiap hari)": 1.9
            }[level_aktivitas]
            
            target_kalori = bmr * faktor
            
            st.info(f"""
            **Hasil Perhitungan:**
            - BMR (Basal Metabolic Rate): **{bmr:.0f} kalori**
            - Target Kalori Harian: **{target_kalori:.0f} kalori**
            - Level Aktivitas: **{level_aktivitas}**
            """)

if __name__ == "__main__":
    main()