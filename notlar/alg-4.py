# Tuple(Demet)
# Değiştirelemezler(immutable)
sayilar = (1,2,3,4,5)
isimler = ("Ali","Ayşe","Mehmet")
karisik = (1,"Ali",3.14,True)
tek_elemali = (5,) #Virgül Zorunludur! Ek elamanlı olmasına rağmen
bos_tuple = ()

# Özellikleri
# # Değiştirilemez
# Sıralıdır(index)
# Farklı veri tipleri içerebilir
# Listeden daha az bellek kulllanır
# Sözlük anahtrı olarak kullnılabilir ()

#======= Tuple İşlemleri =======
tuple1= (1,2,3)
tuple2= (4,5,6)
# Eleman erişimi
print(tuple1[0]) 
print(tuple1[1])
print(tuple1[-1]) 
print(tuple1[1:3])

# Birleştirme
tuple3 = tuple1 + tuple2
print(tuple3)

# Tekrarlama
tuple4 = tuple1 * 3
print(tuple4)

# Eleman Kontolü
print(len(tuple4))
  
# Eleman kontrolü
print(2 in tuple1)
print(5 in tuple1)


sonuc = 5,3
print(type(sonuc))

# Pakettin Çıkarma (umpacking)
x, y, z = tuple1 #(x,y,z) = x, y, z
# Tamamne Açma Zorunluluğu var dır
print(x,y,z)


# Değiştirilemezdir!
# tuple1[0] = 10
# tuple' object does not support item assignment Hatası Çıkar

# Tek verinin tuple olarak tanımlanması
a = (9)
print(a)


# Tuple Metotları
# count() => Eleman Sayısını Verir (1,2,2).count(2) = 2
# index() => Elemanın indeksini verir (1,2).index(2) = 1


print("==================================")

tuple1 = (1,2,3,2,4,2,5)
# count
print(tuple1.count(2))
print(tuple1.count(6))

# index
print(tuple1.index(3))
print(tuple1.index(2))



# Uygulama   zip komutu
t1 = (1,2,3)
t2 = (4,5,6)

toplam = []
for a,b in zip(t1,t2):
    toplam.append(a+b)
print(tuple(toplam))

                 
print(tuple(a+b for a,b in zip(t1,t2)))



# Set (Küme)
# Tanım: Benzersiz elemanlardan oluşan, sırasız veri yapısıdır.
# Sıra Önemsiz
# Benzersiz Elemanlar Topluluğu

# Set oluşturma
sayilar = {1,2,3,4,5}
isimler = {"Ali","Ayeş","Mehmet"}

# Tekrar Eden elemanları otomatik silinir
set1 = {1,2,2,3,3,3}
print(set1)


bos_set= set()

# Özellikler
# Benzersiz elemanlar (tekrar yok)
# Sırasız(index yok)
# Değiştirilebilir(mutable)
# matematiksek küme işlemleri A={1,3,4}
                            # B={3,4,7}



# Uyulamalar
set1 = {1,2,3,4,5}
set2 = {4,5,6,7,8}

set1.add(6)
print(set1)

# Eleman Silme
set1.remove(6)
print(set1)

# Burda Hata Verir
# set1.remove(6)
# print(set1)

# Hata veremeden elemana silme
set1.discard(10)
print(set1)

# set1.pop() Kümelerde Sıralamaw Olmadığından her hangi biri siliyor
set1.pop()
print(set1)

print("================Birleşim===================")
# Birleişm
print(set1.union(set2))
print(set1 | set2)

print("================Kesişim===================")
print(set1.intersection(set2))
print(set1 & set2)

# fark
print("================Fark===================")
print(set1.difference(set2))
print(set1-set2)

# simetrik fark
print("================Simetrik Farkı===================")
print(set1.symmetric_difference(set2))
print(set1 ^ set2)


print("================Uygulamalar===================")
# Örnek
liste = [1,2,2,3,3,3,4,4,4,4]
print(len(set(liste)))

# tekrar edilen sayılar
gorulen = set()
tekrar = set()

for eleman in liste:
    if eleman in gorulen:
        tekrar.add(eleman)
    else:
        gorulen.add(eleman)

print(tekrar)

# Dictionary (Sözlük)
# (Anahtar-Değer) çiflerinden oluşan veri yapısıdır.
#  key    -value
# Örnek

ogrenci = {
    "ad":"Ali",
    "Soyad":"Yılmaz",
    "yas":25,
    "notlar":[85,90,78]
}

bos={}
bos2 = dict()


print("=========Uygulamalar=========")

ogrenci = {
    "ad":"Ali",
    "Soyad":"Yılmaz",
    "yas":25,
}

# ELeman Erişimi
print(ogrenci["ad"])
print(ogrenci.get("yas"))
# print(ogrenci.get["sinif"]) Hata 
print(ogrenci.get("sinif","Böyle bir öğrenci bilgisi yoktur"))

# Eleman Ekleme veya Güncelleme
ogrenci["sehir"] = "istanbul"
print(ogrenci)

ogrenci["yas"] = 26
print(ogrenci)

# # Eleman Silme
# del ogrenci["sehir"]
# print(ogrenci)

# ogrenci.pop("yas")
# print(ogrenci)


# print("ad" in ogrenci)
# print("sinif" in ogrenci)


print(ogrenci.values())

print(ogrenci.items())

# Dicrionary Dögünleri
ogrenciler = {
    "Ali":85,
    "Ayşe":92,
    "Mehmet":78,
    "Zeynep":95
}



# Anahtarlar üzerinden döngü ile değerleri çıkarmak
for isim in ogrenciler:
    print(f"{isim}: {ogrenciler[isim]}")


print("=================== veya ==================")
# anahtar-değer çiftleri üzerinden 

for isim, puan in ogrenciler.items():
    print(f"{isim}:{puan}")

toplam = 0
for puan in ogrenciler.values():
     toplam =toplam + puan
ort = toplam / len(ogrenciler.values())
print(ort)

sorted(ogrenciler)


# En yüksek puan 
en_yuksek = max(ogrenciler,key=ogrenciler.get)
print(en_yuksek,":",ogrenciler[en_yuksek])


# Dictionary Comprehension (Sözlük Kavrama)

sozluk= {"ali":25,"ayşe":30,"mehmet":20}

buyuk = {isim.title(): yas for isim, yas in sozluk.items()}
print(buyuk)


buyukyas = {isim.title(): yas for isim, yas in sozluk.items() if yas >25}
print(buyukyas)



# ↑  BUNUN GİBİ BİR SORU GELEBİLİR AMAN DİKKAT NELER GELİR NELER GELMEZ BİLEMEZSİN

print("__________________________________")
#iki listeden dict oluşturmak
isimler = ["Ali","Ayşe","Mehmet"]
yaslar = [25,30,20]

veri = {isim : yas for isim, yas in zip(isimler, yaslar)}
print(veri)
