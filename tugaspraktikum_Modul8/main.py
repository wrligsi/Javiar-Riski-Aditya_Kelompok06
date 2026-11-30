import tkinter as tk

from eventhandler import generate_word
from kelas import AnggotaKelompok


# Main Window
root = tk.Tk()
root.title("Word Generator")
root.geometry("400x650")


# Scrollable Window
frame_utama = tk.Frame(root)
frame_utama.pack(fill="both", expand=True)

canvas = tk.Canvas(frame_utama)
canvas.pack(side="left", fill="both", expand=True)

scrollbar = tk.Scrollbar(
    frame_utama,
    orient="vertical",
    command=canvas.yview
)
scrollbar.pack(side="left", fill="y")

canvas.configure(yscrollcommand=scrollbar.set)

frame_konten = tk.Frame(canvas)

id_konten = canvas.create_window(
    (0, 0),
    window=frame_konten,
    anchor="n"
)


# Mengatur Area Scroll
def atur_scroll(event):
    canvas.configure(scrollregion=canvas.bbox("all"))


def atur_posisi(event):
    canvas.coords(
        id_konten,
        event.width / 2,
        0
    )


frame_konten.bind("<Configure>", atur_scroll)
canvas.bind("<Configure>", atur_posisi)


# Title
judul = tk.Label(
    frame_konten,
    text="WORD GENERATOR",
    font=("Arial", 18, "bold")
)
judul.pack(pady=10)


# Input Jumlah Kata
label_jumlah = tk.Label(
    frame_konten,
    text="Jumlah kata yang ingin di-generate:"
)
label_jumlah.pack()

input_jumlah = tk.Entry(frame_konten)
input_jumlah.pack(pady=5)


# Pilihan Kategori
label_kategori = tk.Label(
    frame_konten,
    text="Pilih kategori:"
)
label_kategori.pack(pady=5)

kategori = tk.StringVar(value="Makanan")

radio_makanan = tk.Radiobutton(
    frame_konten,
    text="Makanan",
    variable=kategori,
    value="Makanan"
)
radio_makanan.pack()

radio_minuman = tk.Radiobutton(
    frame_konten,
    text="Minuman",
    variable=kategori,
    value="Minuman"
)
radio_minuman.pack()

radio_bebas = tk.Radiobutton(
    frame_konten,
    text="Bebas",
    variable=kategori,
    value="Bebas"
)
radio_bebas.pack()


# Hasil Generate
label_hasil = tk.Label(
    frame_konten,
    text="Hasil Generate:"
)
label_hasil.pack(pady=5)

hasil_list = tk.Listbox(
    frame_konten,
    width=35,
    height=10
)
hasil_list.pack(pady=5)


# Button Generate
button_generate = tk.Button(
    frame_konten,
    text="GENERATE",
    command=lambda: generate_word(
        input_jumlah,
        kategori,
        hasil_list
    )
)
button_generate.pack(pady=5)


# Event Enter
def enter_generate(event):
    generate_word(
        input_jumlah,
        kategori,
        hasil_list
    )


input_jumlah.bind("<Return>", enter_generate)

# Anggota Kelompok
anggota = AnggotaKelompok()

label_anggota = tk.Label(
    frame_konten,
    text="Anggota Kelompok",
    font=("Arial", 12, "bold")
)
label_anggota.pack(pady=5)

text_anggota = tk.Text(
    frame_konten,
    width=45,
    height=12,
    font=("Arial", 9),
    wrap="none"
)
text_anggota.pack(pady=10)

text_anggota.insert("end", anggota.tampilinanggota())
text_anggota.config(state="disabled")


# Menjalankan Program
root.mainloop()

