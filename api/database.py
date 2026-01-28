"""
Simulasi database dalam memori menggunakan list dan dictionary
"""

# LIST makanan contoh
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

# Dictionary untuk menyimpan data
users_db = {}
konsumsi_db = {}
makanan_db = {item["id"]: item for item in MAKANAN_DATABASE}


def get_all_makanan():
    """Mengembalikan semua makanan dari database"""
    return list(makanan_db.values())


def get_makanan_by_id(makanan_id):
    """Mengambil makanan berdasarkan ID"""
    return makanan_db.get(makanan_id)


def search_makanan(keyword):
    """OPERASI STRING: Pencarian makanan"""
    hasil = []
    keyword = keyword.lower()
    
    for makanan in makanan_db.values():
        if keyword in makanan["nama"].lower():
            hasil.append(makanan)
    
    return hasil


def add_konsumsi(user_id, tanggal, makanan_id, porsi=1):
    """Menambahkan konsumsi makanan"""
    if user_id not in konsumsi_db:
        konsumsi_db[user_id] = {}
    
    if tanggal not in konsumsi_db[user_id]:
        konsumsi_db[user_id][tanggal] = []
    
    makanan = get_makanan_by_id(makanan_id)
    if makanan:
        # Adjust nutrisi berdasarkan porsi
        makanan_copy = makanan.copy()
        for key in ['kalori', 'protein', 'lemak', 'karbohidrat']:
            if key in makanan_copy:
                makanan_copy[key] *= porsi
        
        konsumsi_db[user_id][tanggal].append(makanan_copy)
        return True
    
    return False


def get_konsumsi_harian(user_id, tanggal):
    """Mengambil konsumsi harian"""
    return konsumsi_db.get(user_id, {}).get(tanggal, [])


def create_user(user_data):
    """Membuat user baru"""
    user_id = user_data["id"]
    users_db[user_id] = user_data
    return user_id