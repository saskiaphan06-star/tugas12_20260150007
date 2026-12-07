"""
Tugas Praktikum Week 12 - File I/O: Reading and Writing Text Files
Program CLI untuk menyimpan dan membaca data nilai mahasiswa (format CSV).
"""

NAMA_FILE = "data_nilai.txt"


def tambah_data():
    """Fitur 1: minta input lalu simpan ke file (mode append)."""
    print("\n=== TAMBAH DATA ===")
    nim = input("Masukkan NIM   : ").strip()
    nama = input("Masukkan Nama  : ").strip()

    try:
        nilai = float(input("Masukkan Nilai : ").strip())
    except ValueError:
        print("Error: Nilai harus berupa angka!")
        return

    with open(NAMA_FILE, "a") as file:
        file.write(f"{nim},{nama},{nilai}\n")

    print("Data berhasil disimpan.")


def lihat_data():
    """Fitur 2: baca file baris per baris, tampilkan tabel & rata-rata."""
    print("\n=== LIHAT DATA ===")

    try:
        with open(NAMA_FILE, "r") as file:
            total = 0
            jumlah = 0

            print("-" * 50)
            print(f"{'No':<4}{'NIM':<15}{'Nama':<20}{'Nilai':>8}")
            print("-" * 50)

            for baris in file:
                baris = baris.strip()
                if baris == "":
                    continue

                bagian = baris.split(",")
                nim = bagian[0]
                nama = bagian[1]
                nilai = float(bagian[2])

                jumlah += 1
                total += nilai
                print(f"{jumlah:<4}{nim:<15}{nama:<20}{nilai:>8.2f}")

            print("-" * 50)

            if jumlah == 0:
                print("File masih kosong, belum ada data.")
            else:
                print(f"Jumlah mahasiswa : {jumlah}")
                print(f"Rata-rata nilai  : {total / jumlah:.2f}")

    except FileNotFoundError:
        print("File data_nilai.txt belum ada. Tambahkan data terlebih dahulu.")


def main():
    """Menu utama."""
    while True:
        print("\n===== MENU DATA NILAI MAHASISWA =====")
        print("1. Tambah Data")
        print("2. Lihat Data")
        print("3. Keluar")
        pilihan = input("Pilih menu (1-3): ").strip()

        if pilihan == "1":
            tambah_data()
        elif pilihan == "2":
            lihat_data()
        elif pilihan == "3":
            print("Terima kasih, program selesai.")
            break
        else:
            print("Pilihan tidak valid, coba lagi.")


main()