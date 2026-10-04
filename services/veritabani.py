import os
from dotenv import load_dotenv
from pymongo import MongoClient 
from bson import ObjectId

from models.gorev import Gorev


class VeritabaniYoneticisi:

    def __init__(self):

        load_dotenv()                                                 #.env de sakladığımız gizlenmiş bilgileri yüklüyor

        uri = os.getenv("MONGO_URI")

        if not uri:                                                   # urı ve user_id .env den çekilemezse veya yazılmadıysa hata atar 
            raise RuntimeError(".env dosyasi içinde uri bulunamadi")

        self.user_id = os.getenv("DEMO_USER_ID")

        if not self.user_id:
            raise RuntimeError(".env dosyasi içinde user_id bulunamadi")


        self.client = MongoClient(uri)

        self.db = self.client["AkilliAsistanDB"]                      #MongoDB' ye bağlantı sağlanıp db deki görevleri hazırlıyor
        self.gorevler = self.db["gorevler"]

        


    def baglanti_test(self):
        try:
            self.client.admin.command("ping")
            return True
        except Exception as e:                                        #Bağlantı sağlanamadıysa hatayı yakalıyor
            print("Hata: ",e)
            return False
        

    def gorev_ekle(self, gorev):

        gorev.user_id = self.user_id                                  #Eklenen görevi kimin oluşturduğunu belirlemek için user_id' yi goreve atıyoruz

        result = self.gorevler.insert_one(gorev.to_dict())            #Gorevleri sözlüğe çevirip ekliyoruz ve değeri stringe çeviriyoruz
        return str(result.inserted_id)



    def gorevleri_getir(self, baslangic=None, bitis=None, kategori=None):

        filtre = {"user_id": self.user_id}

        if kategori:
            filtre["kategori"] = kategori

        aralik = {}

        if baslangic:                                                 
            aralik["$gte"] = baslangic      #büyük eşit               #Burada  filtreyi user_id yaptık sadece id'si bu olan kullanıcının görevlerini getir diyor

        if bitis:
            aralik["$lt"] = bitis           #Küçüktür

        if aralik:
            filtre["tarih_saat"] = aralik


        cursor = self.gorevler.find(filtre).sort("tarih_saat",1)     #1 kucukten buyuk -1 buyukten kucuk sıralama ve filtreden çıkan görevleri tarih_saate göre küçükten büyüğe sıraladık

        liste = []

        for d in cursor:
            liste.append(Gorev.from_dict(d))                         #from_dict sozlugu neseneye ceviriyor to_dict nesneyı sozluge ceviriyor ve d sözlüğünde her gorevi gezip nesneye ceviripi listeye ekliyoruz
        return liste 



    def gorev_guncelle(self, gorev_id, alanlar):

        filtre = {"_id":ObjectId(gorev_id) , "user_id": self.user_id }
        sonuc = self.gorevler.update_one(filtre, {"$set": alanlar})  #Burada string olarak gelen id'yi MongoDB'nin anlaması için ObjectID' ye cevirdik ve filtrede hangi kullanıcının görev güncellediği belli olsun diye user_id 'yi filtreledik
                                                                     #Sonucuda filtredeki hangi alanların değişmesini istemesini $set'le yaptık
        return sonuc.matched_count == 1                              #Kaydın bulunup bulunmamasını (true/false) döndürür



    def gorev_sil(self, gorev_id):

        filtre = {"_id":ObjectId(gorev_id) , "user_id": self.user_id }
                                                                     #Burada yine üstteki gibi gibi yaptık tek farkı istenilen filtreyi saglayan görevi silmesini istedik
        sonuc = self.gorevler.delete_one(filtre)
        return sonuc.deleted_count == 1                              #Kaydın bulunup bulunmamasını (true/false) döndürür


