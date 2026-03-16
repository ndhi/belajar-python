try:
    angka = int(input("Masukkan angka: "))
except ValueError:
    print("Harus angka!")
finally:
    print("Selesai")
