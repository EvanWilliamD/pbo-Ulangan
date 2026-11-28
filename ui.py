import tkinter as tk
from tkinter import ttk, messagebox
import csv
import os
from models import Reservasi

FILE_CSV = "reservasi.csv"

# Palet Warna Modern
BG_MAIN = "#F8FAFC"
BG_CARD = "#FFFFFF"
BORDER_COLOR = "#E2E8F0"
PRIMARY = "#4F46E5"
PRIMARY_HOVER = "#4338CA"
SECONDARY = "#F1F5F9"
SECONDARY_HOVER = "#E2E8F0"
TEXT_DARK = "#0F172A"
TEXT_MUTED = "#64748B"

# Tipografi
FONT_TITLE = ("Segoe UI", 14, "bold")
FONT_SUB = ("Segoe UI", 9)
FONT_LABEL = ("Segoe UI", 8, "bold")
FONT_INPUT = ("Segoe UI", 9)
FONT_BTN = ("Segoe UI", 9, "bold")
FONT_TABLE_HEAD = ("Segoe UI", 9, "bold")
FONT_TABLE_ROW = ("Segoe UI", 9)


class AplikasiReservasi:
    def __init__(self, root):
        self.root = root
        self.root.title("Reservasi Lapangan Futsal")
        self.root.geometry("760x430")
        self.root.configure(bg=BG_MAIN)
        self.root.resizable(False, False)

        self.atur_style()

        # --- HEADER SLIM ---
        header = tk.Frame(root, bg=BG_MAIN)
        header.pack(fill="x", padx=20, pady=(14, 8))

        tk.Label(
            header, text="Reservasi Lapangan", font=FONT_TITLE,
            bg=BG_MAIN, fg=TEXT_DARK
        ).pack(side="left")

        self.lbl_total = tk.Label(
            header, text="0 Reservasi", font=FONT_SUB,
            bg="#EEF2FF", fg=PRIMARY, padx=10, pady=2
        )
        self.lbl_total.pack(side="right", pady=2)

        # --- CARD FORM INPUT (SLIM HORIZONTAL) ---
        card_form = tk.Frame(
            root, bg=BG_CARD, highlightbackground=BORDER_COLOR,
            highlightthickness=1, padx=14, pady=12
        )
        card_form.pack(fill="x", padx=20, pady=(0, 12))

        fields = [
            ("NAMA PENYEWA", 0),
            ("NO. BOOKING", 1),
            ("TIPE LAPANGAN", 2),
            ("DURASI (JAM)", 3),
        ]

        for label_text, col in fields:
            tk.Label(
                card_form, text=label_text, font=FONT_LABEL,
                bg=BG_CARD, fg=TEXT_MUTED
            ).grid(row=0, column=col, sticky="w", padx=(0, 10), pady=(0, 3))

        self.entry_nama = ttk.Entry(card_form, width=24, font=FONT_INPUT)
        self.entry_nama.grid(row=1, column=0, sticky="ew", padx=(0, 10))

        self.entry_booking = ttk.Entry(card_form, width=16, font=FONT_INPUT)
        self.entry_booking.grid(row=1, column=1, sticky="ew", padx=(0, 10))

        self.combo_lapangan = ttk.Combobox(
            card_form,
            values=["Standar", "Gold", "Premium"],
            width=16,
            font=FONT_INPUT,
            state="readonly"
        )
        self.combo_lapangan.grid(row=1, column=2, sticky="ew", padx=(0, 10))

        self.entry_durasi = ttk.Entry(card_form, width=12, font=FONT_INPUT)
        self.entry_durasi.grid(row=1, column=3, sticky="ew")

        # Baris Tombol Ringkas
        bar_aksi = tk.Frame(card_form, bg=BG_CARD)
        bar_aksi.grid(row=2, column=0, columnspan=4, sticky="e", pady=(10, 0))

        self.btn_reset = tk.Button(
            bar_aksi, text="Reset", font=FONT_BTN,
            bg=SECONDARY, fg=TEXT_DARK, activebackground=SECONDARY_HOVER,
            relief="flat", bd=0, padx=14, pady=5, cursor="hand2",
            command=self.bersihkan_form
        )
        self.btn_reset.pack(side="left", padx=(0, 6))

        self.btn_refresh = tk.Button(
            bar_aksi, text="Refresh", font=FONT_BTN,
            bg=SECONDARY, fg=TEXT_DARK, activebackground=SECONDARY_HOVER,
            relief="flat", bd=0, padx=14, pady=5, cursor="hand2",
            command=self.muat_data_ke_tabel
        )
        self.btn_refresh.pack(side="left", padx=(0, 6))

        self.btn_simpan = tk.Button(
            bar_aksi, text="+ Simpan Reservasi", font=FONT_BTN,
            bg=PRIMARY, fg="white", activebackground=PRIMARY_HOVER,
            activeforeground="white", relief="flat", bd=0,
            padx=16, pady=5, cursor="hand2",
            command=self.tambah_reservasi
        )
        self.btn_simpan.pack(side="left")

        # --- CARD TABEL DATA ---
        card_tabel = tk.Frame(
            root, bg=BG_CARD, highlightbackground=BORDER_COLOR,
            highlightthickness=1, padx=2, pady=2
        )
        card_tabel.pack(fill="both", expand=True, padx=20, pady=(0, 18))

        kolom = ("nama", "nomor_booking", "tipe_lapangan", "durasi")
        self.tree = ttk.Treeview(
            card_tabel, columns=kolom, show="headings",
            style="Modern.Treeview", selectmode="browse"
        )

        self.tree.heading("nama", text="  NAMA PENYEWA", anchor="w")
        self.tree.heading("nomor_booking", text="NO. BOOKING", anchor="center")
        self.tree.heading("tipe_lapangan", text="TIPE LAPANGAN", anchor="center")
        self.tree.heading("durasi", text="DURASI", anchor="center")

        self.tree.column("nama", width=240, anchor="w")
        self.tree.column("nomor_booking", width=150, anchor="center")
        self.tree.column("tipe_lapangan", width=170, anchor="center")
        self.tree.column("durasi", width=120, anchor="center")

        self.tree.tag_configure("odd", background="#FFFFFF")
        self.tree.tag_configure("even", background="#F8FAFC")

        scrollbar = ttk.Scrollbar(card_tabel, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscroll=scrollbar.set)

        self.tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        self.muat_data_ke_tabel()

    def atur_style(self):
        style = ttk.Style()
        style.theme_use("clam")

        style.configure(
            "TEntry", fieldbackground="#F8FAFC", bordercolor=BORDER_COLOR,
            lightcolor=PRIMARY, darkcolor=BORDER_COLOR, padding=(6, 4)
        )
        style.configure(
            "TCombobox", fieldbackground="#F8FAFC", background=SECONDARY,
            bordercolor=BORDER_COLOR, arrowcolor=TEXT_MUTED, padding=(6, 4)
        )

        style.configure(
            "Modern.Treeview",
            background=BG_CARD,
            foreground=TEXT_DARK,
            rowheight=28,
            fieldbackground=BG_CARD,
            borderwidth=0,
            font=FONT_TABLE_ROW
        )
        style.configure(
            "Modern.Treeview.Heading",
            background="#F1F5F9",
            foreground=TEXT_MUTED,
            relief="flat",
            font=FONT_TABLE_HEAD,
            padding=(6, 6)
        )
        style.map(
            "Modern.Treeview",
            background=[("selected", "#EEF2FF")],
            foreground=[("selected", PRIMARY)]
        )
        style.layout("Modern.Treeview", [("Modern.Treeview.treearea", {"sticky": "nswe"})])

    def tambah_reservasi(self):
        nama = self.entry_nama.get().strip()
        nomor_booking = self.entry_booking.get().strip()
        tipe_lapangan = self.combo_lapangan.get().strip()
        durasi = self.entry_durasi.get().strip()

        if not nama or not nomor_booking or not tipe_lapangan or not durasi:
            messagebox.showwarning("Peringatan", "Semua kolom harus diisi!")
            return

        reservasi = Reservasi(nama, nomor_booking, tipe_lapangan, durasi)
        file_exists = os.path.exists(FILE_CSV)

        with open(FILE_CSV, "a", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            if not file_exists:
                writer.writerow(["Nama", "Nomor Booking", "Tipe Lapangan", "Durasi"])
            writer.writerow(reservasi.to_list())

        self.bersihkan_form()
        self.muat_data_ke_tabel()

    def muat_data_ke_tabel(self):
        for item in self.tree.get_children():
            self.tree.delete(item)

        if not os.path.exists(FILE_CSV):
            self.lbl_total.config(text="0 Reservasi")
            return

        total = 0
        with open(FILE_CSV, newline="", encoding="utf-8") as file:
            reader = csv.reader(file)
            next(reader, None)

            for i, row in enumerate(reader):
                if len(row) >= 4:
                    tag = "even" if i % 2 == 0 else "odd"
                    self.tree.insert(
                        "", "end",
                        values=(f"  {row[0]}", row[1], row[2], f"{row[3]} Jam"),
                        tags=(tag,)
                    )
                    total += 1

        self.lbl_total.config(text=f"{total} Reservasi")

    def bersihkan_form(self):
        self.entry_nama.delete(0, tk.END)
        self.entry_booking.delete(0, tk.END)
        self.combo_lapangan.set("")
        self.entry_durasi.delete(0, tk.END)
        self.entry_nama.focus()


if __name__ == "__main__":
    root = tk.Tk()
    app = AplikasiReservasi(root)
    root.mainloop()
