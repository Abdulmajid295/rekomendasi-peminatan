# data.py

specializations = {
    "P1": "Kecerdasan Buatan",
    "P2": "Rekayasa Perangkat Lunak",
    "P3": "Jaringan Komputer",
    "P4": "Data Science",
    "P5": "Sistem Informasi",
    "P6": "Cyber Security",
    "P7": "Game Development"
}

criteria = {
    "C1": "Minat Pemrograman",
    "C2": "Minat Analisis Data",
    "C3": "Minat Jaringan",
    "C4": "Nilai Algoritma",
    "C5": "Nilai Basis Data",
    "C6": "Minat Keamanan Sistem",
    "C7": "Minat Desain & Game",
    "C8": "Minat Keamanan Jaringan",
    "C9": "Minat UI/UX",
    "C10": "Minat Cyber Security"
}

rules = {
    "P1": ["C1", "C4"],
    "P2": ["C1", "C5"],
    "P3": ["C3"],
    "P4": ["C2", "C5"],
    "P5": ["C5"],
    "P6": ["C3", "C6"],
    "P7": ["C1", "C7"],
    "P8": ["C6", "C7"],
    "P9": ["C9", "C10"]
}

# Bobot setiap kriteria
weights = {
    "C1": 3,
    "C2": 3,
    "C3": 2,
    "C4": 4,
    "C5": 3
}

descriptions = {
    "P1": "Fokus pada machine learning dan kecerdasan buatan.",
    "P2": "Fokus pada pengembangan software dan aplikasi.",
    "P3": "Fokus pada jaringan komputer dan infrastruktur.",
    "P4": "Fokus pada analisis data dan data science.",
    "P5": "Fokus pada sistem informasi dan manajemen data.",
    "P6": "Fokus pada keamanan sistem dan cyber security.",
    "P7": "Fokus pada pengembangan game dan interaksi visual."
}