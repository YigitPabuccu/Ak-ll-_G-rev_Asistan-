import os
from dotenv import load_dotenv
from pymongo import MongoClient 
from bson import ObjectId

from models.gorev import Gorev


class VeritabaniYoneticisi:

    def __init__(self):

        load_dotenv()

        uri = os.getenv("MONGO_URI")

        if not uri:
            raise RuntimeError(".env dosyasi içinde uri bulunamadi")

        self.user_id = os.getenv("DEMO_USER_ID")

        if not self.user_id:
            raise RuntimeError(".env dosyasi içinde user_id bulunamadi")


        self.client = MongoClient(uri)

        self.db = self.client["AkilliAsistanDB"]
        self.gorevler = self.db["gorevler"]

        


    def baglanti_test(self):
        try:
            self.client.admin.command("ping")
            return True
        except Exception as e:
            print("Hata: ",e)
            return False
        

    def gorev_ekle(self, gorev):

        gorev.user_id = self.user_id

        result = self.gorevler.insert_one(gorev.to_dict())
        return str(result.inserted_id)



    def gorevleri_getir(self, baslangic=None, bitis=None, kategori=None):

        filtre = {"user_id": self.user_id}

        if kategori:
            filtre["kategori"] = kategori

        aralik = {}

        if baslangic:
            aralik["$gte"] = baslangic

        if bitis:
            aralik["$lt"] = bitis

        if aralik:
            filtre["tarih_saat"] = aralik


        cursor = self.gorevler.find(filtre).sort("tarih_saat",1) #1 kucukten buyuk -1 buyukten kucuk sıralama

        liste = []

        for d in cursor:
            liste.append(Gorev.from_dict(d)) #from_dict sozlugu neseneye ceviriyor to_dict nesneyı sozluge ceviriyor
        return liste 



    def gorev_guncelle(self, gorev_id, alanlar):

        filtre = {"_id":ObjectId(gorev_id) , "user_id": self.user_id }
        sonuc = self.gorevler.update_one(filtre, {"$set": alanlar})

        return sonuc.matched_count == 1




    def gorev_sil(self, gorev_id):

        filtre = {"_id":ObjectId(gorev_id) , "user_id": self.user_id }

        sonuc = self.gorevler.delete_one(filtre)
        return sonuc.deleted_count == 1

