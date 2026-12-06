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

if __name__ == "__main__":
    app.run(debug=True)