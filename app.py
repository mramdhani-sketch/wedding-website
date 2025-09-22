# app.py

import sqlite3
from flask import Flask, render_template, request, redirect, url_for, g

app = Flask(__name__)
DATABASE = 'wedding.db'

# Fungsi untuk koneksi ke database
def get_db():
    db = getattr(g, '_database', None)
    if db is None:
        db = g._database = sqlite3.connect(DATABASE)
        db.row_factory = sqlite3.Row  # Ini agar kita bisa akses kolom via nama
    return db

# Fungsi untuk menutup koneksi database setelah request selesai
@app.teardown_appcontext
def close_connection(exception):
    db = getattr(g, '_database', None)
    if db is not None:
        db.close()

# Fungsi untuk inisialisasi database
def init_db():
    with app.app_context():
        db = get_db()
        with app.open_resource('schema.sql', mode='r') as f:
            db.cursor().executescript(f.read())
        db.commit()

# Route untuk halaman utama
@app.route('/')
def index():
    return render_template('index.html')

# Route untuk halaman daftar kado (Wedding Registry)
@app.route('/registry')
def registry():
    db = get_db()
    # Ambil semua data kado, diurutkan agar yang belum diklaim muncul di atas
    gifts = db.execute('SELECT * FROM gifts ORDER BY is_claimed ASC, name ASC').fetchall()
    return render_template('registry.html', gifts=gifts)

# Route untuk memproses klaim kado
@app.route('/claim/<int:gift_id>', methods=['POST'])
def claim_gift(gift_id):
    claimer_name = request.form['claimer_name']
    
    if not claimer_name:
        # Sederhananya, kita kembali jika nama kosong
        return redirect(url_for('registry'))

    db = get_db()
    # Update status kado menjadi sudah diklaim dan catat nama pengklaim
    db.execute(
        'UPDATE gifts SET is_claimed = 1, claimer_name = ? WHERE id = ? AND is_claimed = 0',
        (claimer_name, gift_id)
    )
    db.commit()
    
    return redirect(url_for('registry'))

# Perintah untuk inisialisasi database dari command line
@app.cli.command('init-db')
def init_db_command():
    """Membersihkan data yang ada dan membuat tabel baru."""
    init_db()
    print('Initialized the database.')

if __name__ == '__main__':
    app.run(debug=True)