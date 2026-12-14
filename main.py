from db_manager import ambil_data, simpen_data
from logika import (
    DAFTAR_STATUS,
    bikin_data,
    buang_data,
    cek_angka,
    edit_data,
    rekap_status,
)


def minta_status(boleh_skip=False):
    print("Pilih status: 1. Antri | 2. Proses | 3. Selesai")
    teks = "Pilih nomor status" + (" (Enter aja kalo skip): " if boleh_skip else ": ")
    pilih = input(teks).strip()
    if boleh_skip and pilih == "":
        return None
    if pilih in ["1", "2", "3"]:
        return DAFTAR_STATUS[int(pilih) - 1]
    return None if boleh_skip else "Antri"


def jalanin():
    data = ambil_data()

    while True:
        print("\n=== BANTUAN PANGAN (SDG 2) ===")
        print("1. Lihat semua data")
        print("2. Tambah data")
        print("3. Ubah data")
        print("4. Hapus data")
        print("5. Lihat rekap status")
        print("6. Simpen & Keluar")
        menu = input("Pilih menu (1-6): ").strip()

        if menu == "1":
            if not data:
                print("Masih kosong nih datanya.")
            for d in data:
                print(f"ID {d['id']} | {d['nama']} | {d['jenis_paket']} | {d['jumlah_paket']} paket | {d['status']}")

        elif menu == "2":
            nama = input("Nama penerima/posko: ")
            paket = input("Jenis paket: ")
            while True:
                ok, hasil = cek_angka(input("Jumlah paket: "))
                if ok:
                    jml = hasil
                    break
                print("Error:", hasil)
            status = minta_status()
            data, pesan = bikin_data(data, nama, paket, jml, status)
            simpen_data(data)
            print(pesan)

        elif menu == "3":
            id_teks = input("Masukin ID yang mau diubah: ").strip()
            if not id_teks.isdigit():
                print("ID harus pake angka.")
                continue
            nama = input("Nama baru (Enter kalo nggak diganti): ")
            paket = input("Paket baru (Enter kalo nggak diganti): ")
            jml_teks = input("Jumlah baru (Enter kalo nggak diganti): ").strip()
            jml = None
            if jml_teks != "":
                ok, hasil = cek_angka(jml_teks)
                if not ok:
                    print("Error:", hasil)
                    continue
                jml = hasil
            status = minta_status(boleh_skip=True)
            data, pesan = edit_data(data, int(id_teks), nama, paket, jml, status)
            simpen_data(data)
            print(pesan)

        elif menu == "4":
            id_teks = input("Masukin ID yang mau dihapus: ").strip()
            if not id_teks.isdigit():
                print("ID harus pake angka.")
                continue
            data, pesan = buang_data(data, int(id_teks))
            simpen_data(data)
            print(pesan)

        elif menu == "5":
            hasil_rekap = rekap_status(data)
            print("\n=== REKAP STATUS ===")
            for st, info in hasil_rekap.items():
                print(f"{st}: {info['jumlah_data']} data | {info['total_paket']} paket")

        elif menu == "6":
            simpen_data(data)
            print("Udah kesimpen!")
            break

        else:
            print("Masukin angka 1 sampe 6 !")


if __name__ == "__main__":
    jalanin()