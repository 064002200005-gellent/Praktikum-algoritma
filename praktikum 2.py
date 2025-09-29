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