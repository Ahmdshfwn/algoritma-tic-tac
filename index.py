def papan_game(papan): # Fungsi ini untuk memperlihatkan sebuah PAPAN GAME NYA 
    print("===============================")
    for i in range(3):
        print("|", papan[i*3], "|", papan[i*3+1], "|", papan[i*3+2], "|")
    print("===============================")


def cekpemenang(papan): # Validasi untuk pemenang nya
    for i in range(3):
        if papan[i*3] == papan[i*3+1] == papan[i*3+2] and papan[i*3] != " ":
            return papan[i*3]
        
    for i in range(3):
        if papan[i] == papan[i+3] == papan[i+6] and papan[i] != " ":
            return papan[i]
        if papan[0] == papan[4] == papan[8] and papan[0] != " ":
            return papan[0]
        if papan[2] == papan[4] == papan[6] and papan[2] != " ":
            return papan[2]
    return None


def main(): # Logika GAME nya
    papan = [" " for _ in range(9)]
    pemain1 = input("Masukkan nama pemain 1: ") # Input nama pemain 1
    pemain2 = input("Masukkan nama pemain 2: ") # Input nama pemain 2

    giliran = pemain1 #pemain 1 jalan pertama.

    while True:
        papan_game(papan) # jalan kan game
        try: # pilihan untuk memilih posisi yang mau di isi
            jalan = int(input(f"Giliran {giliran}, masukkan posisi (1-9): ")) - 1 
            if jalan < 0 or jalan > 8: # hanya pilihan angka 1-9 jika lebih maka error.
                print("Posisi tidak valid, silakan masukkan angka antara 1 hingga 9.")
                continue
        
        except ValueError: # Jika error ototmatis akan memanggil "ValueError"
            print("Input tidak valid, silakan masukkan angka antara 1 hingga 9.")
            continue

        if papan[jalan] == " ": #Pemain 1 itu adalah huruf  "X" sedangkan Pemain 2 huruf "O"
            papan[jalan] = "X" if giliran == pemain1 else "O"

            pemenang = cekpemenang(papan) # memanggil Fungsi untuk mengecek siapa yang memenangkan permainan?

            if pemenang: 
                papan_game(papan)
                nama_pemenang = pemain1 if pemenang == "X" else pemain2 # menampilkan pemenang
                print(f"Selamat {nama_pemenang}, Anda menang!")
                break

            if " " not in papan:
                papan_game(papan)
                print("Permainan seri!") # Jika permainan sengit, maka akan menampil kan hasil seri.
                break

            giliran = pemain2 if giliran == pemain1 else pemain1 

        else: print("Posisi sudah terisi, silakan tunggu nanti lagi.") # Posisi yang mau di isi, ternyata sudah di isi oleh pemain lawan.
if __name__ == "__main__":
    main() # memanggil kembali fungsi utama Logika GAME nya.