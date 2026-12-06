import pandas as pd

class simpan:
    def __init__(self, NamaBarang, jumlah):
        self.NamaBarang = NamaBarang
        self.jumlah = jumlah

def cekStatus(jums):
    if jums <= 10:
        return 'Barang perlu beli'
    else:
        return 'Barang Masih Banyak'

barang = []
jumlah = []
status = []

while True:
    barang1 = input('NAMA: ')
    jums = int(input("jumlah: "))

    barang.append(barang1)
    jumlah.append(jums)
    status.append(cekStatus(jums))

    produk = simpan(barang1, jums)
    df = pd.DataFrame({'Barang': barang, 'Jumlah': jumlah, 'Status': status})

    print(produk.jum())
    print(df)
