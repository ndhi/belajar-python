nama = input("Nama: ")
gapok = float(input("Masukkan gaji pokok: "))
bonus = float(input("Masukkan bonus: "))

total_gaji = float(gapok + bonus)

print("===== SLIP GAJI =====")
print(f"Nama        : {nama}")
print(f"Gaji Pokok  : Rp {gapok:,.2f}")
print(f"Bonus       : Rp {bonus:,.2f}")
print(f"Total Gaji  : Rp {total_gaji:,.2f}")
# keterangan
# tanda , untuk memisahkan ribuan dengan tanda koma
# tanda . -> mulai format desimal
# tanda .2f -> untuk menampilkan 2 angka di belakang koma
# tanda f -> float
