from senarai import SenaraiBerantai

s = SenaraiBerantai()
print("1 kosong       :", s.hapus(5), s.size(), "| harapan: False 0")

s.sisip_awal(7)
print("2 satu elemen  :", s.hapus(7), s.size(), "| harapan: True 0")

for x in [3, 2, 1]:
    s.sisip_awal(x)
print("3 hapus kepala :", s.hapus(1), s, "| harapan: True 2 → 3 → None")
print("4 hapus akhir  :", s.hapus(3), s, "| harapan: True 2 → None")
print("5 tidak ada    :", s.hapus(99), s.size(), "| harapan: False 1")
