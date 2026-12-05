def papan_game(papan):
    print("===============================")
    for i in range(3):
        print("|", papan[i*3], "|", papan[i*3+1], "|", papan[i*3+2], "|")
    print("===============================")

def cekpemenang(papan):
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
def main():
    papan = [" " for _ in range(9)]
    pemain1 = input("Masukkan nama pemain 1: ")
    pemain2 = input("Masukkan nama pemain 2: ")

    giliran = pemain1

    while True:
        papan_game(papan)
        try:
            jalan = int(input(f"Giliran {giliran}, masukkan posisi (1-9): ")) - 1
            if jalan < 0 or jalan > 8:
                print("Posisi tidak valid, silakan masukkan angka antara 1 hingga 9.")
                continue
        
        except ValueError:
            print("Input tidak valid, silakan masukkan angka antara 1 hingga 9.")
            continue

        if papan[jalan] == " ":
            papan[jalan] = "X" if giliran == pemain1 else "O"

            pemenang = cekpemenang(papan)

            if pemenang:
                papan_game(papan)
                nama_pemenang = pemain1 if pemenang == "X" else pemain2
                print(f"Selamat {nama_pemenang}, Anda menang!")
                break

            if " " not in papan:
                papan_game(papan)
                print("Permainan seri!")
                break

            giliran = pemain2 if giliran == pemain1 else pemain1

        else: print("Posisi sudah terisi, silakan tunggu nanti lagi.")
if __name__ == "__main__":
    main()