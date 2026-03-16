stok_toko = 10
total_belanja = 0

print("--- Selamat Datang di Toko Python ---")

while True:  # Perulangan terus menerus sampai di-break
    input_user = input("Masukkan jumlah barang (atau ketik 'selesai'/'batal'): ")

    # KONDISI 1: Keluar dari program secara normal
    if input_user.lower() == "selesai":
        print("Transaksi selesai. Terima kasih!")
        break

    # KONDISI 2: Pembatalan transaksi
    if input_user.lower() == "batal":
        print("Transaksi dibatalkan.")
        total_belanja = 0
        break

    # KONDISI 3: Validasi Input (Hanya angka)
    if not input_user.isdigit():
        print("Input salah! Harap masukkan angka atau ketik 'selesai'.")
        continue  # Kembali ke atas, minta input lagi

    jumlah = int(input_user)

    # KONDISI 4: Skip jika input tidak masuk akal (angka 0 atau negatif)
    if jumlah <= 0:
        print("Jumlah tidak valid. Silakan coba lagi.")
        continue  # Lewati proses penambahan, minta input lagi

    # KONDISI 5: Cek ketersediaan stok
    if jumlah > stok_toko:
        print(f"Maaf, stok tinggal {stok_toko}. Silakan masukkan jumlah lain.")
        continue

    # PROSES UTAMA (Hanya jalan jika semua 'continue' di atas tidak terpenuhi)
    stok_toko -= jumlah
    total_belanja += jumlah
    print(f"Berhasil ditambah! Sisa stok: {stok_toko}")

    # KONDISI 6: Berhenti otomatis jika stok habis
    if stok_toko == 0:
        print("Stok habis! Program ditutup otomatis.")
        break

print(f"Total barang yang dibeli: {total_belanja}")
