nilai = int(input("Masukkan nilai: "))
kurang_mampu = input("Apakah ekonomi kurang mampu? (ya/tidak): ").lower()

if nilai >= 90:
    print("A")
elif nilai >= 80:
    print("B")
elif nilai >= 70:
    print("C")
else:
    print("Tidak Lulus")


# IF LUAR: Cek nilai akademik dulu
if nilai >= 80:
    print("Secara akademik Anda memenuhi syarat.")

    # NESTED IF: Cek kondisi ekonomi di dalam kondisi akademik
    if kurang_mampu == "ya":
        print("Selamat! Anda mendapatkan Beasiswa Penuh.")
    else:
        print("Anda mendapatkan Beasiswa Prestasi (Potongan 50%).")

# ELSE LUAR: Jika nilai tidak cukup
else:
    print("Maaf, nilai Anda belum cukup untuk program beasiswa.")
