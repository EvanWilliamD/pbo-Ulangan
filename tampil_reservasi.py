import csv
import os
from models import Reservasi

def muat_data():
    daftar_reservasi = []

    if not os.path.exists("reservasi.csv"):
        print("File reservasi.csv tidak ditemukan.")
        return daftar_reservasi

    with open("reservasi.csv", newline="", encoding="utf-8") as file:
        reader = csv.reader(file)
        next(reader, None)  # Lewati header

        for row in reader:
            if len(row) >= 4:
                reservasi = Reservasi(
                    Nama=row[0],
                    Nomor_Booking=row[1],
                    Tipe_Lapangan=row[2],
                    Durasi=row[3]
                )
                daftar_reservasi.append(reservasi)

    return daftar_reservasi

def tampilkan_reservasi():
    daftar_reservasi = muat_data()

    if not daftar_reservasi:
        print("Tidak ada data reservasi.")
        return

    print("\n=== DAFTAR RESERVASI LAPANGAN ===\n")
    print(f"{'Nama':25}{'Nomor Booking':20}{'Tipe Lapangan':20}{'Durasi (Jam)':15}")
    print("-" * 80)

    for reservasi in daftar_reservasi:
        print(
            f"{reservasi.nama:25}"
            f"{reservasi.nomor_booking:20}"
            f"{reservasi.tipe_lapangan:20}"
            f"{reservasi.durasi}"
        )

    print("-" * 80)
    print(f"Total Reservasi: {len(daftar_reservasi)}")

def main():
    while True:
        print("\n=== MENU ===")
        print("1. Tampilkan Reservasi")
        print("2. Refresh Data")
        print("0. Keluar")

        pilihan = input("Pilih: ")

        if pilihan == "1":
            tampilkan_reservasi()
        elif pilihan == "2":
            print("Data dimuat ulang...")
            tampilkan_reservasi()
        elif pilihan == "0":
            print("Program selesai.")
            break
        else:
            print("Pilihan tidak valid.")

if __name__ == "__main__":
    main()