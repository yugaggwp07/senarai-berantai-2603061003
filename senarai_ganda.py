class SimpulGanda:
    def __init__(self, data, sebelum=None, berikutnya=None):
        self.data = data
        self.sebelum = sebelum
        self.berikutnya = berikutnya


class SenaraiBerantaiGanda:
    def __init__(self):
        self.kepala = None
        self.ekor = None

    def sisip_awal(self, data):
        baru = SimpulGanda(data, sebelum=None, berikutnya=self.kepala)
        if self.kepala is not None:
            self.kepala.sebelum = baru
        else:
            self.ekor = baru
        self.kepala = baru

    def sisip_akhir(self, data):
        baru = SimpulGanda(data, sebelum=self.ekor, berikutnya=None)
        if self.ekor is not None:
            self.ekor.berikutnya = baru
        else:
            self.kepala = baru
        self.ekor = baru

    def __str__(self):
        bagian = []
        saat_ini = self.kepala
        while saat_ini is not None:
            bagian.append(str(saat_ini.data))
            saat_ini = saat_ini.berikutnya
        bagian.append("None")
        return " -> ".join(bagian)

    def tampil_mundur(self):
        bagian = []
        saat_ini = self.ekor
        while saat_ini is not None:
            bagian.append(str(saat_ini.data))
            saat_ini = saat_ini.sebelum
        bagian.append("None")
        return " -> ".join(bagian)
