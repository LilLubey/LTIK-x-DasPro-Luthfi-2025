# Sistem login sederhana
username_benar = "JohnBattlefield"
password_benar = "CoDisDead"

percobaan = 0

while percobaan < 3:
    username = input("Masukkan username: ")
    password = input("Masukkan password: ")

    if username == username_benar and password == password_benar:
        print("Login berhasil!")
        break
    else:
        percobaan += 1
        print(f"Login gagal. Percobaan ke-{percobaan} dari 3")

if percobaan == 3:
    print("Akun diblokir! Terlalu banyak percobaan gagal.")
