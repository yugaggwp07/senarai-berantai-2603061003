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
    def sisip_akhir(self, data):
        baru = Simpul(data)
        if self.kepala is None:
            self.kepala = baru
        else:
            saat_ini = self.kepala
            while saat_ini.berikutnya is not None:
                saat_ini = saat_ini.berikutnya
            saat_ini.berikutnya = baru
        self._ukuran += 1

    def cari(self, nilai):
        saat_ini = self.kepala
        posisi = 0
        while saat_ini is not None:
            if saat_ini.data == nilai:
                return posisi
            saat_ini = saat_ini.berikutnya
            posisi += 1
        return -1

    def hapus(self, nilai):
        saat_ini = self.kepala
        sebelumnya = None
        while saat_ini is not None:
            if saat_ini.data == nilai:
                if sebelumnya is None:
                    self.kepala = saat_ini.berikutnya
                else:
                    sebelumnya.berikutnya = saat_ini.berikutnya
                self._ukuran -= 1
                return True
            sebelumnya = saat_ini
            saat_ini = saat_ini.berikutnya
        return False
