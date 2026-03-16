class Pegawai:
    def __init__(self, nama):
        self.nama = nama

    def sapa(self):
        print(f"Halo {self.nama}")


p1 = Pegawai("Gandhi")
p1.sapa()
