from kelas import Makanan, Minuman, Bebas


def generate_word(input_jumlah, kategori, hasil_list):

    jumlah = input_jumlah.get()
    pilihan = kategori.get()

    hasil_list.delete(0, "end")

    if not jumlah.isdigit() or int(jumlah) <= 0:
        hasil_list.insert("end", "Input jumlah tidak valid!")

    else:
        jumlah = int(jumlah)

        if pilihan == "Makanan":
            generator = Makanan()

        elif pilihan == "Minuman":
            generator = Minuman()

        elif pilihan == "Bebas":
            generator = Bebas()

        else:
            hasil_list.insert("end", "Pilih kategori terlebih dahulu!")
            return

        hasil = generator.generate(jumlah)

        for i, kata in enumerate(hasil, start=1):
            hasil_list.insert("end", f"{i}. {kata}")