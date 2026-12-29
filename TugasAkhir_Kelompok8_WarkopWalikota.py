# Tugas Akhir Kelompok 8 - Warkop Walikota

# Mata Kuliah: Algoritma dan Pemrograman
## Anggota dan Pembagian Tugas
# - Muhammad Faiz (266250126) - (Fungsi Menu & Validasi Stok) 
# - AIRIEL HENDRIYANSAH (266250124) - (Fungsi Validasi String Voucher) 
# - Madinah (266250125) - (Fungsi Diskon dan Biaya Harian)
# - Marsel (266250123) - (Fungsi Struk & File I/O)
# - Muhammad Fadhil A.R. Lembah (266250122) - (Fungsi Struk & File I/O)

nama_menu = ["Kopi Susu Gula Aren", "Es Teh Tarik", "Pisang Epe Cokelat Keju", "Jalangkote (isi 3)"]
kategori_menu = ["Minuman Dingin", "Minuman Dingin", "Makanan", "Makanan"]
harga_menu = [15000, 12000, 18000, 10000]
stok_menu = [10, 8, 5, 12]

file_awal = open("laporan_warkop_walikota.txt", "a")
file_awal.close()

#Anggota 1-Faiz (Fungsi Menu & Validasi Stok) 

def Faiz_proses_pesanan():
    pesanan = [0, 0, 0, 0]
    subtotal = 0
    jumlah_minuman = 0

    while True:
        print("\n=== MENU WARKOP WALIKOTA ===")
        for i in range(4):
            print(i + 1, ".", nama_menu[i], "-", kategori_menu[i], "- Rp", harga_menu[i], "- Stok:", stok_menu[i])
        print("0. Selesai Pesan")

        kode = int(input("Pilih kode menu: "))

        if kode == 0:
            break
        elif kode >= 1 and kode <= 4:
            index = kode - 1
            jumlah = int(input("Jumlah porsi: "))
        if jumlah <= 0:
                print("Jumlah harus lebih dari 0!")
        elif jumlah > stok_menu[index]:
                print("Stok tidak cukup! Sisa stok:", stok_menu[index])
        else:
                stok_menu[index] = stok_menu[index] - jumlah
                pesanan[index] = pesanan[index] + jumlah
                subtotal = subtotal + harga_menu[index] * jumlah

        if kategori_menu[index] == "Minuman Dingin":
                    jumlah_minuman = jumlah_minuman + jumlah

                print("Berhasil beli", nama_menu[index], "x", jumlah)
                print("Sisa stok sekarang:", stok_menu[index])
        else:
            print("Kode menu tidak valid!")

    return pesanan, subtotal, jumlah_minuman

#Anggota 2-Madinah (Fungsi Diskon & Biaya Varian)

def Madinah_hitung_diskon_biaya(subtotal, jumlah_minuman):
    diskon = 0

    if subtotal > 0 and subtotal % 10000 == 0:
        diskon = 10000

    biaya_kemasan = jumlah_minuman * 1000
    return diskon, biaya_kemasan

#Anggota 3-Airiel (Fungsi Validasi String Voucher)

def Airiel_cek_voucher(kode_voucher):
    if len(kode_voucher) != 8:
        return False

    empat_terakhir = kode_voucher[4:8]

    if empat_terakhir.isdigit() == False:
        return False

    total_digit = int(kode_voucher[4]) + int(kode_voucher[5]) + int(kode_voucher[6]) + int(kode_voucher[7])

    if total_digit % 2 == 0:
        return True
    else:
        return False

#Anggota 4-Marsel & Fadhil (Fungsi Struk & File I/O)

def Marsel_laporan_harian(nama, pesanan, subtotal, diskon, potongan_voucher, biaya_kemasan, total_bayar):
    print("\n===== STRUK WARKOP WALIKOTA =====")
    print("Pelanggan:", nama)

    for i in range(4):
        if pesanan[i] > 0:
            print(nama_menu[i], "x", pesanan[i], "= Rp", harga_menu[i] * pesanan[i])

    print("Subtotal: Rp", subtotal)
    print("Diskon: Rp", diskon)
    print("Potongan Voucher: Rp", potongan_voucher)
    print("Biaya Kemasan: Rp", biaya_kemasan)
    print("TOTAL BAYAR: Rp", total_bayar)

    file = open("laporan_warkop_walikota.txt", "a")
    file.write(nama + "|" + str(total_bayar) + "\n")
    file.close()
    
def Fadhil_tutup_kasir():
    total_pendapatan = 0

    file = open("laporan_warkop_walikota.txt", "r")
    isi_file = file.readlines()
    file.close()

    print("\n===== TUTUP KASIR =====")

    for baris in isi_file:
        bagian = baris.strip().split("|")
        if len(bagian) == 2 and bagian[1].isdigit():
            print("Pelanggan:", bagian[0], "- Total: Rp", bagian[1])
            total_pendapatan = total_pendapatan + int(bagian[1])

    print("Total Pendapatan Harian: Rp", total_pendapatan)

    file = open("laporan_warkop_walikota.txt", "w")
    file.close()
    print("History Penjualan.")

while True:
    print("\n=== KASIR WARKOP WALIKOTA KELOMPOK 8 ===")
    print("1. Pelanggan Baru")
    print("2. TUTUP KASIR")

    pilihan = input("Pilih menu: ")

    if pilihan == "1":
        nama_pelanggan = input("Nama pelanggan: ")
        pesanan, subtotal, jumlah_minuman = Faiz_proses_pesanan()

        if subtotal == 0:
            print("Tidak ada pesanan.")
        else:
            diskon, biaya_kemasan = Madinah_hitung_diskon_biaya(subtotal, jumlah_minuman)
            kode_voucher = input("Kode voucher: ")
            potongan_voucher = 0

            if kode_voucher != "":
                if Airiel_cek_voucher(kode_voucher) == True:
                    potongan_voucher = 5000
                    print("Voucher valid!")
                else:
                    print("Voucher tidak valid!")

            total_bayar = subtotal - diskon - potongan_voucher + biaya_kemasan

            if total_bayar < 0:
                total_bayar = 0

            Marsel_laporan_harian(nama_pelanggan, pesanan, subtotal, diskon, potongan_voucher, biaya_kemasan, total_bayar)

    elif pilihan == "2":
        Fadhil_tutup_kasir()
        break
    else:
        print("Pilihan tidak valid!")
