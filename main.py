from dokon import Dokon
from mahsulot import Mahsulot

product1 = Mahsulot('Olma', 20000, 100)
product2 = Mahsulot('Anjir', 23000, 30)
product3 = Mahsulot('Behi', 37000, 50)

market = Dokon()
market.mahsulot_qoshish(product1)
market.mahsulot_qoshish(product2)
market.mahsulot_qoshish(product3)
market.mahsulotlar_royxati()
market.umumiy_qiymat()

class Mahsulot:
    def __init__(self, nom, narx, miqdor):
        self.nom = nom
        self.narx = narx
        self. miqdor = miqdor

    def __str__(self):
        return f"Mahsulot: {self.nom}-{self.narx}-{self.miqdor}"
class Dokon:
    def __init__(self):
        self.__mahsulotlar = []

    def mahsulot_qoshish(self, mahsulot):
        self.__mahsulotlar.append(mahsulot)
        print(f"Dokonga '{mahsulot}' qo'shildi")

    def umumiy_qiymat(self):
        summa = 0
        for mah in self.__mahsulotlar:
            summa += mah.narx * mah.miqdor
            print(f"Umumiy qiymati: {summa}")


    def mahsulotlar_royxati(self):
        for mah in self.__mahsulotlar:
            print(mah)
  
