while True:
    total=int(input("masukan total belanja:"))
    
    ongkir_dasar=20000
    potongan_ongkir=0
    if total > 400000 :
        print ("gratis ongkir 100%")
        potongan_ongkir=1.0*ongkir_dasar
    elif total > 250000 :
        print ("ongkir 75%")
        potongan_ongkir=0.75*ongkir_dasar
    elif total > 150000 :
        print ("ongkir 50%")
        potongan_ongkir=0.50*ongkir_dasar
    else:
        ("tidak dapat diskon ongkir")
    ongkir_akhir = ongkir_dasar-potongan_ongkir
    
    diskon=0
    if total > 300000 :
        print ("diskon 10%")
        diskon += 0.10
    elif total > 200000 :
        print ("diskon 7%")
        diskon += 0.07
    elif total > 100000 :
        print ("diskon 5%")
        diskon += 0.05
    else:
        print("tidak dapat diskon")
        
    member=input(f"apakah ini member (y/n):")
    if member == 'y' :
        print ("anda member minimarket mendapat diskon tambahan 5%")
        diskon += 0.05
    else :
        print ("tidak dapat diskon member")
    
    hari=input("hari apa sekarang?:")
    if hari == 'sabtu':
        print("diskon tambahan hari sabtu 3%")
        diskon += 0.03
    else:
        print ("tidak dapat diskon tambahan")
    
    diskon_final=min(diskon,0.15)
    
    if diskon > 0.15 :
        print (f"kamu mendapat diskon {diskon*100:,.0f}% karna minimarket ini memiliki maksimal diskon 15%")
    
    potongan_harga= total * diskon_final
    harga = (total - potongan_harga) + ongkir_akhir
    
    print ("="*50)
    print(f"total belanja RP:{total:,.0f}")
    print (f"potongan harga RP:{potongan_harga:,.0f}({diskon_final:,.0f}%)")
    print (f"biaya ongkir RP: {ongkir_akhir:,.0f}")
    print("="*50)
    print (f"total harga RP:{harga:,.0f}")
    print ("="*50)
    
    ulang=input(f"ulang penghitungan barang?(y/n):")
    if ulang != 'y':
        break