import requests

BASE_URL = "http://127.0.0.1:5000/mahasiswa"

# 1. Fungsi untuk melihat semua data mahasiswa (GET)
def ambil_semua():
    try:
        respons = requests.get(BASE_URL, timeout=10)
        if respons.status_code == 200:
            data = respons.json()
            print("\n=== DAFTAR MAHASISWA ===")
            if not data:
                print("Belum ada data mahasiswa.")
            for mhs in data:
                print(f"ID: {mhs['id']} | Nama: {mhs['nama']} | NIM: {mhs['nim']} | Jurusan: {mhs['jurusan']}")
        else:
            print(f"Gagal mengambil data. Status code: {respons.status_code}")
    except requests.exceptions.RequestException as e:
        print(f"Error: Gagal terhubung ke server API. Pastikan app.py sudah berjalan.\nDetail: {e}")

# 2. Fungsi untuk mencari satu mahasiswa berdasarkan ID (GET)
def ambil_satu(id_mhs):
    try:
        respons = requests.get(f"{BASE_URL}/{id_mhs}", timeout=10)
        if respons.status_code == 200:
            mhs = respons.json()
            print("\n=== DETAIL MAHASISWA ===")
            print(f"ID      : {mhs['id']}")
            print(f"Nama    : {mhs['nama']}")
            print(f"NIM     : {mhs['nim']}")
            print(f"Jurusan : {mhs['jurusan']}")
        elif respons.status_code == 404:
            print("\nData mahasiswa tidak ditemukan.")
        else:
            print(f"Terjadi kesalahan. Status code: {respons.status_code}")
    except requests.exceptions.RequestException as e:
        print(f"Error: Gagal terhubung ke server API. Pastikan app.py sudah berjalan.\nDetail: {e}")

# 3. Fungsi untuk menambah data mahasiswa baru (POST)
def tambah_mahasiswa():
    print("\n=== TAMBAH MAHASISWA ===")
    nama = input("Masukkan Nama    : ")
    nim = input("Masukkan NIM     : ")
    jurusan = input("Masukkan Jurusan : ")

    payload = {
        "nama": nama,
        "nim": nim,
        "jurusan": jurusan if jurusan.strip() else "Informatika"
    }

    try:
        respons = requests.post(BASE_URL, json=payload, timeout=10)
        if respons.status_code == 201:
            mhs = respons.json()
            print(f"\nBerhasil menambahkan mahasiswa: {mhs['nama']} (ID: {mhs['id']})")
        elif respons.status_code == 400:
            pesan = respons.json().get("pesan", "Input tidak valid")
            print(f"\nGagal menambah data: {pesan}")
        else:
            print(f"Terjadi kesalahan. Status code: {respons.status_code}")
    except requests.exceptions.RequestException as e:
        print(f"Error: Gagal terhubung ke server API. Pastikan app.py sudah berjalan.\nDetail: {e}")

# 4. Fungsi untuk menghapus data mahasiswa berdasarkan ID (DELETE)
def hapus_mahasiswa(id_mhs):
    try:
        respons = requests.delete(f"{BASE_URL}/{id_mhs}", timeout=10)
        if respons.status_code == 200:
            pesan = respons.json().get("pesan", "Data berhasil dihapus")
            print(f"\n{pesan}")
        elif respons.status_code == 404:
            print("\nData mahasiswa tidak ditemukan.")
        else:
            print(f"Terjadi kesalahan. Status code: {respons.status_code}")
    except requests.exceptions.RequestException as e:
        print(f"Error: Gagal terhubung ke server API. Pastikan app.py sudah berjalan.\nDetail: {e}")

def main():
    while True:
        print("\n==============================")
        print("   MENU CLIENT API MAHASISWA  ")
        print("==============================")
        print("1. Lihat semua mahasiswa (GET)")
        print("2. Cari mahasiswa berdasarkan id (GET)")
        print("3. Tambah mahasiswa (POST)")
        print("4. Hapus mahasiswa (DELETE)")
        print("5. Keluar")
        
        pilihan = input("Pilih menu (1-5): ")

        if pilihan == "1":
            ambil_semua()
        elif pilihan == "2":
            id_input = input("Masukkan ID mahasiswa: ")
            ambil_satu(id_input)
        elif pilihan == "3":
            tambah_mahasiswa()
        elif pilihan == "4":
            id_input = input("Masukkan ID mahasiswa yang akan dihapus: ")
            hapus_mahasiswa(id_input)
        elif pilihan == "5":
            print("Keluar dari program.")
            break
        else:
            print("Pilihan tidak valid, silakan masukkan angka 1-5.")

if __name__ == "__main__":
    main()