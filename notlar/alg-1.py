# def fonksyionun_adi():
#     #fonksiyonun gövesi
#     #yapılacak işlermler

# def merhaba ():
#     print("Merhaba Dünya! ")

# merhaba()


# def selamla ():
#     print("Hoş geldiniz!")
# selamla()

# def islemler():
#     print("1. İşlem")
#     print("2. İşlem")
#     print("3. İşlem")

# islemler()

# def fonksiyonlar(parametre1 , parametre2 ):
#     #parametrelerle işem yap
#     #yapılacak_işelemler



# def topla(a,b):
#     print(f"{a} + {b} = {a+b}")

# topla (2, 3)
# topla (7, 4)


#Selama Fonksiyonu Merhaba Sizin İsminiz Çıktısı fonk adı = selamla("Ali") Merhaba Ali ! eğer selamala("Ayşe") Merhaba Ayşe!



# def selamla(name):
#     print(f"Merhaba {name}!")
# selamla("Ali")
# selamla("Ayşe")




#daire'nin alanı
# def daire_alani(pi, r):
#     alan = pi*r**2
#     print(f"Dairenin Alanı: {alan:.2f} ")
# daire_alani(3.14, 2)
# daire_alani(3, 3)
# daire_alani(3.14, 4)
# daire_alani(3, 4)



# def fonskiyon_adi(parametreler):
    # işlemler
    # return sonuc
    

# def topla(a, b):
#     return a+b
#     print(a**3+ b**2)   #bundan öncesi return olduğu için bunu okumaz
# # return sayesinde fonksiyon çıktısını bir değişkene atıyabiliriz
# sonuc = topla (3, 5)

# print(sonuc)
# print(5*sonuc)


# def topla(a,b):
#     return (sonuc)
# sonuc = topla(3, 4)
# print(sonuc)



# bir sayının faktöryelini hesaplar

# def faktoriyel (n):
#     sonuc = 1
#     for i in range(1,n+1):
#         sonuc *=  i
#     return sonuc
# print(faktoriyel(6))
# print(faktoriyel(10))




# ÇOK YORUCU
# n = 5
# sonuc = 1
# for i in range(1,n+1):
#     sonuc *=  i

# print(sonuc)




# def dort_islem(x, y):
#     return ( x+y, x-y, x*y, x/y)

# dort_islem(4,5)


# def fonksiyon_adi(parametre1, parametre2 = varsayilan):
#     # işlemler
#     # yapılacak_işlemler


# def selamla(isim, mesaj = "Merhaba"):
#     print(f"{mesaj} {isim} !")

# selamla("Mehmet", "Nasılsın")

# # Yani biz herhangi bir şey yazmaz isek merhaba olarak algılanır ama ben başka bir şey yazarsam mesela nasılı yapsam nasılsın olarak algılanır

# selamla(mesaj = "Nasılısın", isim = "Ahmet")


# def dairenin_alani(r,pi = 3.14):
#     return pi*r**2
# print(dairenin_alani(7))
# print(dairenin_alani(7, 3.145))
    


# NOT: vasıyılan parametreye olanlara konumsal bir paramtredir ama varsıyalan değeri varsa anahtar kelime olur 


# fonskiyonun tanımladığı kısınlarda parametre olarak ancak çağırdığımızda onlara kelime args(Argüman) veya keywargs(Anahtar kelime argüman) anahtar argümanı olarak adlandırır.



# def ogrenci_bilgisi(ad, soyad, yas= 18, sinif = 1):
#     print(f"Adı: {ad}, Soyadı: {soyad}, Yaş: {yas}, Sınıf: {sinif} ")

# ogrenci_bilgisi("Ali", "Yılmaz")
# ogrenci_bilgisi("Ayşe", "Demir", 20, 3)
# ogrenci_bilgisi("Mehmet", "Kaya" , sinif = 2)
# ogrenci_bilgisi("Sezer", "Cik", sinif = 2, yas = 20)



# def carpma(a,b,c=2):
#     return(a*b*c)
# print(carpma(2,3))
# print(carpma(2,3,4))
# print(carpma(2,c = 5, b = 3))




# Bir fonksiyonun f(*x olarak yazılırsa bir *arg olmuş olur 


# def ortalama(*sayilar):
#     if len(sayilar) == 0:
#         return 0 
#     return sum(sayilar)/len(sayilar)

# print(ortalama(4,5,9))
# print(ortalama(2,3,4,5,8))
# print(ortalama(3))

# # *args ifadesi
# def birlestir(ayrac, *metinler):
#     return ayrac.join(metinler)
# print(birlestir("-","ali","veli","can"))



# 3, 4, 6, 5 bu sayıları çapıp ve k ile bölümünden kalanı hesapla

# def f(*sayilar, k = 1):
#     sonuc = 1
#     for s in sayilar:
#         sonuc *= s
#     return sonuc % k
# f(3,4,5, k = 7)

# lambda parametreler: ifade 


# def kare (x):
#     return x**2

# kare_lambda = lambda x : x**2
# print(kare(5))
# print(kare_lambda(5))


# x = 5
# if x == 5:
#     print(x)
# else:
#     print(x*2)

# print(x if x==5 else 2*x)


# Mutak Değer

# mutlak = lambda x : x if x >= 0 else -x
# print(mutlak(5))
# print(mutlak(-5))


# # Fonksiyonlar Uygula
# sayilar=[1,2,3,4,5]
# # kareler = list(map(lambda x: x**2 , sayilar))
# # print(kareler)


# # Dersimiz Değil Ama Örnek Olarak Yazıldı
# # import numpy as np
# # sayilar = np.array([1,2,3,4,5])
# # sayilar ** 2

# # Sayıları filtele


# cifler = list(filter(lambda x: x % 2 == 0, sayilar))
# print(cifler)


