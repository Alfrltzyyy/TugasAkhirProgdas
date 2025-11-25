import tkinter as tk
from tkinter import ttk, messagebox
import random
import string

JARAK_KOTA = {
    ("Jakarta", "Bogor"): 60,
    ("Jakarta", "Depok"): 35,
    ("Jakarta", "Tangerang"): 25,
    ("Jakarta", "Bekasi"): 27,
    ("Jakarta", "Bandung"): 150,
    ("Jakarta", "Cirebon"): 220,
    ("Jakarta", "Semarang"): 455,
    ("Jakarta", "Solo"): 575,
    ("Jakarta", "Yogyakarta"): 560,
    ("Jakarta", "Surabaya"): 780,
    ("Jakarta", "Malang"): 890,
    ("Jakarta", "Banyuwangi"): 1100,
    ("Bandung", "Cirebon"): 130,
    ("Bandung", "Semarang"): 360,
    ("Bandung", "Yogyakarta"): 383,
    ("Bandung", "Surabaya"): 690,
    ("Semarang", "Solo"): 100,
    ("Semarang", "Yogyakarta"): 115,
    ("Semarang", "Surabaya"): 350,
    ("Yogyakarta", "Solo"): 60,
    ("Yogyakarta", "Madiun"): 110,
    ("Yogyakarta", "Surabaya"): 325,
    ("Surabaya", "Malang"): 95,
    ("Surabaya", "Kediri"): 130,
    ("Surabaya", "Madiun"): 165,
    ("Surabaya", "Banyuwangi"): 290,
    ("Banyuwangi", "Malang"): 310,
    ("Medan", "Aceh"): 440,
    ("Medan", "Padang"): 770,
    ("Medan", "Pekanbaru"): 580,
    ("Medan", "Jambi"): 1250,
    ("Medan", "Palembang"): 1430,
    ("Medan", "Bandar Lampung"): 1850,
    ("Aceh", "Padang"): 1030,
    ("Aceh", "Pekanbaru"): 850,
    ("Padang", "Pekanbaru"): 315,
    ("Padang", "Jambi"): 630,
    ("Padang", "Palembang"): 880,
    ("Pekanbaru", "Jambi"): 260,
    ("Pekanbaru", "Palembang"): 640,
    ("Pekanbaru", "Bandar Lampung"): 1100,
    ("Jambi", "Palembang"): 260,
    ("Jambi", "Bandar Lampung"): 720,
    ("Palembang", "Bandar Lampung"): 250,
    ("Pontianak", "Singkawang"): 145,
    ("Pontianak", "Ketapang"): 280,
    ("Pontianak", "Samarinda"): 1100,  # via kapal + jalur darat
    ("Pontianak", "Balikpapan"): 1200,
    ("Balikpapan", "Samarinda"): 115,
    ("Balikpapan", "Banjarmasin"): 450,
    ("Balikpapan", "Palangkaraya"): 620,
    ("Samarinda", "Banjarmasin"): 540,
    ("Banjarmasin", "Palangkaraya"): 220,
    ("Palangkaraya", "Pontianak"): 760,
    ("Makassar", "Parepare"): 155,
    ("Makassar", "Palopo"): 360,
    ("Makassar", "Mamuju"): 430,
    ("Makassar", "Kendari"): 540,
    ("Makassar", "Gorontalo"): 1150,
    ("Makassar", "Manado"): 1500,
    ("Manado", "Gorontalo"): 420,
    ("Manado", "Palu"): 1050,
    ("Manado", "Kendari"): 1680,
    ("Gorontalo", "Palu"): 620,
    ("Palu", "Kendari"): 890,
    ("Denpasar", "Mataram"): 110,
    ("Denpasar", "Bima"): 420,
    ("Denpasar", "Kupang"): 1550,
    ("Mataram", "Bima"): 280,
    ("Bima", "Kupang"): 1400,
    ("Jayapura", "Wamena"): 260,
    ("Jayapura", "Merauke"): 650,
    ("Jayapura", "Nabire"): 550,
    ("Jayapura", "Manokwari"): 720,
    ("Manokwari", "Sorong"): 250,
    ("Manokwari", "Nabire"): 340,
    ("Sorong", "Manokwari"): 250,
    ("Sorong", "Jayapura"): 950,
    ("Ambon", "Tual"): 570,
    ("Ambon", "Ternate"): 830,
    ("Ambon", "Saumlaki"): 720,
    ("Ternate", "Tidore"): 15,
    ("Ternate", "Ambon"): 830,
    ("Ternate", "Manado"): 450,
    ("Jakarta", "Medan"): 1900,
    ("Jakarta", "Padang"): 920,
    ("Jakarta", "Pekanbaru"): 950,
    ("Jakarta", "Palembang"): 450,
    ("Jakarta", "Lampung"): 240,
    ("Jakarta", "Pontianak"): 740,
    ("Jakarta", "Balikpapan"): 1250,
    ("Jakarta", "Samarinda"): 1300,
    ("Jakarta", "Banjarmasin"): 950,
    ("Jakarta", "Manado"): 2150,
    ("Jakarta", "Makassar"): 1420,
    ("Jakarta", "Kendari"): 1600,
    ("Jakarta", "Denpasar"): 1150,
    ("Jakarta", "Mataram"): 1050,
    ("Jakarta", "Kupang"): 1900,
    ("Jakarta", "Jayapura"): 3630,
    ("Jakarta", "Ambon"): 2500,
    ("Jakarta", "Ternate"): 2450,
    ("Jakarta", "Sorong"): 2750,
}

# Daftar kota unik untuk Combobox Asal & Tujuan
DAFTAR_KOTA = sorted({kota for pair in JARAK_KOTA.keys() for kota in pair})

# =========================
# FAKTOR HARGA PER KOTA
# =========================
FAKTOR_KOTA = {
    "Jakarta": 1.20,
    "Bandung": 1.10,
    "Surabaya": 1.15,
    "Yogyakarta": 1.05,
    # kota lain otomatis 1.0
}

# =========================
# WARNA PER JENIS TRANSPORTASI
# =========================
WARNA_TRANSPORT = {
    "Truck": "#38a169",    # hijau
    "Kereta": "#3182ce",   # biru
    "Pesawat": "#805ad5",  # ungu
    "Kapal": "#facc15",    # kuning
}


# =========================
# OOP BAGIAN BACKEND
# =========================
class Transportasi:
    def __init__(self, nama, merek_list, tarif_per_kg, kecepatan):
        self.nama = nama
        self.merek_list = merek_list   # sekarang dict: {merek: tarif_per_kg}
        self.tarif_per_kg = tarif_per_kg
        self.kecepatan = kecepatan  # km/jam

    def hitung_harga(self, berat):
        # tidak dipakai lagi (tarif per merek dipakai langsung),
        # tapi biarkan kalau suatu saat mau dipakai lagi
        if self.tarif_per_kg is None:
            return 0
        return berat * self.tarif_per_kg

    def hitung_estimasi_otomatis(self, jarak_km):
        waktu_jam = jarak_km / self.kecepatan

        if waktu_jam < 1:
            return f"{int(waktu_jam * 60)} menit"
        elif waktu_jam < 24:
            return f"{waktu_jam:.1f} jam"
        else:
            hari = waktu_jam // 24
            jam = waktu_jam % 24
            return f"{int(hari)} hari {int(jam)} jam"


class Truck(Transportasi):
    def __init__(self):
        super().__init__(
            "Truck",
            {
                "Hino Ranger FM": 5800,
                "Hino Ranger FL": 5800,
                "Hino Ranger FG": 5500,
                "Hino Dutro": 5000,
                "Isuzu Giga": 5800,
                "Isuzu Elf NLR": 5000,
                "Isuzu Elf NMR": 5000,
                "Isuzu Traga": 4000,
                "Fuso Fighter": 5500,
                "Mitsubishi Colt": 5000,
                "Mercedes Benz Axor": 6000,
                "UD Quester CDE": 5800,
                "UD Kuzer RKE": 5000,
                "UD Quester CWE": 5500,
                "Faw Jh6": 5500,
                "Volvo FH": 6000,
                "Volvo FM": 6000,
                "Scania P": 6250,
                "Scania R": 6500,
                "Scania G": 6000,
                "Scania S": 6500,
                "Toyota Dyna": 5000,
                "Shacman X3000": 5500,
                "Tata Ultra 1014": 4000
            },
            tarif_per_kg=None,   # tidak dipakai lagi
            kecepatan=60
        )


class Kereta(Transportasi):
    def __init__(self):
        super().__init__(
            "Kereta Api",
            {
                "KAI Logistik Cargo": 4200,
                "KAI Parcel": 4000,
                "KAI Cargo Express": 4700,
                "KAI Cargo Reguler": 4100,
                "KAI Freight": 4500
            },
            tarif_per_kg=None,
            kecepatan=80
        )


class Pesawat(Transportasi):
    def __init__(self):
        super().__init__(
            "Pesawat",
            {
                "Garuda Cargo": 16000,
                "Citilink Cargo": 14000,
                "Lion Cargo": 13000,
                "Batik Air Cargo": 15000,
                "Cardig Air": 11000,
                "My Indo Airlines": 12000,
                "Tri-M.G": 10000
            },
            tarif_per_kg=None,
            kecepatan=700
        )


class Kapal(Transportasi):
    def __init__(self):
        super().__init__(
            "Kapal Laut",
            {
                "Pelni Cargo": 2500,
                "Dharma Lautan Utama": 2700,
                "Tanto Intim Line": 2700,
                "Meratus Line": 2700,
                "Temas Line / Temas Shipping": 2700,
                "Samudera Indonesia": 2700,
                "Tanto Subur": 2700,
                "Pertamina International Shipping": 2700,
                "Berlian Laju Tanker": 2700,
                "Waruna Nusa Sentana": 2700,
                "Soechi Lines": 2700,
                "LCT Nusantara": 2700,
                "Maersk Line": 3500,
                "Evergreen Marine": 3500,
                "Hapag-Lloyd": 3300,
                "Wan Hai Lines": 3300,
                "MSC (Mediterranean Shipping Co)": 3300,
                "ONE (Ocean Network Express)": 3300,
                "Arpeni Pratama Ocean Line": 2700,
                "SPIL Cargo": 3000
            },
            tarif_per_kg=None,
            kecepatan=30
        )


# =========================
# GUI APLIKASI
# =========================
class CargoFlowApp:
    def __init__(self, root):
        self.root = root
        self.root.title("CargoFlow Manager - Indonesia")
        self.root.geometry("900x650")
        self.root.resizable(True, True)

        # tema awal (dark / light)
        self.theme = "dark"

        self.transport_options = {
            "Truck": Truck(),
            "Kereta": Kereta(),
            "Pesawat": Pesawat(),
            "Kapal": Kapal(),
        }

        self.riwayat_pengiriman = []
        self.tracking_database = {}

        # status bar text
        self.status_var = tk.StringVar(value="Siap digunakan.")

        self.setup_ui()
        self.update_statusbar()

    # Auto-capitalize tiap kata untuk nama barang
    def capitalize_each_word(self, var):
        text = var.get()
        if text:
            var.set(" ".join(word.capitalize() for word in text.split(" ")))

    # Update pilihan tujuan berdasarkan kota asal (hanya yang ada di JARAK_KOTA)
    def update_tujuan(self, event=None):
        asal = self.cb_asal.get()
        if not asal:
            return

        tujuan_list = set()
        for k1, k2 in JARAK_KOTA.keys():
            if k1 == asal:
                tujuan_list.add(k2)
            elif k2 == asal:
                tujuan_list.add(k1)

        tujuan_list = sorted(tujuan_list)
        self.cb_tujuan.config(values=tujuan_list)

        if tujuan_list:
            self.cb_tujuan.current(0)

    def update_statusbar(self):
        import time
        waktu = time.strftime("%H:%M:%S")
        total = len(self.riwayat_pengiriman)

        self.status_var.set(f"Jam: {waktu}   |   Total Pengiriman: {total}")

        # update setiap 1 detik
        self.root.after(1000, self.update_statusbar)

    # ========================= UI =========================
    def setup_ui(self):
        # --------- pilih warna berdasarkan tema ---------
        theme = self.theme

        if theme == "dark":
            root_bg = "#0f172a"
            main_bg = "#0f172a"
            frame_bg = "#111827"
            title_fg = "#e5e7eb"
            subtitle_fg = "#9ca3af"
            label_fg = "#e5e7eb"
            text_bg = "#020617"
            text_fg = "#e5e7eb"
            status_bg = "#020617"
            status_fg = "#e5e7eb"
        else:  # light
            root_bg = "#e9f2ff"
            main_bg = "#e9f2ff"
            frame_bg = "#e9f2ff"
            title_fg = "#1f3b70"
            subtitle_fg = "#4a5568"
            label_fg = "#000000"
            text_bg = "#fdfdfd"
            text_fg = "#2d3748"
            status_bg = "#edf2f7"
            status_fg = "#1a202c"

        self.root.configure(bg=root_bg)

        # Judul
        title = tk.Label(
            self.root,
            text="CargoFlow Manager",
            font=("Segoe UI", 20, "bold"),
            fg=title_fg,
            bg=root_bg
        )
        title.pack(pady=(10, 0))

        subtitle = tk.Label(
            self.root,
            text="Sistem Pengelolaan Pengiriman Cargo Sederhana",
            font=("Segoe UI", 10),
            fg=subtitle_fg,
            bg=root_bg
        )
        subtitle.pack(pady=(0, 10))

        # Frame utama
        main_frame = tk.Frame(self.root, bg=main_bg)
        main_frame.pack(pady=5, padx=10, fill="both", expand=True)

        # Frame input
        input_frame = tk.LabelFrame(
            main_frame,
            text=" Data Pengiriman ",
            font=("Segoe UI", 10, "bold"),
            bg=frame_bg,
            fg=title_fg,
            bd=2,
            padx=10,
            pady=10
        )
        input_frame.pack(side="top", fill="x", padx=5, pady=5)

        label_opts = {"bg": frame_bg, "fg": label_fg, "font": ("Segoe UI", 9)}
        entry_font = ("Segoe UI", 9)

        # Nama barang
        tk.Label(input_frame, text="Nama Barang:", **label_opts).grid(row=0, column=0, sticky="w", pady=3)
        self.var_barang = tk.StringVar()
        self.ent_barang = tk.Entry(input_frame, textvariable=self.var_barang, width=30, font=entry_font)
        self.ent_barang.grid(row=0, column=1, pady=3, padx=5, sticky="w")
        self.var_barang.trace("w", lambda *args: self.capitalize_each_word(self.var_barang))

        # Berat
        tk.Label(input_frame, text="Berat (kg):", **label_opts).grid(row=1, column=0, sticky="w", pady=3)
        self.ent_berat = tk.Entry(input_frame, width=30, font=entry_font)
        self.ent_berat.grid(row=1, column=1, pady=3, padx=5, sticky="w")

        # Asal
        tk.Label(input_frame, text="Asal:", **label_opts).grid(row=2, column=0, sticky="w", pady=3)
        self.cb_asal = ttk.Combobox(input_frame, values=DAFTAR_KOTA, state="readonly", width=28)
        self.cb_asal.grid(row=2, column=1, pady=3, padx=5, sticky="w")
        self.cb_asal.bind("<<ComboboxSelected>>", self.update_tujuan)

        # Tujuan
        tk.Label(input_frame, text="Tujuan:", **label_opts).grid(row=3, column=0, sticky="w", pady=3)
        self.cb_tujuan = ttk.Combobox(input_frame, state="readonly", width=28)
        self.cb_tujuan.grid(row=3, column=1, pady=3, padx=5, sticky="w")

        # Transportasi
        tk.Label(input_frame, text="Transportasi:", **label_opts).grid(row=4, column=0, sticky="w", pady=3)
        self.cb_transport = ttk.Combobox(
            input_frame,
            values=list(self.transport_options.keys()),
            state="readonly",
            width=28
        )
        self.cb_transport.grid(row=4, column=1, pady=3, padx=5, sticky="w")
        self.cb_transport.bind("<<ComboboxSelected>>", self.update_merek)

        # Label kecil indikator warna transport
        self.lbl_transport_color = tk.Label(
            input_frame,
            text="",
            width=3,
            bg=frame_bg,
            relief="flat"
        )
        self.lbl_transport_color.grid(row=4, column=2, padx=(5, 0), pady=3, sticky="w")

        # Merek
        tk.Label(input_frame, text="Merek Kendaraan:", **label_opts).grid(row=5, column=0, sticky="w", pady=3)
        self.cb_merek = ttk.Combobox(input_frame, state="readonly", width=28)
        self.cb_merek.grid(row=5, column=1, pady=3, padx=5, sticky="w")

        # Tombol
        button_frame = tk.Frame(main_frame, bg=main_bg)
        button_frame.pack(side="top", fill="x", pady=(5, 0))

        self.btn_proses = tk.Button(
            button_frame,
            text="Proses Pengiriman",
            bg="#16a34a",
            fg="white",
            activebackground="#15803d",
            activeforeground="white",
            font=("Segoe UI", 10, "bold"),
            relief="flat",
            padx=10,
            pady=5,
            command=self.proses_pengiriman
        )
        self.btn_proses.pack(side="left", padx=(5, 5), pady=5)

        self.btn_tracking = tk.Button(
            button_frame,
            text="Cek Status Tracking",
            bg="#ea580c",
            fg="white",
            activebackground="#c2410c",
            activeforeground="white",
            font=("Segoe UI", 10, "bold"),
            relief="flat",
            padx=10,
            pady=5,
            command=self.open_tracking_window
        )
        self.btn_tracking.pack(side="left", padx=5, pady=5)

        # Tombol toggle tema
        self.btn_theme = tk.Button(
            button_frame,
            text="Light Mode" if self.theme == "dark" else "Dark Mode",
            bg="#4b5563",
            fg="white",
            activebackground="#374151",
            activeforeground="white",
            font=("Segoe UI", 9, "bold"),
            relief="flat",
            padx=10,
            pady=5,
            command=self.toggle_theme
        )
        self.btn_theme.pack(side="right", padx=5, pady=5)

        # Frame output / riwayat
        output_frame = tk.LabelFrame(
            main_frame,
            text=" Detail & Riwayat Pengiriman ",
            font=("Segoe UI", 10, "bold"),
            bg=frame_bg,
            fg=title_fg,
            bd=2,
            padx=5,
            pady=5
        )
        output_frame.pack(side="top", fill="both", expand=True, padx=5, pady=(8, 5))

        self.output = tk.Text(
            output_frame,
            width=75,
            height=12,
            state="disabled",
            bg=text_bg,
            fg=text_fg,
            font=("Consolas", 9),
            relief="flat",
            padx=8,
            pady=6
        )
        self.output.pack(fill="both", expand=True)

        # ====== STATUS BAR DI BAWAH ======
        self.status_bar = tk.Label(
            self.root,
            textvariable=self.status_var,
            bd=1,
            relief="sunken",
            anchor="w",
            font=("Segoe UI", 9, "bold"),
            bg=status_bg,
            fg=status_fg,
            padx=6,
            pady=3
        )
        self.status_bar.pack(side="bottom", fill="x")

        # setelah UI siap, jika sudah ada riwayat, tampilkan lagi
        self.refresh_output()

    def refresh_output(self):
        """Tampilkan ulang detail & riwayat di Text."""
        if not hasattr(self, "output"):
            return

        self.output.config(state="normal")
        self.output.delete("1.0", tk.END)

        if self.riwayat_pengiriman:
            last = self.riwayat_pengiriman[-1]
            self.output.insert(tk.END, "=== Detail Pengiriman ===\n")
            self.output.insert(tk.END, last + "\n\n")
            self.output.insert(tk.END, "=== Riwayat Pengiriman ===\n")
            for i, r in enumerate(self.riwayat_pengiriman, 1):
                self.output.insert(tk.END, f"{i}. {r}\n\n")

        self.output.config(state="disabled")

    def toggle_theme(self):
        """Ganti tema lalu rebuild UI."""
        self.theme = "light" if self.theme == "dark" else "dark"

        # hapus semua widget lama
        for w in self.root.winfo_children():
            w.destroy()

        # bangun ulang UI dengan tema baru
        self.setup_ui()

    # ========================= LOGIC =========================
    def update_merek(self, event):
        jenis = self.cb_transport.get()
        transport = self.transport_options[jenis]

        # merek_list sekarang dict: {merek: tarif}
        merek_list = list(transport.merek_list.keys())
        self.cb_merek.config(values=merek_list)
        if merek_list:
            self.cb_merek.current(0)

        # update warna indikator transport
        warna = WARNA_TRANSPORT.get(jenis, "#e9f2ff")
        self.lbl_transport_color.config(bg=warna)

    def generate_tracking_code(self):
        letters = ''.join(random.choices(string.ascii_uppercase, k=3))
        numbers = random.randint(100000, 999999)
        return f"ID{letters}{numbers}"

    def proses_pengiriman(self):
        # Validasi berat
        try:
            berat = float(self.ent_berat.get())
            if berat <= 0:
                raise ValueError
        except:
            messagebox.showerror("Error", "Berat harus angka > 0")
            return

        barang = self.var_barang.get().strip()
        if not barang:
            messagebox.showerror("Error", "Nama barang tidak boleh kosong.")
            return

        asal = self.cb_asal.get()
        tujuan = self.cb_tujuan.get()

        if not asal or not tujuan:
            messagebox.showerror("Error", "Silakan pilih kota asal dan tujuan.")
            return

        if not self.cb_transport.get():
            messagebox.showerror("Error", "Silakan pilih jenis transportasi.")
            return

        transport = self.transport_options[self.cb_transport.get()]
        merek = self.cb_merek.get()

        # Cek jarak kota
        jarak = JARAK_KOTA.get((asal, tujuan)) or JARAK_KOTA.get((tujuan, asal))
        if not jarak:
            messagebox.showerror("Error", "Jarak kota tidak ada di database.")
            return

        # Hitung harga + faktor kota (pakai tarif per merek)
        tarif_merek = transport.merek_list[merek]
        harga_dasar = tarif_merek * berat
        faktor_asal = FAKTOR_KOTA.get(asal, 1.0)
        faktor_tujuan = FAKTOR_KOTA.get(tujuan, 1.0)
        faktor_rata2 = (faktor_asal + faktor_tujuan) / 2
        harga = harga_dasar * faktor_rata2

        estimasi_waktu = transport.hitung_estimasi_otomatis(jarak)
        tracking = self.generate_tracking_code()

        data = (
            f"Barang : {barang}\n"
            f"Berat : {berat} kg\n"
            f"Asal → Tujuan : {asal} → {tujuan}\n"
            f"Transportasi : {transport.nama}\n"
            f"Merek : {merek}\n"
            f"Jarak : {jarak} km\n"
            f"Faktor Kota Asal : {faktor_asal:.2f}\n"
            f"Faktor Kota Tujuan : {faktor_tujuan:.2f}\n"
            f"Estimasi Waktu : {estimasi_waktu}\n"
            f"Harga : Rp {harga:,.0f}\n"
            f"Tracking Code : {tracking}"
        )

        self.riwayat_pengiriman.append(data)
        self.tracking_database[tracking] = data

        # Tampilkan di output
        self.refresh_output()

        # update status bar
        self.status_var.set(f"Pengiriman terakhir tersimpan. Tracking Code: {tracking}")

    # ========================= TRACKING =========================
    def open_tracking_window(self):
        win = tk.Toplevel(self.root)
        win.title("Tracking Pengiriman")
        win.geometry("350x200")
        win.configure(bg="#f7fafc")

        tk.Label(win, text="Masukkan Tracking Code:",
                 font=("Segoe UI", 9),
                 bg="#f7fafc").pack(pady=10)
        ent = tk.Entry(win, width=25, font=("Segoe UI", 9))
        ent.pack()

        def cek():
            code = ent.get()
            if code in self.tracking_database:
                messagebox.showinfo("Status", self.tracking_database[code], parent=win)
                self.status_var.set(f"Tracking ditemukan: {code}")
            else:
                messagebox.showerror("Tidak ditemukan", "Kode tidak tersedia.", parent=win)
                self.status_var.set(f"Tracking tidak ditemukan: {code}")

        tk.Button(win, text="Cek Tracking",
                  bg="#3182ce",
                  fg="white",
                  activebackground="#2b6cb0",
                  activeforeground="white",
                  font=("Segoe UI", 9, "bold"),
                  relief="flat",
                  padx=10,
                  pady=5,
                  command=cek).pack(pady=15)


# =========================
# MAIN PROGRAM
# =========================
root = tk.Tk()
app = CargoFlowApp(root)
root.mainloop()
