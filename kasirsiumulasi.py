while True:
    total=float(input("masukan total belanja anda:"))

    if total > 400000 :
        print ("gratis ongkir 100%")
    elif total > 250000 :
        print ("potongan ongkir 75%")
    elif total > 150000 :
        print ("potongan ongkir 50%")
    else :
        print ("tidak dapat potongan ongkir")
    
    diskon=0 
    member=input(f"apakah ini member(y/n) :")
    if member == 'y':
        print ("anda dapat diskon 10%")
        diskon += 0.10
    elif member == 'n':
        print ("anda tiodak dapat diskon")

    hari=input("hari apa sekarang:")
    if hari == "sabtu" :
        print ("anda dapat diskon")
        diskon += 0.03
    else :
        ("tidak dapat diskon")
    
    print("="*50)    
    potongan_harga= total * diskon
    harga_akhir = total - potongan_harga
    print(f"Total Potongan Rp:{potongan_harga:,.0f}")
    print(f"Total yang harus dibayar RP:{harga_akhir:,.0f}")
    print("="*50)


    ulang= input (f"mengulang kembali? (y/n):")
    if ulang != 'y':
        break
    print("="*50)

