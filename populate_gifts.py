# populate_gifts.py

import sqlite3

DATABASE = 'wedding.db'

# Daftar kado yang ingin dimasukkan
initial_gifts = [
    ('Set Panci Anti Lengket', 'Set panci serbaguna untuk memasak sehari-hari.', 'https://via.placeholder.com/150/FFC0CB/000000?Text=Panci+Set'),
    ('Blender Multifungsi', 'Untuk membuat jus, smoothie, dan bumbu masakan.', 'https://via.placeholder.com/150/ADD8E6/000000?Text=Blender'),
    ('Sprei Katun Jepang', 'Ukuran Queen (160x200), motif minimalis.', 'https://via.placeholder.com/150/90EE90/000000?Text=Sprei'),
    ('Teko Listrik', 'Kapasitas 1.7L untuk memanaskan air dengan cepat.', 'https://via.placeholder.com/150/FFFF00/000000?Text=Teko+Listrik'),
    ('Set Handuk Mandi', '2 buah handuk mandi bahan katun bambu.', 'https://via.placeholder.com/150/D3D3D3/000000?Text=Handuk'),
    ('Microwave Digital', 'Kapasitas 20L untuk memanaskan makanan.', 'https://via.placeholder.com/150/FFA500/000000?Text=Microwave')
]

conn = sqlite3.connect(DATABASE)
cursor = conn.cursor()

# Hapus data lama jika ada
cursor.execute("DELETE FROM gifts")

# Masukkan data baru
cursor.executemany("INSERT INTO gifts (name, description, image_url) VALUES (?, ?, ?)", initial_gifts)

conn.commit()
conn.close()

print(f"Berhasil menambahkan {len(initial_gifts)} item kado ke database.")