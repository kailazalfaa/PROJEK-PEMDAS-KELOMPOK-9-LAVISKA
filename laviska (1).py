import tkinter as tk
from tkinter.messagebox import showinfo, showwarning
from PIL import Image, ImageTk
from datetime import datetime
import os

FILE_TERJUAL = "terjual.txt"
FILE_KERANJANG = "keranjang.txt"
WARNA_BURGUNDY = "#793F50"


katalog = [
    {"id": "1", "nama": "Aluna Linen Blouse", "harga": 89000, "size": "ALL SIZE", "kategori": "atasan", "file": "2.png"},
    {"id": "2", "nama": "Lila Satin Skirt", "harga": 84000, "size": "ALL SIZE", "kategori": "bawahan", "file": "5.png"},
    {"id": "3", "nama": "Nara Pleated Skirt", "harga": 82000, "size": "ALL SIZE", "kategori": "bawahan", "file": "1.png"},
    {"id": "4", "nama": "Ayla Wide Leg Pants", "harga": 77000, "size": "ALL SIZE", "kategori": "bawahan", "file": "3.png"},
    {"id": "5", "nama": "Rumi Tailored Pants", "harga": 69000, "size": "ALL SIZE", "kategori": "bawahan", "file": "7.png"},
    {"id": "6", "nama": "Sera Midi Dress", "harga": 91000, "size": "ALL SIZE", "kategori": "atasan", "file": "4.png"},
    {"id": "7", "nama": "Kirana Puff Blouse", "harga": 87000, "size": "ALL SIZE", "kategori": "atasan", "file": "6.png"},
    {"id": "8", "nama": "Amara Floral Dress", "harga": 99000, "size": "ALL SIZE", "kategori": "atasan", "file": "8.png"},
    {"id": "9", "nama": "Blouse Batik Bunga", "harga": 79000, "size": "ALL SIZE", "kategori": "atasan", "file": "9.png"},
    {"id": "10", "nama": "Cute Pink Blouse", "harga": 88000, "size": "ALL SIZE", "kategori": "atasan", "file": "10.png"},
    {"id": "11", "nama": "Alisah Polkadot Dress", "harga": 120000, "size": "ALL SIZE", "kategori": "atasan", "file": "11.png"},
    {"id": "12", "nama": "Choco Stripe Jacket", "harga": 92000, "size": "ALL SIZE", "kategori": "atasan", "file": "12.png"},
    {"id": "13", "nama": "Cory Blouse", "harga": 80000, "size": "ALL SIZE", "kategori": "atasan", "file": "13.png"},
    {"id": "14", "nama": "Mini Skirt Jeans", "harga": 71000, "size": "ALL SIZE", "kategori": "bawahan", "file": "14.png"},
    {"id": "15", "nama": "Cherry Pants Pink", "harga": 67000, "size": "ALL SIZE", "kategori": "bawahan", "file": "15.png"},
    {"id": "16", "nama": "Pink White Polkadot", "harga": 60000, "size": "ALL SIZE", "kategori": "atasan", "file": "16.png"},
    {"id": "17", "nama": "White Shirt", "harga": 80000, "size": "ALL SIZE", "kategori": "atasan", "file": "17.png"},
    {"id": "18", "nama": "Red Chichi Floral", "harga": 140000, "size": "ALL SIZE", "kategori": "atasan", "file": "18.png"},
    {"id": "19", "nama": "Sweet Sweater", "harga": 97000, "size": "ALL SIZE", "kategori": "atasan", "file": "19.png"},
    {"id": "20", "nama": "Merdiana Knitwear Sport", "harga": 111000, "size": "ALL SIZE", "kategori": "atasan", "file": "20.png"},
    {"id": "21", "nama": "Cottagecore Pinafore Dress", "harga": 171000, "size": "ALL SIZE", "kategori": "atasan", "file": "21.png"},
    {"id": "22", "nama": "Skirt Coquette Rope", "harga": 96000, "size": "ALL SIZE", "kategori": "bawahan", "file": "22.png"},
    {"id": "23", "nama": "White Jeans", "harga": 85000, "size": "ALL SIZE", "kategori": "bawahan", "file": "23.png"},
    {"id": "24", "nama": "Training Choco", "harga": 91000, "size": "ALL SIZE", "kategori": "bawahan", "file": "24.png"},
]


keranjang = []

# halaman yang lagi tampil
halaman_sekarang = None


def format_rupiah(angka):
    teks = "Rp" + format(angka, ",")
    teks = teks.replace(",", ".")
    return teks


def ambil_daftar_terjual():
    # baca id baju yang sudah terjual dari terjual.txt
    daftar_id = []

    if os.path.exists(FILE_TERJUAL) == False:
        return daftar_id

    file = open(FILE_TERJUAL, "r", encoding="utf-8")
    for baris in file:
        baris = baris.strip()
        if baris.startswith("ID:"):
            id_baju = baris.split("|")[0]
            id_baju = id_baju.replace("ID:", "").strip()
            daftar_id.append(id_baju)
        elif baris.isdigit():
            daftar_id.append(baris)
    file.close()

    return daftar_id


def simpan_pesanan(daftar_item):
    # tulis baju yang dibeli ke terjual.txt
    sudah_terjual = ambil_daftar_terjual()
    waktu = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    file = open(FILE_TERJUAL, "a", encoding="utf-8")
    for item in daftar_item:
        if item["id"] not in sudah_terjual:
            file.write("ID:%s | Produk: %s | Harga: %s | Size: %s | Waktu: %s\n" % (item["id"], item["nama"], format_rupiah(item["harga"]), item["size"], waktu))
    file.close()


def simpan_keranjang():
    # tulis id baju yang ada di keranjang ke keranjang.txt
    file = open(FILE_KERANJANG, "w", encoding="utf-8")
    for item in keranjang:
        file.write(item["id"] + "\n")
    file.close()


def muat_keranjang():
    # baca keranjang.txt waktu program dibuka, biar keranjang tidak hilang
    if os.path.exists(FILE_KERANJANG) == False:
        return

    sudah_terjual = ambil_daftar_terjual()
    file = open(FILE_KERANJANG, "r", encoding="utf-8")
    for baris in file:
        id_baju = baris.strip()
        for item in katalog:
            # baju yang sudah terjual tidak dimasukkan lagi
            if item["id"] == id_baju and id_baju not in sudah_terjual:
                keranjang.append(item)
    file.close()


def tampilkan_struk(jendela_utama, daftar_item):
    popup = tk.Toplevel(jendela_utama)
    popup.title("Struk Pembelian - Laviska")
    x = jendela_utama.winfo_x() + 25
    y = jendela_utama.winfo_y() + 160
    popup.geometry("330x380+%d+%d" % (x, y))
    popup.configure(bg="#FFFFFF")
    popup.resizable(False, False)
    popup.grab_set()

    judul = tk.Label(popup, text="STRUK PEMBAYARAN LAVISKA", bg=WARNA_BURGUNDY, fg="white", font=("Inter", 11, "bold"), pady=12)
    judul.pack(fill="x")

    waktu = datetime.now().strftime("%d/%m/%Y %H:%M")
    label_tanggal = tk.Label(popup, text="Tanggal Transaksi: %s" % waktu, bg="#FFFFFF", fg="#666666", font=("Inter", 8), pady=6)
    label_tanggal.pack()

    frame_rincian = tk.Frame(popup, bg="#FAF7F5", padx=12, pady=10, relief="groove", bd=1)
    frame_rincian.pack(fill="both", expand=True, padx=16, pady=6)

    total = 0
    nomor = 1
    for item in daftar_item:
        total = total + item["harga"]
        teks = "%d. %s (%s)\n    %s" % (nomor, item["nama"], item["size"], format_rupiah(item["harga"]))
        label_item = tk.Label(frame_rincian, text=teks, bg="#FAF7F5", fg="#222222", font=("Consolas", 9), justify="left", anchor="w")
        label_item.pack(fill="x", pady=2)
        nomor = nomor + 1

    label_total = tk.Label(popup, text="TOTAL PEMBAYARAN : %s" % format_rupiah(total), bg="#FFFFFF", fg=WARNA_BURGUNDY, font=("Inter", 11, "bold"), pady=10)
    label_total.pack()

    tombol_tutup = tk.Button(popup, text="Selesai & Tutup Struk", bg=WARNA_BURGUNDY, fg="white", font=("Inter", 9, "bold"), relief="flat", padx=20, pady=7, cursor="hand2", command=popup.destroy)
    tombol_tutup.pack(pady=(0, 14))


def ganti_halaman(nama_halaman):
    # pindah halaman (semua / atasan / bawahan)
    global halaman_sekarang

    root.unbind_all("<MouseWheel>")
    for widget in root.winfo_children():
        widget.destroy()

    if nama_halaman == "semua":
        halaman_sekarang = HalamanSemua(root)
    elif nama_halaman == "atasan":
        halaman_sekarang = HalamanAtasan(root)
    else:
        halaman_sekarang = HalamanBawahan(root)


def pindah_semua():
    ganti_halaman("semua")


def pindah_atasan():
    ganti_halaman("atasan")


def pindah_bawahan():
    ganti_halaman("bawahan")


# class induk, isinya yang sama di semua halaman katalog
class Katalog:

    def __init__(self, root, judul, file_bg):
        self.root = root
        self.root.title(judul)
        self.file_bg = file_bg
        self.foto_bg = None
        self.foto_tombol = []
        self.foto_produk = []

        self.buat_background()
        self.buat_area_produk()
        self.tampilkan_produk()

    def buat_background(self):
        try:
            bg = Image.open(self.file_bg)
            bg = bg.resize((380, 700))
            self.foto_bg = ImageTk.PhotoImage(bg)
            label_bg = tk.Label(self.root, image=self.foto_bg, bd=0)
            label_bg.place(x=0, y=0, width=380, height=700)

            # tombol kategori dipotong dari gambar background
            foto_semua = ImageTk.PhotoImage(bg.crop((28, 72, 113, 94)))
            foto_atasan = ImageTk.PhotoImage(bg.crop((165, 72, 220, 94)))
            foto_bawahan = ImageTk.PhotoImage(bg.crop((270, 72, 335, 94)))
            self.foto_tombol = [foto_semua, foto_atasan, foto_bawahan]

            btn_semua = tk.Button(self.root, image=foto_semua, relief="flat", bd=0, highlightthickness=0, cursor="hand2", command=pindah_semua)
            btn_semua.place(x=28, y=72, width=85, height=22)

            btn_atasan = tk.Button(self.root, image=foto_atasan, relief="flat", bd=0, highlightthickness=0, cursor="hand2", command=pindah_atasan)
            btn_atasan.place(x=165, y=72, width=55, height=22)

            btn_bawahan = tk.Button(self.root, image=foto_bawahan, relief="flat", bd=0, highlightthickness=0, cursor="hand2", command=pindah_bawahan)
            btn_bawahan.place(x=270, y=72, width=65, height=22)

        except IOError:
            # kalau gambar tidak ketemu pakai tombol biasa
            label_bg = tk.Label(self.root, text="Background (%s) tidak tersedia" % self.file_bg, bg="#FFFFFF", fg="white")
            label_bg.place(x=0, y=0, width=380, height=700)

            btn_semua = tk.Button(self.root, text="Semua koleksi", command=pindah_semua)
            btn_semua.place(x=28, y=72, width=85, height=22)
            btn_atasan = tk.Button(self.root, text="Atasan", command=pindah_atasan)
            btn_atasan.place(x=165, y=72, width=55, height=22)
            btn_bawahan = tk.Button(self.root, text="Bawahan", command=pindah_bawahan)
            btn_bawahan.place(x=270, y=72, width=65, height=22)

        # tombol keranjang di pojok kanan atas
        self.btn_keranjang = tk.Button(self.root, text="🛒 (%d)" % len(keranjang), bg=WARNA_BURGUNDY, fg="white", activebackground="#5E2E3C", activeforeground="white", font=("Arial", 9, "bold"), relief="flat", bd=0, cursor="hand2", command=self.buka_keranjang)
        self.btn_keranjang.place(x=316, y=14, width=52, height=28)

    def buat_area_produk(self):
        # canvas + scrollbar biar bisa di-scroll
        self.canvas = tk.Canvas(self.root, bg="#FFFFFF", highlightthickness=0, bd=0)
        self.scrollbar = tk.Scrollbar(self.root, orient="vertical", command=self.canvas.yview)
        self.frame_produk = tk.Frame(self.canvas, bg="#FFFFFF")

        self.frame_produk.bind("<Configure>", self.atur_scroll)
        self.canvas.create_window((0, 0), window=self.frame_produk, anchor="nw")
        self.canvas.configure(yscrollcommand=self.scrollbar.set)

        self.canvas.place(x=0, y=150, width=366, height=550)
        self.scrollbar.place(x=363, y=150, width=17, height=550)

        # mouse wheel cuma aktif kalau kursor ada di area produk
        self.canvas.bind("<Enter>", self.mouse_masuk)
        self.canvas.bind("<Leave>", self.mouse_keluar)

    def atur_scroll(self, event):
        self.canvas.configure(scrollregion=self.canvas.bbox("all"))

    def mouse_masuk(self, event):
        self.canvas.bind_all("<MouseWheel>", self.scroll_mouse)

    def mouse_keluar(self, event):
        self.canvas.unbind_all("<MouseWheel>")

    def scroll_mouse(self, event):
        if event.delta > 0:
            self.canvas.yview_scroll(-1, "units")
        else:
            self.canvas.yview_scroll(1, "units")

    def update_badge(self):
        self.btn_keranjang.config(text="🛒 (%d)" % len(keranjang))

    # nanti di-override sama class anak (polymorphism)
    def ambil_produk(self):
        # default: semua baju yang belum terjual
        sudah_terjual = ambil_daftar_terjual()
        hasil = []
        for item in katalog:
            if item["id"] not in sudah_terjual:
                hasil.append(item)
        return hasil

    def tampilkan_produk(self):
        # hapus tampilan lama dulu
        for widget in self.frame_produk.winfo_children():
            widget.destroy()
        self.foto_produk = []

        # nama method sama, tapi hasilnya beda tiap halaman
        produk_tersedia = self.ambil_produk()

        if len(produk_tersedia) == 0:
            label_habis = tk.Label(self.frame_produk, text="Semua produk di kategori ini sudah terjual!", bg="#FFFFFF", fg=WARNA_BURGUNDY, font=("Inter", 10, "bold"), pady=40)
            label_habis.pack(padx=35)
            return

        nomor = 0
        for item in produk_tersedia:
            baris = nomor // 2
            kolom = nomor % 2
            self.buat_tombol_produk(item, baris, kolom)
            nomor = nomor + 1

    def buat_tombol_produk(self, item, baris, kolom):
        # biar tombol tau baju mana yang diklik
        def klik_baju():
            self.popup_pilihan(item)

        try:
            gambar = Image.open(item["file"])
            gambar = gambar.resize((164, 248))
            foto = ImageTk.PhotoImage(gambar)
            self.foto_produk.append(foto)
            tombol = tk.Button(self.frame_produk, image=foto, bg="#FFFFFF", activebackground="#FFFFFF", bd=0, relief="flat", cursor="hand2", command=klik_baju)
        except IOError:
            teks = "%s\n%s\n(%s)" % (item["nama"], format_rupiah(item["harga"]), item["size"])
            tombol = tk.Button(self.frame_produk, text=teks, width=20, height=12, bg="#FAF7F5", fg=WARNA_BURGUNDY, font=("Inter", 8, "bold"), relief="flat", cursor="hand2", command=klik_baju)

        tombol.grid(row=baris, column=kolom, padx=7, pady=8)

    def popup_pilihan(self, item):
        popup = tk.Toplevel(self.root)
        popup.title("Pilih Aksi - Laviska")
        x = self.root.winfo_x() + 32
        y = self.root.winfo_y() + 230
        popup.geometry("315x240+%d+%d" % (x, y))
        popup.configure(bg="#FFFFFF")
        popup.resizable(False, False)
        popup.grab_set()

        judul = tk.Label(popup, text="DETAIL PRODUK", bg=WARNA_BURGUNDY, fg="white", font=("Inter", 10, "bold"), pady=10)
        judul.pack(fill="x")

        teks = "%s\nHarga : %s   |   Size : %s" % (item["nama"], format_rupiah(item["harga"]), item["size"])
        detail = tk.Label(popup, text=teks, bg="#FFFFFF", fg="#222222", font=("Inter", 10, "bold"), pady=18)
        detail.pack()

        def beli_langsung():
            popup.destroy()
            # kalau baju ini ada di keranjang, hapus dulu
            for k in list(keranjang):
                if k["id"] == item["id"]:
                    keranjang.remove(k)
            simpan_keranjang()
            simpan_pesanan([item])
            self.update_badge()
            self.tampilkan_produk()
            tampilkan_struk(self.root, [item])

        def masuk_keranjang():
            popup.destroy()
            sudah_ada = False
            for k in keranjang:
                if k["id"] == item["id"]:
                    sudah_ada = True

            if sudah_ada == True:
                showinfo("Info Keranjang", "%s sudah ada di dalam keranjangmu!" % item["nama"])
            else:
                keranjang.append(item)
                simpan_keranjang()
                self.update_badge()
                showinfo("Berhasil", "%s ditambahkan ke keranjang 🛒" % item["nama"])

        tombol_beli = tk.Button(popup, text="Beli Sekarang", bg=WARNA_BURGUNDY, fg="white", activebackground="#5E2E3C", activeforeground="white", font=("Inter", 10, "bold"), relief="flat", width=26, pady=7, cursor="hand2", command=beli_langsung)
        tombol_beli.pack(pady=(0, 8))

        tombol_masuk = tk.Button(popup, text="+ Masukkan Keranjang", bg="#FAF7F5", fg=WARNA_BURGUNDY, activebackground="#EFE6E8", activeforeground=WARNA_BURGUNDY, font=("Inter", 10, "bold"), relief="solid", bd=1, width=26, pady=6, cursor="hand2", command=masuk_keranjang)
        tombol_masuk.pack()

    def buka_keranjang(self):
        win = tk.Toplevel(self.root)
        win.title("Keranjang Belanja - Laviska")
        win.geometry("360x540")
        win.configure(bg="#FFFFFF")
        win.resizable(False, False)
        win.grab_set()

        judul = tk.Label(win, text="🛒 KERANJANG SAYA", bg=WARNA_BURGUNDY, fg="white", font=("Inter", 11, "bold"), pady=12)
        judul.pack(fill="x")

        # kalau keranjang kosong
        if len(keranjang) == 0:
            label_kosong = tk.Label(win, text="Keranjang belanjamu masih kosong.\nSilakan pilih baju terlebih dahulu!", bg="#FFFFFF", fg="#666666", font=("Inter", 10), pady=120)
            label_kosong.pack()
            tombol_kembali = tk.Button(win, text="Kembali Belanja", bg=WARNA_BURGUNDY, fg="white", font=("Inter", 9, "bold"), relief="flat", padx=20, pady=7, cursor="hand2", command=win.destroy)
            tombol_kembali.pack()
            return

        # awalnya semua barang langsung terpilih
        dipilih = {}
        tombol_bulat = {}
        for item in keranjang:
            dipilih[item["id"]] = True

        frame_list = tk.Frame(win, bg="#FFFFFF", padx=14, pady=10)
        frame_list.pack(fill="both", expand=True)

        label_total = tk.Label(win, text="Total Dipilih: Rp0", bg="#FAF7F5", fg=WARNA_BURGUNDY, font=("Inter", 11, "bold"), pady=10)
        label_total.pack(fill="x")

        def hitung_total():
            total = 0
            jumlah = 0
            for item in keranjang:
                if dipilih[item["id"]] == True:
                    total = total + item["harga"]
                    jumlah = jumlah + 1
            label_total.config(text="Total (%d barang): %s" % (jumlah, format_rupiah(total)))

        def ganti_pilihan(id_baju):
            dipilih[id_baju] = not dipilih[id_baju]
            if dipilih[id_baju] == True:
                tombol_bulat[id_baju].config(text="●", fg=WARNA_BURGUNDY)
            else:
                tombol_bulat[id_baju].config(text="○", fg="#999999")
            hitung_total()

        def hapus_item(item):
            keranjang.remove(item)
            simpan_keranjang()
            self.update_badge()
            win.destroy()
            self.buka_keranjang()

        def buat_baris(item):
            # dua fungsi kecil ini biar tombol tau barang yang mana
            def klik_bulat():
                ganti_pilihan(item["id"])

            def klik_hapus():
                hapus_item(item)

            baris = tk.Frame(frame_list, bg="#FAF7F5", padx=10, pady=8, relief="groove", bd=1)
            baris.pack(fill="x", pady=5)

            bulat = tk.Button(baris, text="●", font=("Arial", 15, "bold"), bg="#FAF7F5", fg=WARNA_BURGUNDY, activebackground="#FAF7F5", bd=0, relief="flat", cursor="hand2", command=klik_bulat)
            bulat.pack(side="left", padx=(0, 8))
            tombol_bulat[item["id"]] = bulat

            info = tk.Frame(baris, bg="#FAF7F5")
            info.pack(side="left", fill="x", expand=True)

            label_nama = tk.Label(info, text=item["nama"], bg="#FAF7F5", fg="#222222", font=("Inter", 9, "bold"), anchor="w")
            label_nama.pack(fill="x")
            label_harga = tk.Label(info, text="%s • %s" % (format_rupiah(item["harga"]), item["size"]), bg="#FAF7F5", fg="#666666", font=("Inter", 8), anchor="w")
            label_harga.pack(fill="x")

            tombol_hapus = tk.Button(baris, text="✕", bg="#FAF7F5", fg="#CC3333", font=("Arial", 9, "bold"), bd=0, relief="flat", cursor="hand2", command=klik_hapus)
            tombol_hapus.pack(side="right")

        for item in keranjang:
            buat_baris(item)

        hitung_total()

        def bayar():
            barang_dibeli = []
            for item in keranjang:
                if dipilih[item["id"]] == True:
                    barang_dibeli.append(item)

            if len(barang_dibeli) == 0:
                showwarning("Belum Ada Pilihan", "Klik bulatan pada minimal 1 barang yang ingin dibayar!", parent=win)
                return

            simpan_pesanan(barang_dibeli)
            for item in barang_dibeli:
                keranjang.remove(item)
            simpan_keranjang()

            win.destroy()
            self.update_badge()
            self.tampilkan_produk()
            tampilkan_struk(self.root, barang_dibeli)

        tombol_bayar = tk.Button(win, text="Bayar Sekarang", bg=WARNA_BURGUNDY, fg="white", activebackground="#5E2E3C", activeforeground="white", font=("Inter", 10, "bold"), relief="flat", pady=10, cursor="hand2", command=bayar)
        tombol_bayar.pack(fill="x", padx=14, pady=12)


# class anak, tinggal ganti judul sama background
class HalamanSemua(Katalog):

    def __init__(self, root):
        super().__init__(root, "Laviska - Katalog Pakaian Wanita", "bg2.1.png")


class HalamanAtasan(Katalog):

    def __init__(self, root):
        super().__init__(root, "Laviska - Kategori Atasan", "bg3.1.png")

    # override, cuma atasan
    def ambil_produk(self):
        sudah_terjual = ambil_daftar_terjual()
        hasil = []
        for item in katalog:
            if item["id"] not in sudah_terjual and item["kategori"] == "atasan":
                hasil.append(item)
        return hasil


class HalamanBawahan(Katalog):

    def __init__(self, root):
        super().__init__(root, "Laviska - Kategori Bawahan", "bg4.1.png")

    # override, cuma bawahan
    def ambil_produk(self):
        sudah_terjual = ambil_daftar_terjual()
        hasil = []
        for item in katalog:
            if item["id"] not in sudah_terjual and item["kategori"] == "bawahan":
                hasil.append(item)
        return hasil


class HalamanUtama:

    def __init__(self, root):
        self.root = root
        self.root.title("Laviska - Bloom in Your Own Way")

        try:
            bg = Image.open("bg1.png")
            bg = bg.resize((380, 700))
            self.foto_bg = ImageTk.PhotoImage(bg)
            label_bg = tk.Label(self.root, image=self.foto_bg, bd=0)
            label_bg.place(x=0, y=0, width=380, height=700)
        except IOError:
            label_bg = tk.Label(self.root, text="Background tidak tersedia", bg="#FFFFFF", font=("Inter", 12))
            label_bg.place(x=0, y=0, width=380, height=700)

        tombol_masuk = tk.Button(self.root, text="→", bg=WARNA_BURGUNDY, fg="white", activebackground="#5E2E3C", activeforeground="white", font=("Arial", 15, "bold"), relief="flat", bd=0, cursor="hand2", command=self.masuk_katalog)
        tombol_masuk.place(relx=0.5, rely=0.5, x=80, y=222, width=26, height=26)

    def masuk_katalog(self):
        ganti_halaman("semua")


# program utama
muat_keranjang()
root = tk.Tk()
root.geometry("380x700")
root.resizable(False, False)
halaman_sekarang = HalamanUtama(root)
root.mainloop()