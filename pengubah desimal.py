print('Pengubah desimal -> bin/oct/hes')

try:
    Angka = int(input('Angka: '))
except ValueError:
    print('ADA_KESALAHAN')
try:
    ubah = input('UBAH JADI: ').lower() 
except ValueError:
    print('masukkan INPUT yang benar')


def biner(Angka):
    print(bin(Angka))

def octal(Angka):
    print(oct(Angka))

def hexsadesimal(Angka):
     print(hex(Angka))

if ubah == 'bin':
    biner(Angka)
elif ubah == 'oct':
    octal(Angka)
elif ubah == 'hex':
    hexsadesimal(Angka)
else:
    print('INVALID')