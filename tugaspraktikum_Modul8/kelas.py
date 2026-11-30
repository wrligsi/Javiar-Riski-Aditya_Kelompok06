import random


# Superclass
class WordGenerator:
    def __init__(self):
        self.daftarKata = []

    def generate(self, jumlah):
        hasil = []

        for i in range(jumlah):
            kata = random.choice(self.daftarKata)
            hasil.append(kata)

        return hasil


# Subclass Makanan
class Makanan(WordGenerator):
    def __init__(self):
        super().__init__()

        self.daftarKata = [
            "Nasi Goreng",
            "Rendang",
            "Sate Ayam",
            "Bakso",
            "Pempek",
            "Soto",
            "Gado-Gado",
            "Rawon",
            "Martabak",
            "Gudeg"
        ]


# Subclass Minuman
class Minuman(WordGenerator):
    def __init__(self):
        super().__init__()

        self.daftarKata = [
            "Es Teh",
            "Kopi",
            "Jus Jeruk",
            "Susu",
            "Es Cokelat",
            "Matcha",
            "Air Mineral",
            "Wedang Jahe",
            "Jus Alpukat",
            "Es Campur"
        ]


# Subclass Bebas
class Bebas(WordGenerator):
    def __init__(self):
        super().__init__()

        self.daftarKata = [
            "Komputer",
            "Buku",
            "Meja",
            "Pesawat",
            "Gunung",
            "Sekolah",
            "Bintang",
            "Sepeda",
            "Televisi",
            "Laut"
        ]


# Class AnggotaKelompok
class AnggotaKelompok:
    def __init__(self):
        self.anggota = [
            ["Javiar Rizki Aditya", "21120126130084"],
            ["Adityo Yusuf Yanesa", "21120126130086"],
            ["Raditya Julu Saputra", "21120126140170"],
            ["Attharizqi Kautsar Yudistra", "21120126140183"]
        ]

        self.ukuranArray = len(self.anggota)

    def tampilinanggota(self):
        hasil = "=========================================\n"
        hasil += "========= KELOMPOK 6 SHIFT 1 ============\n"

        for i in range(self.ukuranArray):
            hasil += "=========================================\n"
            hasil += f"Anggota ke-{i+1}\n"
            hasil += f"Nama: {self.anggota[i][0]}\n"
            hasil += f"NIM: {self.anggota[i][1]}\n"

        hasil += "========================================="

        return hasil
