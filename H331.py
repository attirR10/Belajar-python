import csv as c
from datetime import datetime

files = input('NAMA FILE: ') + '.csv'
Nama = input('TABEL: ')
while True:
    try:
        angka1 = int(input('Angka 1: '))
    except ValueError:
        print('ANGKA 1 HARUS ANGKA')
    try:
        angka2 = int(input('Angka 2: '))
    except ValueError:
        print('ANGKA 2 HARUS ANGKA')

    ops = input('A.TAMBAH \nB.KURANG \nC.KALI \nD.BAGI')

    def jum(angka1, angka2, ops):
        if ops == 'A' or ops == 'A.TAMBAH':
            return angka1 + angka2
        elif ops == 'B' or ops == 'B.KURANG':
            return angka1 - angka2
        elif ops == 'C' or ops == 'C.KALI':
            return angka1 * angka2
        elif ops == 'D' or ops == 'D.BAGI':
            if ZeroDivisionError:
                return 'TIDAK BISA DIBAGI NOL'
            else:
                return angka1 / angka2
        else:
            return 'INPUT SALAH'

    hasil = jum(angka1, angka2, ops)

    #untuk mencetak waktu dan tanggal
    tanggal = datetime.now().strftime("%Y-%m-%d %H:%M")

    #untuk membuat file dan menulis files
    with open(files, 'a', newline="") as file:
        writer = c.writer(file)
        writer.writerow([tanggal, hasil])