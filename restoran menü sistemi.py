#menu1: makarna+kola
#menu2: pilav+ayran
#menu3: sufle+çay
#menu4: pizza+fanta
#menu5: köfte+patates

print("RESTORAN MENUSU")
menu1_ad= "makarna+kola"
menu1_fiyat= 180
menu2_ad= "pilav+ayran"
menu2_fiyat= 150
menu3_ad= "sufle+çay"
menu3_fiyat= 120
menu4_ad= "pizza+fanta"
menu4_fiyat= 250
menu5_ad= "köfte+patates"
menu5_fiyat= 200

secim= input("Bir menu secin:")

if secim== menu1_ad:
    fiyat= menu1_fiyat
elif secim== menu2_ad:
    fiyat= menu2_fiyat
elif secim== menu3_ad:
    fiyat= menu3_fiyat
elif secim== menu4_ad:
    fiyat=menu4_fiyat
elif secim== menu5_ad:
    fiyat= menu5_fiyat
else:
    print("Gecersiz secim yaptiniz!")
    fiyat=0

if fiyat!=0:
    ogrenci= input("Ogrenci misiniz?")

    if ogrenci=="evet":
        fiyat=fiyat*0.9

    print("Odeyeceginiz fiyat:" ,fiyat)
    

