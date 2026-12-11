import tkinter as tk
from tkinter.messagebox import showinfo, showwarning
from PIL import Image, ImageTk
from datetime import datetime

FILE_TERJUAL = "terjual.txt"
FILE_KERANJANG = "keranjang.txt"
FILE_AKUN = "akun.txt"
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


# class variable buat nyimpan data yang dipakai di banyak halaman
class Toko:
    keranjang = []
    pengguna = ""


def format_rupiah(angka):
    teks = "Rp" + format(angka, ",")
    teks = teks.replace(",", ".")
    return teks


def muat_akun():
    # baca akun.txt, hasilnya dictionary {username: password}
    daftar_akun = {}
    try:
        file = open(FILE_AKUN, "r", encoding="utf-8")
        for baris in file:
            baris = baris.strip()
            if "|" in baris:
                data = baris.split("|")
                daftar_akun[data[0]] = data[1]
        file.close()
    except FileNotFoundError:
        # kalau filenya belum ada, bikin akun admin biar bisa langsung login
        file = open(FILE_AKUN, "w", encoding="utf-8")
        file.write("admin|12345\n")
        file.close()
        daftar_akun["admin"] = "12345"
    return daftar_akun


def simpan_akun_baru(username, password):
    file = open(FILE_AKUN, "a", encoding="utf-8")
    file.write("%s|%s\n" % (username, password))
    file.close()


def ambil_daftar_terjual():
    # ambil id baju yang sudah terjual dari terjual.txt
    daftar_id = []
    try:
        file = open(FILE_TERJUAL, "r", encoding="utf-8")
        for baris in file:
            baris = baris.strip()
            if baris != "":
                id_baju = baris.split("|")[0]
                id_baju = id_baju.replace("ID:", "").strip()
                daftar_id.append(id_baju)
        file.close()
    except FileNotFoundError:
        pass
    return daftar_id


def simpan_pesanan(daftar_item):
    waktu = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    file = open(FILE_TERJUAL, "a", encoding="utf-8")
    for item in daftar_item:
        file.write("ID:%s | Pembeli: %s | Produk: %s | Harga: %s | Size: %s | Waktu: %s\n" % (item["id"], Toko.pengguna, item["nama"], format_rupiah(item["harga"]), item["size"], waktu))
    file.close()


def simpan_keranjang():
    file = open(FILE_KERANJANG, "w", encoding="utf-8")
    for item in Toko.keranjang:
        file.write(item["id"] + "\n")
    file.close()


def muat_keranjang():
    # dipanggil sekali waktu program dibuka, biar keranjang tidak hilang
    sudah_terjual = ambil_daftar_terjual()
    try:
        file = open(FILE_KERANJANG, "r", encoding="utf-8")
        for baris in file:
            id_baju = baris.strip()
            for item in katalog:
                if item["id"] == id_baju and id_baju not in sudah_terjual:
                    Toko.keranjang.append(item)
        file.close()
    except FileNotFoundError:
        pass


def tampilkan_struk(root, daftar_item):
    popup = tk.Toplevel(root)
    popup.title("Struk Pembelian - Laviska")
    x = root.winfo_x() + 25
    y = root.winfo_y() + 160
    popup.geometry("330x400+%d+%d" % (x, y))
    popup.configure(bg="#FFFFFF")
    popup.resizable(False, False)
    popup.grab_set()

    judul = tk.Label(popup, text="STRUK PEMBAYARAN LAVISKA", bg=WARNA_BURGUNDY, fg="white", font=("Inter", 11, "bold"), pady=12)
    judul.pack(fill="x")

    waktu = datetime.now().strftime("%d/%m/%Y %H:%M")
    label_info = tk.Label(popup, text="Pembeli: %s  |  %s" % (Toko.pengguna, waktu), bg="#FFFFFF", fg="#666666", font=("Inter", 8), pady=6)
    label_info.pack()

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


# class induk semua halaman (inheritance)
class Halaman:

    def __init__(self, root):
        self.root = root
        # hapus tampilan halaman sebelumnya
        self.root.unbind_all("<MouseWheel>")
        for widget in self.root.winfo_children():
            widget.destroy()

    def buka_login(self):
        HalamanLogin(self.root)

    def buka_semua(self):
        HalamanSemua(self.root)

    def buka_atasan(self):
        HalamanAtasan(self.root)

    def buka_bawahan(self):
        HalamanBawahan(self.root)


class HalamanUtama(Halaman):

    def __init__(self, root):
        super().__init__(root)
        self.root.title("Laviska - Bloom in Your Own Way")

        try:
            bg = Image.open("bg1.png")
            bg = bg.resize((380, 700))
            self.foto_bg = ImageTk.PhotoImage(bg)
            label_bg = tk.Label(self.root, image=self.foto_bg, bd=0)
            label_bg.place(x=0, y=0, width=380, height=700)
        except FileNotFoundError:
            label_bg = tk.Label(self.root, text="Background tidak tersedia", bg="#FFFFFF", font=("Inter", 12))
            label_bg.place(x=0, y=0, width=380, height=700)

        tombol_masuk = tk.Button(self.root, text="→", bg=WARNA_BURGUNDY, fg="white", activebackground="#5E2E3C", activeforeground="white", font=("Arial", 15, "bold"), relief="flat", bd=0, cursor="hand2", command=self.buka_login)
        tombol_masuk.place(relx=0.5, rely=0.5, x=80, y=222, width=26, height=26)


class HalamanLogin(Halaman):

    def __init__(self, root):
        super().__init__(root)
        self.root.title("Laviska - Login Pengguna")

        frame_utama = tk.Frame(self.root, bg="#FAF7F5")
        frame_utama.place(x=0, y=0, width=380, height=700)

        header = tk.Label(frame_utama, text="LAVISKA FASHION", bg=WARNA_BURGUNDY, fg="white", font=("Inter", 13, "bold"), pady=18)
        header.pack(fill="x")

        label_sub = tk.Label(frame_utama, text="Silakan Login untuk Masuk ke Katalog", bg="#FAF7F5", fg="#444444", font=("Inter", 10), pady=25)
        label_sub.pack()

        card = tk.Frame(frame_utama, bg="#FFFFFF", padx=24, pady=24, relief="groove", bd=1)
        card.pack(padx=30, fill="x")

        tk.Label(card, text="Username", bg="#FFFFFF", fg="#222222", font=("Inter", 9, "bold"), anchor="w").pack(fill="x")
        self.var_user = tk.StringVar()
        entry_user = tk.Entry(card, textvariable=self.var_user, font=("Inter", 10), bd=1, relief="solid")
        entry_user.pack(fill="x", pady=(4, 14), ipady=4)
        entry_user.focus()

        tk.Label(card, text="Password", bg="#FFFFFF", fg="#222222", font=("Inter", 9, "bold"), anchor="w").pack(fill="x")
        self.var_pass = tk.StringVar()
        entry_pass = tk.Entry(card, textvariable=self.var_pass, show="*", font=("Inter", 10), bd=1, relief="solid")
        entry_pass.pack(fill="x", pady=(4, 20), ipady=4)

        btn_login = tk.Button(card, text="Masuk", bg=WARNA_BURGUNDY, fg="white", activebackground="#5E2E3C", activeforeground="white", font=("Inter", 10, "bold"), relief="flat", pady=8, cursor="hand2", command=self.proses_login)
        btn_login.pack(fill="x", pady=(0, 10))

        btn_daftar = tk.Button(card, text="Buat Akun Baru", bg="#FAF7F5", fg=WARNA_BURGUNDY, activebackground="#EFE6E8", activeforeground=WARNA_BURGUNDY, font=("Inter", 9, "bold"), relief="solid", bd=1, pady=6, cursor="hand2", command=self.buka_daftar)
        btn_daftar.pack(fill="x")

    def proses_login(self):
        user = self.var_user.get().strip()
        pw = self.var_pass.get().strip()

        if user == "" or pw == "":
            showwarning("Input Kosong", "Username dan password wajib diisi!")
            return

        daftar_akun = muat_akun()

        if user in daftar_akun and daftar_akun[user] == pw:
            Toko.pengguna = user
            self.buka_semua()
        else:
            showwarning("Login Gagal", "Username atau password salah!")
            self.var_user.set("")
            self.var_pass.set("")

    def buka_daftar(self):
        PopupDaftar(self.root)


class PopupDaftar:

    def __init__(self, root):
        self.popup = tk.Toplevel(root)
        self.popup.title("Daftar Akun Baru - Laviska")
        x = root.winfo_x() + 25
        y = root.winfo_y() + 180
        self.popup.geometry("330x290+%d+%d" % (x, y))
        self.popup.configure(bg="#FFFFFF")
        self.popup.resizable(False, False)
        self.popup.grab_set()

        tk.Label(self.popup, text="BUAT AKUN BARU", bg=WARNA_BURGUNDY, fg="white", font=("Inter", 10, "bold"), pady=10).pack(fill="x")

        form = tk.Frame(self.popup, bg="#FFFFFF", padx=20, pady=15)
        form.pack(fill="both", expand=True)

        tk.Label(form, text="Username Baru:", bg="#FFFFFF", font=("Inter", 9, "bold"), anchor="w").pack(fill="x")
        self.var_user_baru = tk.StringVar()
        entry_u = tk.Entry(form, textvariable=self.var_user_baru, font=("Inter", 10), bd=1, relief="solid")
        entry_u.pack(fill="x", pady=(3, 12), ipady=3)
        entry_u.focus()

        tk.Label(form, text="Password Baru:", bg="#FFFFFF", font=("Inter", 9, "bold"), anchor="w").pack(fill="x")
        self.var_pass_baru = tk.StringVar()
        entry_p = tk.Entry(form, textvariable=self.var_pass_baru, show="*", font=("Inter", 10), bd=1, relief="solid")
        entry_p.pack(fill="x", pady=(3, 18), ipady=3)

        tombol_simpan = tk.Button(form, text="Simpan & Daftarkan", bg=WARNA_BURGUNDY, fg="white", font=("Inter", 9, "bold"), relief="flat", pady=7, cursor="hand2", command=self.simpan)
        tombol_simpan.pack(fill="x")

    def kosongkan(self):
        self.var_user_baru.set("")
        self.var_pass_baru.set("")

    def simpan(self):
        u_baru = self.var_user_baru.get().strip()
        p_baru = self.var_pass_baru.get().strip()

        if u_baru == "" or p_baru == "":
            showwarning("Peringatan", "Username dan password tidak boleh kosong!", parent=self.popup)
            self.kosongkan()
            return

        # tanda | dipakai buat misahin username dan password di akun.txt
        if "|" in u_baru or "|" in p_baru:
            showwarning("Peringatan", "Karakter '|' tidak boleh digunakan!", parent=self.popup)
            self.kosongkan()
            return

        daftar_akun = muat_akun()
        if u_baru in daftar_akun:
            showwarning("Username Terpakai", "Username '%s' sudah terdaftar, pilih yang lain!" % u_baru, parent=self.popup)
            self.kosongkan()
            return

        simpan_akun_baru(u_baru, p_baru)
        self.popup.destroy()
        showinfo("Berhasil", "Akun '%s' berhasil dibuat! Silakan login." % u_baru)


# class induk halaman katalog, isinya sama di semua kategori
class Katalog(Halaman):

    def __init__(self, root, judul, file_bg):
        super().__init__(root)
        self.root.title(judul)
        self.file_bg = file_bg
        self.foto_bg = None
        self.foto_tombol = []
        self.daftar_tombol = []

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

            btn_semua = tk.Button(self.root, image=foto_semua, relief="flat", bd=0, highlightthickness=0, cursor="hand2", command=self.buka_semua)
            btn_semua.place(x=28, y=72, width=85, height=22)

            btn_atasan = tk.Button(self.root, image=foto_atasan, relief="flat", bd=0, highlightthickness=0, cursor="hand2", command=self.buka_atasan)
            btn_atasan.place(x=165, y=72, width=55, height=22)

            btn_bawahan = tk.Button(self.root, image=foto_bawahan, relief="flat", bd=0, highlightthickness=0, cursor="hand2", command=self.buka_bawahan)
            btn_bawahan.place(x=270, y=72, width=65, height=22)

        except FileNotFoundError:
            # kalau gambar tidak ketemu pakai tombol biasa
            btn_semua = tk.Button(self.root, text="Semua koleksi", command=self.buka_semua)
            btn_semua.place(x=28, y=72, width=85, height=22)
            btn_atasan = tk.Button(self.root, text="Atasan", command=self.buka_atasan)
            btn_atasan.place(x=165, y=72, width=55, height=22)
            btn_bawahan = tk.Button(self.root, text="Bawahan", command=self.buka_bawahan)
            btn_bawahan.place(x=270, y=72, width=65, height=22)

        # tombol keranjang di pojok kanan atas
        self.btn_keranjang = tk.Button(self.root, text="🛒 (%d)" % len(Toko.keranjang), bg=WARNA_BURGUNDY, fg="white", activebackground="#5E2E3C", activeforeground="white", font=("Arial", 9, "bold"), relief="flat", bd=0, cursor="hand2", command=self.buka_keranjang)
        self.btn_keranjang.place(x=316, y=14, width=52, height=28)

    def buat_area_produk(self):
        # canvas + scrollbar supaya produknya bisa di-scroll
        self.canvas = tk.Canvas(self.root, bg="#FFFFFF", highlightthickness=0, bd=0)
        self.scrollbar = tk.Scrollbar(self.root, orient="vertical", command=self.canvas.yview)
        self.frame_produk = tk.Frame(self.canvas, bg="#FFFFFF")

        self.frame_produk.bind("<Configure>", self.atur_scroll)
        self.canvas.create_window((0, 0), window=self.frame_produk, anchor="nw")
        self.canvas.configure(yscrollcommand=self.scrollbar.set)

        self.canvas.place(x=0, y=150, width=366, height=550)
        self.scrollbar.place(x=363, y=150, width=17, height=550)

        self.canvas.bind_all("<MouseWheel>", self.scroll_mouse)

    def atur_scroll(self, event):
        self.canvas.configure(scrollregion=self.canvas.bbox("all"))

    def scroll_mouse(self, event):
        if event.delta > 0:
            self.canvas.yview_scroll(-1, "units")
        else:
            self.canvas.yview_scroll(1, "units")

    def update_badge(self):
        self.btn_keranjang.config(text="🛒 (%d)" % len(Toko.keranjang))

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
        self.daftar_tombol = []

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
            tombol = TombolProduk(self, item, baris, kolom)
            self.daftar_tombol.append(tombol)
            nomor = nomor + 1

    def popup_pilihan(self, item):
        PopupPilihan(self, item)

    def buka_keranjang(self):
        JendelaKeranjang(self)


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


# satu objek = satu tombol baju di katalog
class TombolProduk:

    def __init__(self, halaman, item, baris, kolom):
        self.halaman = halaman
        self.item = item

        try:
            gambar = Image.open(item["file"])
            gambar = gambar.resize((164, 248))
            self.foto = ImageTk.PhotoImage(gambar)
            tombol = tk.Button(halaman.frame_produk, image=self.foto, bg="#FFFFFF", activebackground="#FFFFFF", bd=0, relief="flat", cursor="hand2", command=self.klik)
        except FileNotFoundError:
            teks = "%s\n%s\n(%s)" % (item["nama"], format_rupiah(item["harga"]), item["size"])
            tombol = tk.Button(halaman.frame_produk, text=teks, width=20, height=12, bg="#FAF7F5", fg=WARNA_BURGUNDY, font=("Inter", 8, "bold"), relief="flat", cursor="hand2", command=self.klik)

        tombol.grid(row=baris, column=kolom, padx=7, pady=8)

    def klik(self):
        self.halaman.popup_pilihan(self.item)


class PopupPilihan:

    def __init__(self, halaman, item):
        self.halaman = halaman
        self.item = item

        self.popup = tk.Toplevel(halaman.root)
        self.popup.title("Pilih Aksi - Laviska")
        x = halaman.root.winfo_x() + 32
        y = halaman.root.winfo_y() + 230
        self.popup.geometry("315x240+%d+%d" % (x, y))
        self.popup.configure(bg="#FFFFFF")
        self.popup.resizable(False, False)
        self.popup.grab_set()

        judul = tk.Label(self.popup, text="DETAIL PRODUK", bg=WARNA_BURGUNDY, fg="white", font=("Inter", 10, "bold"), pady=10)
        judul.pack(fill="x")

        teks = "%s\nHarga : %s   |   Size : %s" % (item["nama"], format_rupiah(item["harga"]), item["size"])
        detail = tk.Label(self.popup, text=teks, bg="#FFFFFF", fg="#222222", font=("Inter", 10, "bold"), pady=18)
        detail.pack()

        tombol_beli = tk.Button(self.popup, text="Beli Sekarang", bg=WARNA_BURGUNDY, fg="white", activebackground="#5E2E3C", activeforeground="white", font=("Inter", 10, "bold"), relief="flat", width=26, pady=7, cursor="hand2", command=self.beli_langsung)
        tombol_beli.pack(pady=(0, 8))

        tombol_masuk = tk.Button(self.popup, text="+ Masukkan Keranjang", bg="#FAF7F5", fg=WARNA_BURGUNDY, activebackground="#EFE6E8", activeforeground=WARNA_BURGUNDY, font=("Inter", 10, "bold"), relief="solid", bd=1, width=26, pady=6, cursor="hand2", command=self.masuk_keranjang)
        tombol_masuk.pack()

    def beli_langsung(self):
        self.popup.destroy()

        # kalau baju ini ada di keranjang, dikeluarkan dulu
        keranjang_baru = []
        for k in Toko.keranjang:
            if k["id"] != self.item["id"]:
                keranjang_baru.append(k)
        Toko.keranjang = keranjang_baru

        simpan_keranjang()
        simpan_pesanan([self.item])
        self.halaman.update_badge()
        self.halaman.tampilkan_produk()
        tampilkan_struk(self.halaman.root, [self.item])

    def masuk_keranjang(self):
        self.popup.destroy()

        sudah_ada = False
        for k in Toko.keranjang:
            if k["id"] == self.item["id"]:
                sudah_ada = True

        if sudah_ada == True:
            showinfo("Info Keranjang", "%s sudah ada di dalam keranjangmu!" % self.item["nama"])
        else:
            Toko.keranjang.append(self.item)
            simpan_keranjang()
            self.halaman.update_badge()
            showinfo("Berhasil", "%s ditambahkan ke keranjang 🛒" % self.item["nama"])


class JendelaKeranjang:

    def __init__(self, halaman):
        self.halaman = halaman

        self.win = tk.Toplevel(halaman.root)
        self.win.title("Keranjang Belanja - Laviska")
        self.win.geometry("360x540")
        self.win.configure(bg="#FFFFFF")
        self.win.resizable(False, False)
        self.win.grab_set()

        judul = tk.Label(self.win, text="🛒 KERANJANG SAYA", bg=WARNA_BURGUNDY, fg="white", font=("Inter", 11, "bold"), pady=12)
        judul.pack(fill="x")

        # kalau keranjang kosong
        if len(Toko.keranjang) == 0:
            label_kosong = tk.Label(self.win, text="Keranjang belanjamu masih kosong.\nSilakan pilih baju terlebih dahulu!", bg="#FFFFFF", fg="#666666", font=("Inter", 10), pady=120)
            label_kosong.pack()
            tombol_kembali = tk.Button(self.win, text="Kembali Belanja", bg=WARNA_BURGUNDY, fg="white", font=("Inter", 9, "bold"), relief="flat", padx=20, pady=7, cursor="hand2", command=self.win.destroy)
            tombol_kembali.pack()
            return

        # awalnya semua barang langsung terpilih
        self.dipilih = {}
        self.tombol_bulat = {}
        self.daftar_baris = []
        for item in Toko.keranjang:
            self.dipilih[item["id"]] = True

        self.frame_list = tk.Frame(self.win, bg="#FFFFFF", padx=14, pady=10)
        self.frame_list.pack(fill="both", expand=True)

        self.label_total = tk.Label(self.win, text="Total Dipilih: Rp0", bg="#FAF7F5", fg=WARNA_BURGUNDY, font=("Inter", 11, "bold"), pady=10)
        self.label_total.pack(fill="x")

        for item in Toko.keranjang:
            baris = BarisKeranjang(self, item)
            self.daftar_baris.append(baris)

        self.hitung_total()

        tombol_bayar = tk.Button(self.win, text="Bayar Sekarang", bg=WARNA_BURGUNDY, fg="white", activebackground="#5E2E3C", activeforeground="white", font=("Inter", 10, "bold"), relief="flat", pady=10, cursor="hand2", command=self.bayar)
        tombol_bayar.pack(fill="x", padx=14, pady=12)

    def hitung_total(self):
        total = 0
        jumlah = 0
        for item in Toko.keranjang:
            if self.dipilih[item["id"]] == True:
                total = total + item["harga"]
                jumlah = jumlah + 1
        self.label_total.config(text="Total (%d barang): %s" % (jumlah, format_rupiah(total)))

    def ganti_pilihan(self, id_baju):
        self.dipilih[id_baju] = not self.dipilih[id_baju]
        if self.dipilih[id_baju] == True:
            self.tombol_bulat[id_baju].config(text="●", fg=WARNA_BURGUNDY)
        else:
            self.tombol_bulat[id_baju].config(text="○", fg="#999999")
        self.hitung_total()

    def hapus_item(self, item):
        Toko.keranjang.remove(item)
        simpan_keranjang()
        self.halaman.update_badge()
        self.win.destroy()
        # buka lagi biar daftarnya ke-update
        JendelaKeranjang(self.halaman)

    def bayar(self):
        barang_dibeli = []
        for item in Toko.keranjang:
            if self.dipilih[item["id"]] == True:
                barang_dibeli.append(item)

        if len(barang_dibeli) == 0:
            showwarning("Belum Ada Pilihan", "Klik bulatan pada minimal 1 barang yang ingin dibayar!", parent=self.win)
            return

        simpan_pesanan(barang_dibeli)
        for item in barang_dibeli:
            Toko.keranjang.remove(item)
        simpan_keranjang()

        self.win.destroy()
        self.halaman.update_badge()
        self.halaman.tampilkan_produk()
        tampilkan_struk(self.halaman.root, barang_dibeli)


# satu objek = satu baris barang di keranjang
class BarisKeranjang:

    def __init__(self, jendela, item):
        self.jendela = jendela
        self.item = item

        baris = tk.Frame(jendela.frame_list, bg="#FAF7F5", padx=10, pady=8, relief="groove", bd=1)
        baris.pack(fill="x", pady=5)

        bulat = tk.Button(baris, text="●", font=("Arial", 15, "bold"), bg="#FAF7F5", fg=WARNA_BURGUNDY, activebackground="#FAF7F5", bd=0, relief="flat", cursor="hand2", command=self.klik_bulat)
        bulat.pack(side="left", padx=(0, 8))
        jendela.tombol_bulat[item["id"]] = bulat

        info = tk.Frame(baris, bg="#FAF7F5")
        info.pack(side="left", fill="x", expand=True)

        label_nama = tk.Label(info, text=item["nama"], bg="#FAF7F5", fg="#222222", font=("Inter", 9, "bold"), anchor="w")
        label_nama.pack(fill="x")
        label_harga = tk.Label(info, text="%s • %s" % (format_rupiah(item["harga"]), item["size"]), bg="#FAF7F5", fg="#666666", font=("Inter", 8), anchor="w")
        label_harga.pack(fill="x")

        tombol_hapus = tk.Button(baris, text="✕", bg="#FAF7F5", fg="#CC3333", font=("Arial", 9, "bold"), bd=0, relief="flat", cursor="hand2", command=self.klik_hapus)
        tombol_hapus.pack(side="right")

    def klik_bulat(self):
        self.jendela.ganti_pilihan(self.item["id"])

    def klik_hapus(self):
        self.jendela.hapus_item(self.item)


# program utama
muat_keranjang()
root = tk.Tk()
root.geometry("380x700")
root.resizable(False, False)
halaman = HalamanUtama(root)
root.mainloop()