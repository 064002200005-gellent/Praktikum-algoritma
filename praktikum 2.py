
#ELEMEN KOMPETENSI I
print("""
 @@@@@   @@@@@@  @       @       @@@@@@  @   @  @@@@@@@
 @       @       @       @       @       @@  @     @
 @       @       @       @       @       @ @ @     @
 @  @@@  @@@@@   @       @       @@@@@   @  @@     @
 @   @   @       @       @       @       @   @     @
 @   @   @       @       @       @       @   @     @
 @@@@@   @@@@@@  @@@@@@  @@@@@@  @@@@@@  @   @     @
""")
s = input("Masukkan sebuah string dengan 4 karakter : ")
hasil = ""
for ch in s:
    kode = ord(ch)           #
    kode_besar = kode - 32  
    huruf_besar = chr(kode_besar)
    hasil += huruf_besar
print("Hasil kapitalisasi string tersebut adalah", hasil)


#ELEMEN KOMPETENSI I
print("""
 @@@@@   @@@@@@  @       @       @@@@@@  @   @  @@@@@@@
 @       @       @       @       @       @@  @     @
 @       @       @       @       @       @ @ @     @
 @  @@@  @@@@@   @       @       @@@@@   @  @@     @
 @   @   @       @       @       @       @   @     @
 @   @   @       @       @       @       @   @     @
 @@@@@   @@@@@@  @@@@@@  @@@@@@  @@@@@@  @   @     @
""")
s1 = input("Masukkan string pertama : ")
s2 = input("Masukkan string kedua   : ")
s3 = input("Masukkan string ketiga  : ")
hasil = s1 + " " + s2 + " " + s3
print("Hasil penggabungan tiga string tersebut adalah", hasil)



#EELEMEN KOMPETENSI III
print("""
 @@@@@   @@@@@@  @       @       @@@@@@  @   @  @@@@@@@
 @       @       @       @       @       @@  @     @
 @       @       @       @       @       @ @ @     @
 @  @@@  @@@@@   @       @       @@@@@   @  @@     @
 @   @   @       @       @       @       @   @     @
 @   @   @       @       @       @       @   @     @
 @@@@@   @@@@@@  @@@@@@  @@@@@@  @@@@@@  @   @     @
""")

kalimat = input("Masukkan sebuah kalimat : ")
karakter = input("Karakter yang ingin dihitung jumlahnya : ")

def hitung_karakter(teks, huruf):
    return teks.count(huruf)

jumlah = hitung_karakter(kalimat, karakter)
print(f"Jumlah karakter {karakter} dalam kalimat tersebut ada {jumlah}")