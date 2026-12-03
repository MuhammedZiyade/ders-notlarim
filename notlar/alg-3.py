# # liste = [10,20,30,40]
# # # print(liste[0])
# # # print(liste[2])
# # # print(liste[1])
# # # print(liste[-3])
# # # print(liste[-1])

# # # # 1.Doğrudan Yöntem
# # # sayilar = [1,2,3,4,5]
# # # print(sayilar)

# # # # 2.list()
# # # karakterler = list("Pyhton")
# # # print(karakterler)

# # # #3.range()
# # # numbers=list(range(5))
# # # print(numbers)

# # # # örnek
# # # csayilar = list(range(0,11,2))
# # #                     #start, stop, step
# # # print(csayilar)

# # # #4.Boş liste
# # # bos1 = []
# # # print(bos1)
# # # bos2 = list()
# # # print(bos2)

# # #liste Elemanlarına Erişim
# # meyve = ["elma", "armut", "muz" ,"portakal"]

# # #indeksleme
# # print(meyve[1])

# # #dilimleme (slicing)
# # print(meyve[0:2])

# # print(meyve[2:])

# # print(meyve[::-1])

# # # Listler Değişitirilebilirdir. (mutable)
# # meyve[1] = "Kivi"
# # print(meyve)


# # # liste işelmleri
# # liste1 = [1,2,3]
# # liste2 = list(range(4,7))


# # # Birleştirme
# # birlesik = liste1 + liste2
# # print(birlesik)


# # #Tekrarlama
# # tekrar = liste1 * 4
# # print(tekrar)


# # #Sonuna elemena eklemek

# # liste1.append(4) 

# # print(liste1)


# # # Uzunluk
# # print(len(liste1))

# # #eleman kontrolü
# # print(3 in liste1)
# # print(not(5 in  liste1))

# # # liste Metotları
# # # ===== Ekleme Metotları =====
# # .append => Sona eleman ekler [1]=>[1,2]
# # .insert => Belirtilen indekse ekler [1,3]=>insert(1,2)=>[1,2,3]
# # # extend() => başka listeyi ekler [1] => extend([2,3])=>[1,2,3]


# # sayilar=[1,2,3]

# # # print(sayilar)
# # # # append
# # # sayilar.append(4)
# # # print(sayilar)

# # # # insert

# # # sayilar.insert(1,99)

# # # print(sayilar)

# # # # extend
# # # sayilar.extend([6,7])
# # # print(sayilar)


# # # sayilar.append(4).append(5)

# # # print(sayilar)

# # Silme Metodları
# # pop() => sondaki(veya verilen indeksteki )elemanı siler ve döndürülür [1,2,3]=>[1,2],döndürlüdüğü :3
# # a = [1,2,3]
# # a.pop()
# # print(a) # => [1,2]
# # # remove() => belirtilen değerin ilk geçtiği yeri siler [1,2,3]=>remove(2)=>[1,3]

# # # clear tüm elemanları siliyor yani a=[1,2,3,4,5,6] a.clear a=[]

# # # del liste [0]

# # sayilar = [10,20,30,40,50,30,50]
# # print(sayilar)

# # sayilar.pop()
# # print(sayilar)

# # sayilar.remove(30)
# # print(sayilar)

# # del sayilar[1]
# # print(sayilar)

# # sayilar.clear()
# # print(sayilar)

# sayilar = [5,2,8,2,9,1]

# print(sayilar.index(8))
# print(sayilar.count(2))

# # sayilar.sort(reverse=True)
# # print(sayilar)

# sayilar.sort()
# sayilar[::-1]
# # veya
# sayilar.reverse()
# print(sayilar)
# # sayilar.reverse()
# # print(sayilar)


# # METOTLAR LİSTEYİ YERİNDE DEĞİŞİTİRİLİR
# # YENİ LİSTE DÖNDÜRMEZ VE MEVCUT LİSTEYİ DEĞİŞTİRİLİR VE None DÖNDÜRLÜR

# # liste işlemleri

# notlar = [72,45,90,58,81]
# print(sorted(notlar))

# print(sorted(notlar,reverse = True))

# print(90 in notlar)

# print(notlar.index(58))

# # liste kopyalama ve referans
# liste a ve b = a a diye bir lesite olup ve b diye olan şey aynı yeri gösterdiğinden ve a'da değiştireciğin şey b'de de değişir çünükü anyı belleği kullanıyotlar

# a = [1,2,3]

# b = a

# b.append (4)

# print(a)
# print(b)

# a *= 2
# print(b)

# c = a.copy()
# c.append(5)
# print(c)
# print(a)


# #LİSTE KAVRAMA (LİST COMPREHENSiON)
# #[ifade for eleman in liste if koşul]
# for eleman in liste:
#     if koşul:
#         ifade
# ifade for eleman in  liste if koşul


sayilar = [1,2,3,4]

# for i in range(len(sayilar)):
#     sayilar[i] **= 2 
# print(sayilar)


# kareler=[sayilar[i]**2 for i in range(len(sayilar))]
# print(kareler)

# koşullu

# cift = [sayilar[i] for i in range(len(sayilar)) if sayilar[i] % 2 == 0 ]

# print(cift)

# isimler = ["ali","ayşe","mehmet"]
# # print([isim.capitalize() for isim in isimler])

# # Sınavda liste kavrama yazarsa bu şekilde yapmamam şart öyle yapmazsak 0 alırız

# liste = [3,4,8,5,6]
# islem = [-x if x % 2 == 1 else x**2 for x in liste]
# islem2 = [-x if x % 2 == 1 else x for x in liste]
# islem3 = [-x  for x in liste if x % 2 == 1]
# print(islem)
# print(islem2)
# print(islem3)



# matris = [
#     [1,2,3],
#     [4,5,6],
#     [7,8,9]
# ]

# print(matris[1][2])
# print(matris[2][1])

# matris =  [[1,2],[4,3]]+[[1,4],[2,5]]


# matris = [
#     [1,2,3],
#     [4,5,6],
#     [7,8,9]
# ]


# A=[[1,2],[4,3]]
# B=[[1,4],[2,5]]

# sonuc = [] 

# for i in range(len(A)):
#     satir = []
#     for j in range(len(A[0])):
#         satir.append(A[i][j] + B[i][j])
#     sonuc.append(satir)
# print(sonuc)




# Transpozu anlatmadı
