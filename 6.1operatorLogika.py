lulus_ujian = True
absensi_bagus = False

# Harus keduanya True
siap_wisuda = lulus_ujian and absensi_bagus
print(siap_wisuda)  # Hasil: False

# Cukup salah satu True
siap_wisuda = lulus_ujian or absensi_bagus
print(siap_wisuda)  # Hasil: True

# Negasi
tidak_lulus_ujian = not lulus_ujian
print(tidak_lulus_ujian)  # Hasil: False
tidak_absensi_bagus = not absensi_bagus
print(tidak_absensi_bagus)  # Hasil: True
