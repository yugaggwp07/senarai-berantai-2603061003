class Simpul:
    def __init__(self, data, berikutnya=None):
        self.data = data
        self.berikutnya = berikutnya


class SenaraiBerantai:
    def __init__(self):
        self.kepala = None
        self._ukuran = 0

    def is_empty(self):
        return self.kepala is None

    def size(self):
        return self._ukuran

    def sisip_awal(self, data):
        self.kepala = Simpul(data, self.kepala)
        self._ukuran += 1

    def __str__(self):
        bagian = []
        saat_ini = self.kepala
        while saat_ini is not None:
            bagian.append(str(saat_ini.data))
            saat_ini = saat_ini.berikutnya
        bagian.append("None")
        return " -> ".join(bagian)
