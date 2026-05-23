from tanaman import TanamanDaun, TanamanBuah
from nutrisi import Nutrisi
from pompa import Pompa

print("===================================")
print(" SISTEM NUTRISI TANAMAN GREEN-TECH ")
print("===================================")

nama = input("Masukkan nama tanaman : ")

while True:
    print("\nJenis Tanaman")
    print("1. Tanaman Daun")
    print("2. Tanaman Buah")

    pilihan = input("Pilih jenis tanaman : ")
    while True:
        ppm = int(input("Masukkan target PPM : "))
        if ppm < 0:
            print("Nilai ppm tidak valid")
        else:
            break
       
     
    stok = int(input("Masukkan stok nutrisi (ml) : "))

    nutrisi = Nutrisi(stok)

    pompa = Pompa(50)


    if pilihan == "1":
        tanaman = TanamanDaun(nama,ppm)
        jenis = "Tanaman Daun"
        break
    elif pilihan == "2":
        tanaman = TanamanBuah(nama, ppm)
        jenis = "Tanaman Buah"
        break
    else:
        print("Pilihan tidak valid!")

kebutuhan = tanaman.hitung_nutrisi()

durasi = pompa.hitung_durasi(kebutuhan)

nutrisi.kurangi_stok(kebutuhan)

print("\n========= HASIL ==========")
print("Nama Tanaman       :", tanaman.get_nama) 
print("Jenis Tanaman      :", jenis)
print("Target PPM         :", tanaman.get_ppm)

print("Kebutuhan Nutrisi  :", kebutuhan, "ml")

print("Durasi Pompa       :", round(durasi, 2), "detik")

print("Sisa Stok Nutrisi  :", nutrisi.get_stok, "ml")