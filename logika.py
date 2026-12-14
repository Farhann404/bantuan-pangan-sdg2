DAFTAR_STATUS = ["Antri", "Proses", "Selesai"]


def cek_angka(teks):
    try:
        jml = int(teks)
        if jml > 0:
            return True, jml
        return False, "Angkanya harus lebih dari 0 !"
    except ValueError:
        return False, "Harus pake angka bulat, jangan huruf !"


def bikin_data(data, nama, paket, jml, status):
    if not nama.strip() or not paket.strip():
        return data, "Nama sama jenis paket jangan dikosongin !"

    id_baru = max([item["id"] for item in data], default=0) + 1
    data.append({
        "id": id_baru,
        "nama": nama.strip(),
        "jenis_paket": paket.strip(),
        "jumlah_paket": jml,
        "status": status,
    })
    return data, "Data udah masuk!"


def edit_data(data, id_dicari, nama_baru, paket_baru, jml_baru, status_baru):
    for item in data:
        if item["id"] == id_dicari:
            if nama_baru.strip():
                item["nama"] = nama_baru.strip()
            if paket_baru.strip():
                item["jenis_paket"] = paket_baru.strip()
            if jml_baru is not None:
                item["jumlah_paket"] = jml_baru
            if status_baru:
                item["status"] = status_baru
            return data, "Data udah di-update!"
    return data, "ID-nya nggak ketemu?"


def buang_data(data, id_dicari):
    for item in data:
        if item["id"] == id_dicari:
            data.remove(item)
            return data, "Data udah dihapus!"
    return data, "ID-nya nggak ketemu?"


def rekap_status(data):
    hasil = {
        "Antri": {"jumlah_data": 0, "total_paket": 0},
        "Proses": {"jumlah_data": 0, "total_paket": 0},
        "Selesai": {"jumlah_data": 0, "total_paket": 0},
    }
    for item in data:
        st = item["status"]
        if st in hasil:
            hasil[st]["jumlah_data"] += 1
            hasil[st]["total_paket"] += item["jumlah_paket"]
    return hasil