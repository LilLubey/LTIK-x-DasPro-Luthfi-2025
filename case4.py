# Program menghitung total penjualan di tanggal ganjil dan genap

total_genap = 0
total_ganjil = 0
hari = 1  # sebagai penanda tanggal

while True:
    penjualan = int(input("Input penjualan : "))
    
    # Jika input negatif, berhenti
    if penjualan < 0:
        break
    
    # Cek apakah tanggalnya ganjil atau genap
    if hari % 2 == 0:
        total_genap += penjualan
    else:
        total_ganjil += penjualan
    
    hari += 1

print(f"\nTotal penjualan pada tanggal genap : {total_genap}")
print(f"Total penjualan pada tanggal ganjil : {total_ganjil}")
