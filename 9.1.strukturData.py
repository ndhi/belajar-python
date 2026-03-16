# List
buah = ["apel", "mangga", "jeruk"]
print(buah[0])  # Output: apel

# Method untuk menambah item ke list
buah.append("pisang")  # Menambahkan "pisang" ke akhir list
print(buah)  # Output: ['apel', 'mangga', 'jeruk', 'pisang']

# menghapus item dari list
buah.remove("mangga")  # Menghapus "mangga" dari list
print(buah)  # Output: ['apel', 'jeruk', 'pisang']

# Tuple tidak bisa diubah setelah dibuat
koordinat = (10, 20)
print(koordinat[0])  # Output: 10

# Set tidak memiliki urutan dan tidak bisa memiliki duplikat
angka = {1, 2, 3, 4, 5}
print(angka)  # Output: {1, 2, 3, 4, 5}
angka.add(6)  # Menambahkan angka 6 ke set
print(angka)  # Output: {1, 2, 3, 4, 5, 6}
angka.add(3)  # Menambahkan angka 3 lagi (tidak akan ditambahkan karena sudah ada)
print(angka)  # Output: {1, 2, 3, 4, 5, 6}
for i in angka:
    print(i)  # Output: 1 2 3 4 5 6 (urutan tidak pasti)


# Dictionary menyimpan pasangan key-value
pegawai = {"nama": "Budi", "umur": 20, "jurusan": "Informatika"}
print(pegawai["nama"])  # Output: Budi
pegawai["umur"] = 21  # Mengubah umur pegawai
print(pegawai)  # Output: {'nama': 'Budi', 'umur': 21, 'jurusan': 'Informatika'}
