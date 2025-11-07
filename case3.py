# Input bilangan dan berhenti jika 3x berturut-turut tidak lebih besar dari sebelumnya
count_turun = 0
total = 0

# Minta input pertama dulu di luar loop
prev = int(input("Masukkan bilangan pertama: "))
total += prev

while True:
    bil = int(input("Masukkan bilangan: "))

    if bil <= prev:
        count_turun += 1
    else:
        count_turun = 0

    if count_turun == 3:
        print("Program berhenti! 3x berturut-turut tidak lebih besar dari sebelumnya.")
        break

    total += bil
    prev = bil  # perbarui nilai sebelumnya

print(f"Jumlah bilangan yang valid: {total}")
