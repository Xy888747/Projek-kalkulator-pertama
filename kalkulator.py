# print('~~~~~SELAMAT DATANG DI KALKULATOR~~~~~')
# print('<<<<<PILILAH MENU DIBAWAH INI>>>>>')


# print('1. PENJUMLAHAN(+)')
# print('2. PENGURANGAN(-)')
# print('3. PERKALIAN(*)')
# print('4. PEMBAGIAN(\)')
# print('5. MODULUS(%)')


# inputuser= int(input('pilihah nomor dari menu (cth : 1)'))
# angkapertama= int(input('Masukkan angka pertama : '))
# angkakedua= int(input('Masukkan angka kedua : '))


def kalkulator():
    print('~~~~~SELAMAT DATANG DI KALKULATOR~~~~~')
    print('<<<<<PILILAH MENU DIBAWAH INI>>>>>')


    print('1. PENJUMLAHAN(+)')
    print('2. PENGURANGAN(-)')
    print('3. PERKALIAN(*)')
    print('4. PEMBAGIAN(\)')
    print('5. MODULUS(%)')

    print('<<<<<<<<<<>>>>>>>>>>')
    inputuser= int(input('Pililah nomor dari menu (1-5): '))
    angkapertama= int(input('Masukkan angka pertama: '))
    angkakedua= int(input('Masukkan angka kedua: '))


    if inputuser == 1: 
        print(f'Hasil Penjumlahan = {angkapertama + angkakedua}')
    elif inputuser == 2:
        print(f'Hasil Pengurangan = {angkapertama-angkakedua}')
    elif inputuser == 3:
        print(f'Hasil Perkalian = {angkapertama*angkakedua}')
    elif inputuser == 4:
        print(f'Hasil Pembagian = {angkapertama/angkakedua}')
    elif inputuser == 5:
        print(f'Hasil Modulus = {angkapertama%angkakedua}')
    else:
        print('Menu yg kamu masukkan salah!!')
kalkulator()