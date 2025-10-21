#membuat class persegi panjang dan konstruktor
class persegipanjang:
    def __init__(self, panjang, lebar):
        self.panjang = panjang 
        self.lebar = lebar

#menghitung keliling 
    def keliling (self):
        return 2 * (self.panjang + self.lebar)
    
#menghitung luas 
    def luas(self):
        return self.panjang * self.lebar
    
#Fungsi __str__ untuk menampilkan string object
    def __str__(self):
        return f"persegi panjang, panjang {self.panjang} cm, dan lebar {self.lebar} cm"
    
try:
    panjang_input = int(input("masukkan panjang (cm):"))
    lebar_input = int(input("masukkan lebar (cm): "))

## Membuat objek dari kelas PersegiPanjang
    pp = persegipanjang(panjang_input, lebar_input)
    print ("keliling:", pp.keliling(), "cm")
    print ("luas:", pp.luas(), "cm^2")

except valueError:
    print("input harus berupa angka.")
    