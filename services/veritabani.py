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
        pass

    def goreleri_getir(self):
        pass

    def gorev_guncelle(self, gorev_id, alanlar):
        pass

    def gorev_sil(self, gorev_id):
        pass