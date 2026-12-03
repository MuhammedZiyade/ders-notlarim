# # String (Metinsel İfade) Kısacası str
# isim = "Ali"
# soyisim = 'Yılmaz'
# mesaj = """
# Çok satırlı
# metin yazmak için kullanılır
# """

# # Özellikleri
# -Değiştirilemez    Başta Nasıl Tanımladıysınız Değiştiremezsiniz  

# a = "Veli"
# a[1] != "a"

# # -indekslenebilir
# a = "Veli"
# a[3] => "i" olarak görülür 

# -Dilimlenebilir

# -Birleştirilebilir

# "Murat" + "Genç"  => "MuratGenç" olarak yapılır 


# =========String İndeksleme=============
# "murat" => harflerin indekslemesi ve 0, 1, 2,3 ... olarak devam eder.
# m = 0 veya -5 (Eskilen Kelimeler ) olarak alınır   t = 4 veya -1 bir şeyin -1 sonuncusu olarak gösterilir.
# pyhtonda a = 1,2,3  a[-1] = 3 => python
#                     a[-1] = 2,3 =>R   Burda Bilmene gerek yok ama python ve başka dillerlerle arasındaki farklar vardır!

# metin = "Pyhton"  
# print(metin[0])
# print(metin[1])
# print(metin[-5])
# print(metin[-2])

# Eğer sadece "t"1 harf çıkarıyorsak İndeksleme 
# Eğer bir kelime grubu çıkarıyorsak "ton" Diliimleme


# =========String Metotlar=============

# Nesneden Sonra . varsa ya method () veya attribute olur
# Methodlar bir fonksiyon olduğundan parantez kullanır

# === Büyük/Küçük Harf Dönüşümleri ===

# .upper()      => Büyük harfe Çevir
# .lower()      => Küçük Harfe Çevir
# .title()      => Baş Harfler Büyük
# .capitalize() => İlk Harf Büyük
# .swapcase()   =>Büyük/Küçük Yer Değiştir 

# metin= "pYthOn ProGramalama"

# print(metin.lower()) 
# print(metin.title())
# print(metin.capitalize())
# print(metin.upper())
# print(metin.swapcase())


# === Boşluk Temizleme Metotları ===
# strip() => Baş ve Sondaki Boşlukları Temizler
# lstrip() => Soldaki Boşlukları Temizler
# rtrip() => Sağdaki Boşlukları Temizler

# x.srtip() = x.lsrtirp().rstrip()

# metin = "   Pyhton Programlama   "

# print(metin.rstrip())            #=>"Pyhton Programlama   "
# print(metin.lstrip())            #=>"   Pyhton Programlama"
# print(metin.strip())             #=>"Pyhton Programlama"
# print(metin.lstrip().rstrip())   #=>"Pyhton Programlama"
# print(metin[5])                  #Boşuklar İndeklenebilir


# metin = "**Python***"

# print(metin)
# print(metin.strip("*"))

# # === Arama ve Kontrol Metotları===
# find() => Alt Metin arar(İlk İndeks)           #int
# rfind() => Alt Metin arar (Son İndeks)         #int
# count() => Kaç Kez Geçtiğini Sayar             #int
# startswith() => Belirtilenle Başlıyor mu?      #bool
# endswith() =>Belirtilenle Bityor mu?           #bool

# metin = "Pyhton programlama dili"
# print(metin.find("java"))  #Eğer Yoksa -1 Olarak Gözükür
# print(metin.find("pro"))
# print(metin.count("a"))
# print(metin.startswith("Py"))  #True
# print(metin.endswith("li"))  

# print(metin.find("pro").title())   #ilk başta int obj yapar bundan dolayı title yapamazsın ama tersinden yapılır
# print(metin.title().find("pro"))



# # === Kontrol Metotları===

# isalpha() => Sadece Harf mi?
# isdigit() =>Sadece Rakam mı?
# isalnum() =>Harf veya Rakam mı?
# isspace() =>Sadece Boşluk mu?
# isupper() =>Tümü Büyük Harf mi
# islower() =>Tümü Küçük Harf mi?


# print("Pyhton".isalpha())
# print("Pyhton3".isdigit())
# print("Pyhton3".isalnum())





# # === Bölme ve Birleştirme  Metotları===

# split()      => Belirtilen ayraçla böler
# join()       => Listeyi birleştirir
# partition()  => Ayraçla 3 parçaya böler


# metin ="Elma, Armut, Muz"
# print(metin.split(", "))

# kelimeler=["Pyhton", "Programlama", "Dili"]

# cumle = " ".join(kelimeler)

# print(cumle)


# email = "kullanici@domain.com"
# kullanici , ayrac, domain = email.partition("@")    #parantez içinde yazılın @ onu ayrı olarak satır alıp cümlenin sağını ve solunu ayırır
# print(kullanici)
# print(ayrac)    
# print(domain)


# # === Değiştirme Metotları===
# replace()  => Alt metni değiştirir    #bunu b,lmek yeterli olur ama diğerleri de bilin dedi
# center()   => Ortalar
# ljust()    => Sola yaslar
# rjust()    => Sağa yaslar


# metin = "Python Programlama Dili"
# yeni = metin.replace("Python","Java")
# print(yeni)

# kelime = "Merhaba"

# print(kelime.center(15,"*"))
# print(kelime.ljust(15,"-"))
# print(kelime.rjust(15,"-"))



# =========String Dilimleme (Slicing)=============
# metin[başla:bitiş:adım]
#       start:stop :step
# Dilimlelme sonucunda String 

# metin = "Pyhton Programlama"
# #                         
# # print(metin[0:6])
# # print(metin[7:18])
# # print(metin[:6])
# # # print(metin[:6])=print(metin[0:6])
# # print(metin[::2])
# # print(metin[::-1])
# # print(metin[:-3])
# print(metin[-1:-4:-2])
# print(metin[19:14:-2])

# metin = "ey edip adanada pide ye"

# print(metin[::-1])


# # =========Metin Formatlama Yöntemleri=============
# isim = "Ali"
# yas  = 25

# # f string
# print(f"Ad: {isim}, Yaş: {yas}")

# # % yöntemi
# print("Ad: %s, Yaş: %d" %(isim,yas))

# # format

# print("Ad: {}, Yaş:  {}".format(isim, yas))
# print("Ad: {0}, Yaş:  {1}".format(isim, yas))
# print("Ad: {1}, Yaş:  {0}".format(isim, yas))
# print("Ad: {ad}, Yaş: {yas}".format(ad="Murat",yas = yas))



# ad = "Ali"
# yas = 25
# not_ort = 85.456

# print(f"""
# Ad: {ad}
# Yaş: {yas}
# Ortalama: {not_ort:.2f}
# Durum: {"Yetişkin"if yas >= 18 else "Çocuk"} """)




# =========Palindrome Kontrolü=============
# Tersten oknuşu aynı olan kelime, sayı veya metin

cumle = input("Bir Cümle Girinz:")
cumle2 = cumle.lower().replace(" ","")
if cumle2 == cumle2[::-1]:
    print("Palindromdur")
else:
    print("Palindrom Değil")
