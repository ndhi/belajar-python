class Pegawai:
    def __init__(self, name):
        self.name = name

    def sapa(self, lastName):
        print(f"Halo {self.name} , {lastName}")


p1 = Pegawai("Gandhi")
p1.sapa("sty")
