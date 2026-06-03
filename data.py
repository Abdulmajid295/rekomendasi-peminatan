# data.py

# 1. Kriteria Sistem
criteria = {
    "C1": "Minat Pemrograman",
    "C2": "Minat Analisis Data",
    "C3": "Minat Jaringan",
    "C4": "Nilai Algoritma",
    "C5": "Nilai Basis Data",
    "C6": "Minat Keamanan Sistem",   # Baru untuk Cyber Security
    "C7": "Minat Desain & Game",      # Baru untuk Game Development
    "C8": "Minat Keamanan Jaringan",
    "C9": "Minat UI/UX",
    "C10": "Minat Cyber Security"
}

# 2. Aturan / Rules Rekomendasi (Ditambahkan P6 dan P7)
rules = {
    "P1": ["C1", "C4"],
    "P2": ["C1", "C5"],
    "P3": ["C3"],
    "P4": ["C2", "C5"],
    "P5": ["C5"],
    "P6": ["C3", "C6"],  # Rule Cyber Security
    "P7": ["C1", "C7"]   # Rule Game Development
}

# 3. Bobot Setiap Kriteria (Wajib diisi C1-C10 agar tidak KeyError)
weights = {
    "C1": 3, "C2": 3, "C3": 2, "C4": 4, "C5": 3,
    "C6": 4, "C7": 4, "C8": 3, "C9": 3, "C10": 4
}

# 4. Informasi Peminatan Terpusat (Tugas 1)
specialization_info = {
    "P1": {
        "name": "Kecerdasan Buatan",
        "description": "Bidang yang mempelajari machine learning, neural network, dan data mining."
    },
    "P2": {
        "name": "Rekayasa Perangkat Lunak",
        "description": "Bidang yang fokus pada pengembangan dan manajemen perangkat lunak."
    },
    "P3": {
        "name": "Jaringan Komputer",
        "description": "Bidang yang mempelajari jaringan komputer, keamanan jaringan, dan administrasi server."
    },
    "P4": {
        "name": "Data Science",
        "description": "Bidang yang fokus pada analisis data dan pengolahan big data."
    },
    "P5": {
        "name": "Sistem Informasi",
        "description": "Bidang yang mengintegrasikan teknologi informasi dengan kebutuhan bisnis."
    },
    "P6": {
        "name": "Cyber Security",
        "description": "Bidang yang fokus pada keamanan sistem siber, enkripsi data, dan mitigasi ancaman digital."
    },
    "P7": {
        "name": "Game Development",
        "description": "Bidang yang fokus pada perancangan mekanika game, desain grafis interaktif, dan pemrograman engine game."
    }
}

# Helper otomatis untuk kompatibilitas ke fungsi lain
specializations = {k: v["name"] for k, v in specialization_info.items()}
descriptions = {k: v["description"] for k, v in specialization_info.items()}