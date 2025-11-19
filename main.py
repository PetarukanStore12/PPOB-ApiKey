# main.py

import os
import sys
import json
import hashlib # Digunakan untuk membuat 'sign' otentikasi Digiflazz
# import requests # <- Tetap diperlukan, akan diinstal di Termux/PC

# --- Bagian A: Membaca File .env dan Membuat Sign ---
try:
    with open(".env", "r") as file:
        lines = file.readlines()
    
    # Inisialisasi variabel
    ppob_key = None
    df_user = None

    # Cari dan ambil nilai key dan username dari file .env
    for line in lines:
        if line.startswith("PPOB_API_KEY="):
            ppob_key = line.strip().split("=")[1]
        if line.startswith("DIGIFLAZZ_USERNAME="):
            df_user = line.strip().split("=")[1]

except FileNotFoundError:
    print("❌ ERROR: File .env tidak ditemukan!")
    sys.exit(1)

# Cek apakah semua kunci sudah terisi
if not ppob_key or not df_user:
    print("❌ ERROR: API Key atau Username Digiflazz belum diatur di file .env!")
    sys.exit(1)

# 1. Buat 'sign' (Tanda Tangan)
# Digiflazz: MD5(username + key + kode_endpoint)
# Untuk cek saldo, kode_endpoint adalah 'depo'
key_to_hash = f"{df_user}{ppob_key}depo"
df_sign = hashlib.md5(key_to_hash.encode('utf-8')).hexdigest()

print("✅ Konfigurasi Digiflazz siap.")
print(f"Username: {df_user}")
print(f"Sign MD5 (Cek Saldo): {df_sign}")
print("---")
# --- Akhir Bagian A ---


# --- Bagian B: Fungsi Utama untuk Cek Saldo ---

def cek_saldo_digiflazz(api_url, key, username, sign):
    
    # 2. Tentukan Detail Permintaan (Payload/Data yang Dikirim)
    # Ini adalah data yang diminta oleh endpoint cek saldo Digiflazz
    payload = {
        "cmd": "deposit",
        "username": username,
        "sign": sign 
    }

    # 3. Header standar untuk mengirim data JSON
    headers = {
        "Content-Type": "application/json"
    }

    print(f"Mengirim permintaan ke: {api_url}")
    
    # --- Kode yang Membutuhkan 'requests' Library ---
    try:
        # PENTING: Jika requests belum diinstal, kode di bawah ini TIDAK akan berjalan
        # response = requests.post(api_url, headers=headers, json=payload)
        # response.raise_for_status() # Cek jika ada error HTTP
        # return response.json()
        
        # SIMULASI HASIL (Karena Anda belum menginstal requests):
        print("⏳ Mengirim permintaan ke server Digiflazz (Simulasi)...")
        return {
            "data": {
                "deposit": 1250000,
                "username": username
            }
        }
        
    except Exception as e:
        print(f"❌ GAGAL: Terjadi error saat menghubungi API. Detail: {e}")
        print("💡 Pastikan Anda telah menginstal 'requests' library.")
        return None

# --- Bagian C: Eksekusi Program ---

# Ganti dengan URL ENDPOINT CEK SALDO Digiflazz
URL_CEK_SALDO = "https://api.digiflazz.com/v1/cek-saldo"

hasil = cek_saldo_digiflazz(
    api_url=URL_CEK_SALDO,
    key=ppob_key,
    username=df_user,
    sign=df_sign
)

if hasil and hasil.get('data'):
    deposit = hasil['data'].get('deposit')
    print("\n✅ Balasan berhasil diterima (Simulasi).")
    print(f"💰 Saldo Digiflazz Anda: Rp {deposit:,}".replace(",", "."))
# --- Akhir Program ---

