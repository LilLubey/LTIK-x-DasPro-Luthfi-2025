# Input bilangan sampai bilangan negatif, lalu jumlahkan
total = 0

while True:
    bil = int(input("Masukkan bilangan (negatif untuk berhenti): "))
    if bil < 0:
        break
    total += bil

print(f"Jumlah semua bilangan positif: {total}")
