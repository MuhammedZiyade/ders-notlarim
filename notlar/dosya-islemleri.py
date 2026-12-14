#Dosya Kavramı
# dosya = open(dosya_adi , mod, encoding="utf-8") => Söz Dizimi
import os
os.getcwd()
os.chdir("C:/Users/Win10Pro/Desktop/10-HAFAT-DERSİ")
os.chdir(r"C:/Users/Win10Pro/Desktop/10-HAFAT-DERSİ")

dosya = open("veri.txt","r", encoding="utf-8")

print("======= Dosya Kapama ======")

dosya = open("veri.txt","r",encoding="utf-8")
#İşemler ...
dosya.close() #Güvenli Değil , yani hataları için



# Önerilen Yöntem Dosayayı Kapatmak İçin
with open("veri.txt", "r" , encoding="utf-8") as dosya:
    icerik = dosya.read()

dosya = open("veri2.txt","r",encoding="utf-8")
print(dosya.read())
dosya.close()

dosya = open("veri2.txt","w",encoding="utf-8")
print(dosya.write("Pyhton"))
dosya.close()

dosya = open("veri2.txt","r",encoding="utf-8")
print(dosya.read())
dosya.close()

# print("======= Dosya Okuma ======")
# with open("kisiler.txt","r",encoding="utf-8") as dosya:
#     icerik=dosya.read()
#     print(icerik)
#     # satır satır okuma
#     dosya.seek(0)
#     for satir in dosya:
#         print(satir.strip())

print("======= Dosya Yazma ======")
with open("notlar.txt","r",encoding="utf-8") as dosya:
    icerik=dosya.read()
    print(icerik)
    


print("======= Dosya Yazma ======")
with open("cikti.txt","w",encoding="utf-8") as dosya:
    dosya.write("Merhaba Dünya\n")
    dosya.write("Python Programlama\n")

with open("cikti.txt","a",encoding="utf-8")  as dosya: #apped
    dosya.write("Yeni Satır Eklendi") 

liste= ["Elma\n","Armut\n","Muz\n"]
with open("meyveler.txt","w",encoding="utf-8" ) as dosya:
    dosya.writelines(liste)



with open ("kullanici.txt","w",encoding="utf-8") as dosya:
    isim = input("Adınızı Giriniz: ")
    yas= input("Yaşınızı Giriniz: ")
    dosya.write(f"Ad: {isim}\n")
    dosya.write(f"Yaş: {yas}\n")
    



ogrenciler = [
    ["Ali","25","İstanbul"],
    ["Ayşe","30","Ankara"],
    ["Mehmet","20","İzmir"],
    ["Muhammed","18","Mersin"]
]

with open("ogrenciler.txt","w",encoding="utf-8") as dosya:
    for ogrenci in ogrenciler:
        dosya.write(",".join(ogrenci) + "\n")


with open ("ogrenciler.txt","r",encoding="utf-8") as dosya:
    for satir in dosya:
        veri = satir.strip().split(",")
        print(f"Ad: {veri[0]}, Yaş: {veri[1]}, Şehir:{veri[2]}")

import csv

veriler = [
    ["Ad", "Yaş", "Şehir"],
    ["Ali","25","İstanbul"],
    ["Ayşe","30","Ankara"],
    ["Mehmet","20","İzmir"],
    ["Muhammed","18","Mersin"]
]

with open("kisiler.csv", "w" ,encoding="utf-8", newline="") as dosya:
    yazici = csv.writer(dosya) 
    yazici.writerows(veriler)

print("=========0==========")
with open("kisiler.csv", "r" ,encoding="utf-8")  as dosya:
    okuyucu = csv.reader(dosya)
    # for satir in okuyucu:
    #     print(satir)
    # print(okuyucu) Bu sadece Bellekteki Konumu Gösterir


# JSON Dosyaları İle Çalışma (Çok kullanılan çok dosylar değil ondan biz kendim Göreceğiz Ama sorumluyuz sınavdan )

# Uygulamalar Ödev 