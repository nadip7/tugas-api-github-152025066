from flask import Flask, jsonify, request

app = Flask(__name__)

# Data awal mahasiswa disimpan dalam list Python (tanpa database)
mahasiswa = [
    {"id": 1, "nama": "Budi", "nim": "152024001", "jurusan": "Informatika"},
    {"id": 2, "nama": "Sari", "nim": "152024002", "jurusan": "Informatika"},
]

# 1. Endpoint GET: Menampilkan semua data mahasiswa
@app.route("/mahasiswa", methods=["GET"])
def semua_mahasiswa():
    return jsonify(mahasiswa), 200

# 2. Endpoint GET: Menampilkan satu data mahasiswa berdasarkan ID
@app.route("/mahasiswa/<int:id>", methods=["GET"])
def satu_mahasiswa(id):
    data = next((mhs for mhs in mahasiswa if mhs["id"] == id), None)
    if data is not None:
        return jsonify(data), 200
    return jsonify({"pesan": "Data mahasiswa tidak ditemukan"}), 404

# 3. Endpoint POST: Menambah data mahasiswa baru dari JSON body
@app.route("/mahasiswa", methods=["POST"])
def tambah_mahasiswa():
    data_baru = request.get_json()
    
    # Validasi: pastikan JSON dikirim dan nama serta nim tidak kosong
    if not data_baru or not data_baru.get("nama") or not data_baru.get("nim"):
        return jsonify({"pesan": "Nama dan NIM wajib diisi"}), 400
    
    # Membuat ID otomatis (ambil ID terbesar + 1, atau 1 jika list kosong)
    id_baru = max((mhs["id"] for mhs in mahasiswa), default=0) + 1
    
    mhs_baru = {
        "id": id_baru,
        "nama": data_baru["nama"],
        "nim": data_baru["nim"],
        "jurusan": data_baru.get("jurusan", "Informatika")
    }
    mahasiswa.append(mhs_baru)
    return jsonify(mhs_baru), 201

# 4. Endpoint PUT: Memperbarui data mahasiswa berdasarkan ID
@app.route("/mahasiswa/<int:id>", methods=["PUT"])
def ubah_mahasiswa(id):
    data = next((mhs for mhs in mahasiswa if mhs["id"] == id), None)
    if data is None:
        return jsonify({"pesan": "Data mahasiswa tidak ditemukan"}), 404
    
    data_update = request.get_json()
    if data_update:
        data["nama"] = data_update.get("nama", data["nama"])
        data["nim"] = data_update.get("nim", data["nim"])
        data["jurusan"] = data_update.get("jurusan", data["jurusan"])
        
    return jsonify(data), 200

# 5. Endpoint DELETE: Menghapus data mahasiswa berdasarkan ID
@app.route("/mahasiswa/<int:id>", methods=["DELETE"])
def hapus_mahasiswa(id):
    data = next((mhs for mhs in mahasiswa if mhs["id"] == id), None)
    if data is None:
        return jsonify({"pesan": "Data mahasiswa tidak ditemukan"}), 404
    
    mahasiswa.remove(data)
    return jsonify({"pesan": f"Data mahasiswa dengan id {id} berhasil dihapus"}), 200

if __name__ == "__main__":
    app.run(debug=True)