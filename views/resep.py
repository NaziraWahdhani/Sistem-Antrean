import tkinter as tk
from tkinter import ttk, messagebox
from models.resep_model import ResepModel
from dao.resep_dao import ResepDAO
from models.obat_model import ObatModel
from dao.obat_dao import ObatDAO


class Resep:
    def __init__(self, root, id_user=None, nama=None, role=None, id_pendaftaran=None):
        self.root = root
        self.id_user = id_user
        self.nama = nama
        self.role = (role or "").strip().lower()

        self.root.title("Aplikasi Antrean dan Pemeriksaan Pasien")
        self.root.geometry("1440x900")
        self.root.configure(bg="#F0F0F0")

        # Style untuk ttk
        self.style = ttk.Style()
        self.style.theme_use('clam')

        self.configure_styles()
        self.id_pendaftaran = id_pendaftaran
        self.id_diagnosa = None
        self.list_resep_sementara = []
        self.layout()
        self.load_antrean_berikutnya()

    def configure_styles(self):
        style = ttk.Style()

        self.style.configure(
            "TFrame",
            background="#F0F0F0"
        )

        self.style.configure(
            "TLabelframe",
            background="#F0F0F0",
        )

        self.style.configure(
            "Tlabelframe.TLabel",
            font=("Arial", 14, "bold"),
            background="#F0F0F0",
            foreground="#111111"
        )

        self.style.configure(
            "LabelJudulField.TLabel",
            background="#F0F0F0",
            font=("Arial", 10, "bold"),
            foreground="#666666",
        )
        self.style.configure(
            "NilaiField.TLabel",
            background="#F0F0F0",
            font=("Arial", 12, "bold"),
            foreground="#111111",
        )

        # style untuk entry form
        style.configure("Form.TEntry", padding=5,
                        relief="flat", font=("Arial", 12))
        style.configure("Form.Ket.TEntry", padding=10,
                        relief="flat", font=("Arial", 12))

        # style untuk button
        style.configure("Button.TButton", font=("Arial", 10, "bold"),
                        background="#1B5E20", foreground="#FFFFFF", padding=5)
        self.style.map(
            "Button.TButton",
            background=[("active", "#2E7D32"), ("pressed", "#144718")],
            foreground=[("disabled", "#A5D6A7")],
        )

    def tampilkan_data_obat(self):
        dao = ObatDAO()
        data = dao.get_data_obat()

        self.map_obat = {}
        daftar_obat = []
        if data:
            for row in data:
                id_obat = row[0]
                nama_obat = row[1]
                self.map_obat[nama_obat] = id_obat
                daftar_obat.append(nama_obat)

        return daftar_obat

    def tambah_obat_ke_tabel(self):
        nama_obat = self.combo_obat.get().strip()
        dosis = self.entry_dosis.get().strip()
        jumlah_str = self.entry_jumlah.get()
        aturan_pakai = self.entry_aturan.get().strip()

        if not nama_obat or nama_obat == "Pilih Obat":
            messagebox.showwarning(
                "Peringatan", "Silakan pilih nama obat terlebih dahulu.")
            return

        if not dosis or not jumlah_str or not aturan_pakai:
            messagebox.showwarning(
                "Peringatan", "Dosis, jumlah, dan aturan pakai wajib diisi.")
            return

        jumlah = int(jumlah_str)
        if jumlah <= 0:
            messagebox.showwarning(
                "Peringatan", "Jumlah obat harus berupa angka lebih dari 0.")
            return

        id_obat = self.map_obat.get(nama_obat)
        if id_obat is None:
            messagebox.showerror("Error", "ID obat tidak ditemukan.")
            return

        item = {
            "id_obat": id_obat,
            "nama_obat": nama_obat,
            "dosis": dosis,
            "jumlah": jumlah,
            "aturan_pakai": aturan_pakai,
        }
        self.list_resep_sementara.append(item)

        self.tree_obat.insert(
            "",
            "end",
            values=(nama_obat, dosis, jumlah, aturan_pakai)
        )

        # Reset input field
        self.combo_obat.set("Pilih Obat")
        self.entry_dosis.delete(0, "end")
        self.entry_jumlah.delete(0, "end")
        self.entry_aturan.delete(0, "end")

    def load_antrean_berikutnya(self):
        if not self.id_pendaftaran:
            return

        dao = ResepDAO()
        data = dao.get_next_pasien_periksa(self.id_pendaftaran)

        if data:
            self.id_pendaftaran = data[0]
            self.label_no_antrean.config(text=data[1])
            self.label_tanggal_kunjungan.config(text=data[2])
            self.label_nama_pasien.config(text=data[3])
            self.label_dokter.config(text=data[4])
            self.label_diagnosa.config(text=data[5])
            self.id_diagnosa = data[6]

            dao.update_status(self.id_pendaftaran, "Selesai")

    def simpan_resep(self):
        if not self.list_resep_sementara:
            messagebox.showwarning(
                "Peringatan", "Belum ada obat yang ditambahkan ke daftar resep.")
            return

        if not getattr(self, "id_diagnosa", None):
            messagebox.showwarning(
                "Peringatan", "Data diagnosa pasien belum ditemukan.")
            return

        dao = ResepDAO()

        try:
            for item in self.list_resep_sementara:
                resep_model = ResepModel(
                    id_resep=None,
                    id_diagnosa=self.id_diagnosa,
                    id_obat=item["id_obat"],
                    dosis=item["dosis"],
                    aturan_pakai=item["aturan_pakai"],
                    jumlah_obat=item["jumlah"],
                )
                dao.simpan_resep(resep_model)

            messagebox.showinfo(
                "Sukses", "Resep obat berhasil disimpan ke database.")

            # Bersihkan list sementara dan tabel Treeview
            self.list_resep_sementara.clear()
            for row_id in self.tree_obat.get_children():
                self.tree_obat.delete(row_id)

        except Exception as e:
            messagebox.showerror(
                "Gagal", f"Terjadi kesalahan saat menyimpan resep:\n{e}")

    def bersihkan_resep(self):
        self.combo_obat.set("Pilih Obat")
        self.entry_dosis.delete(0, "end")
        self.entry_jumlah.delete(0, "end")
        self.entry_aturan.delete(0, "end")

        self.list_resep_sementara.clear()
        for row_id in self.tree_obat.get_children():
            self.tree_obat.delete(row_id)

    def kembali_dashboard(self):
        for widget in self.root.winfo_children():
            widget.destroy()
        from views.dashboard import Dashboard

        Dashboard(
            self.root, id_user=self.id_user, nama=self.nama, role=self.role
        )
        
    def pasang_placeholder(self, entry, teks_contoh):
        entry.insert(0, teks_contoh)
        entry.configure(foreground="#888888")

        def on_focus_in(_event):
            if entry.get() == teks_contoh and str(entry.cget("foreground")) == "#888888":
                entry.delete(0, "end")
                entry.configure(foreground="#111111")

        def on_focus_out(_event):
            if not entry.get().strip():
                entry.insert(0, teks_contoh)
                entry.configure(foreground="#888888")

        entry.bind("<FocusIn>", on_focus_in)
        entry.bind("<FocusOut>", on_focus_out)

    def layout(self):
        frame_top = ttk.Frame(self.root)
        frame_top.pack(fill="x", padx=60, pady=(15, 0))

        self.btn_kembali = ttk.Button(
            frame_top,
            text="Kembali ke Dashboard",
            style="Button.TButton",
            command=self.kembali_dashboard,
        )
        self.btn_kembali.pack(side="right")
        
        judul = ttk.Label(
            self.root,
            text="Form Resep Obat",
            font=("Arial", 22, "bold"),
            foreground="#111111",
            background="#F0F0F0"
        )
        judul.pack(pady=(20, 0))

        subjudul = ttk.Label(
            self.root,
            text="Pengelolaan resep obat pasien",
            font=("Arial", 12),
            foreground="#666666",
            background="#F0F0F0"
        )
        subjudul.pack(pady=(0, 20))

        # Informasi Pasien
        frame_pasien = tk.LabelFrame(
            self.root,
            bg="#F0F0F0",
            text="Informasi Pasien",
            font=("Arial", 14, "bold"),
        )
        frame_pasien.pack(
            fill="x",
            padx=60,
            pady=10
        )

        # Struktur 5 kolom agar konten berada di tengah dengan gap yang lega
        # Spacer kiri (mendorong ke tengah)
        frame_pasien.columnconfigure(0, weight=1)
        frame_pasien.columnconfigure(1, minsize=250)   # Kolom isi kiri
        frame_pasien.columnconfigure(2, minsize=180)   # Gap tengah antar kolom
        frame_pasien.columnconfigure(3, minsize=250)   # Kolom isi kanan
        # Spacer kanan (mendorong ke tengah)
        frame_pasien.columnconfigure(4, weight=1)

        # Informasi Pasien
        ttk.Label(
            frame_pasien, text="No. Antrean", style="LabelJudulField.TLabel"
        ).grid(row=0, column=0, sticky="w")
        self.label_no_antrean = ttk.Label(
            frame_pasien, text="-", style="NilaiField.TLabel")
        self.label_no_antrean.grid(
            row=1, column=0, sticky="w", pady=(0, 2)
        )

        ttk.Label(
            frame_pasien, text="Nama Pasien", style="LabelJudulField.TLabel"
        ).grid(row=2, column=0, sticky="w")
        self.label_nama_pasien = ttk.Label(
            frame_pasien, text="-", style="NilaiField.TLabel")
        self.label_nama_pasien.grid(
            row=3, column=0, sticky="w", pady=(0, 10)
        )

        ttk.Label(
            frame_pasien, text="Diagnosa", style="LabelJudulField.TLabel"
        ).grid(row=4, column=0, sticky="w")
        self.label_diagnosa = ttk.Label(
            frame_pasien, text="-", style="NilaiField.TLabel")
        self.label_diagnosa.grid(
            row=5, column=0, sticky="w", pady=(0, 10)
        )

        ttk.Label(
            frame_pasien, text="Tanggal Kunjungan", style="LabelJudulField.TLabel"
        ).grid(row=0, column=1, sticky="w")
        self.label_tanggal_kunjungan = ttk.Label(
            frame_pasien, text="-", style="NilaiField.TLabel")
        self.label_tanggal_kunjungan.grid(
            row=1, column=1, sticky="w", pady=(0, 10))

        ttk.Label(
            frame_pasien, text="Dokter", style="LabelJudulField.TLabel"
        ).grid(row=2, column=1, sticky="w")
        self.label_dokter = ttk.Label(
            frame_pasien, text="-", style="NilaiField.TLabel")
        self.label_dokter.grid(
            row=3, column=1, sticky="w", pady=(0, 10))

        # Frame pembungkus resep dan daftar obat
        frame_konten = ttk.Frame(self.root)
        frame_konten.pack(
            fill="both",
            expand=True,
            padx=60,
            pady=10
        )

        # Mengatur kolom agar terbagi dua
        frame_konten.columnconfigure(0, weight=1)
        frame_konten.columnconfigure(1, weight=1)

        frame_resep = tk.LabelFrame(
            frame_konten,
            bg="#F0F0F0",
            text="Input resep obat",
            font=("Arial", 14, "bold"),
        )
        frame_resep.grid(
            row=0,
            column=0,
            sticky="nsew",
            padx=(0, 10),
            pady=10
        )
        frame_resep.columnconfigure(0, weight=1)
        frame_resep.columnconfigure(1, weight=1)

        ttk.Label(
            frame_resep, text="Nama Obat", style="LabelJudulField.TLabel"
        ).grid(row=0, column=0, sticky="w", padx=15)
        self.combo_obat = ttk.Combobox(
            frame_resep, width=40, values=self.tampilkan_data_obat(), state="readonly",
        )
        self.combo_obat.set("Pilih Obat")
        self.combo_obat.grid(row=1, column=0, sticky="w",
                             pady=(0, 10,), padx=15)

        ttk.Label(frame_resep, text="Dosis", style="LabelJudulField.TLabel").grid(
            row=0, column=1, sticky="w")
        self.entry_dosis = ttk.Entry(
            frame_resep, width=40, style="Form.TEntry")
        self.entry_dosis.grid(row=1, column=1, sticky="w", pady=(0, 10))
        self.pasang_placeholder(self.entry_dosis, "Contoh: 500 mg")

        ttk.Label(
            frame_resep, text="Jumlah", style="LabelJudulField.TLabel"
        ).grid(row=3, column=0, sticky="w", padx=15)
        self.entry_jumlah = ttk.Entry(
            frame_resep, width=40, style="Form.TEntry")
        self.entry_jumlah.grid(
            row=4, column=0, sticky="w", pady=(0, 10), padx=15
        )
        self.pasang_placeholder(self.entry_jumlah, "Contoh: 10")

        ttk.Label(
            frame_resep, text="Aturan Pakai", style="LabelJudulField.TLabel"
        ).grid(row=3, column=1, sticky="w")
        self.entry_aturan = ttk.Entry(
            frame_resep, width=40, style="Form.TEntry")
        self.entry_aturan.grid(
            row=4, column=1, sticky="w", pady=(0, 10)
        )
        self.pasang_placeholder(self.entry_aturan, "Contoh: 3x1 sesudah makan")

        # Tombol Tambah Obat
        self.btn_tambah = ttk.Button(
            frame_resep, text="Tambah Obat", style="Button.TButton"
        )
        self.btn_tambah.configure(command=self.tambah_obat_ke_tabel)
        self.btn_tambah.grid(row=5, column=0, sticky="e", pady=(0, 10), padx=0)

        frame_obat = tk.LabelFrame(
            frame_konten,
            background="#F0F0F0",
            text="Daftar Obat yang diresepkan",
            font=("Arial", 14, "bold")
        )
        frame_obat.grid(
            row=0, column=1, sticky="nsew", padx=(10, 0), pady=10
        )

        kolom = ("nama_obat", "dosis", "jumlah", "aturan_pakai")
        self.tree_obat = ttk.Treeview(
            frame_obat, columns=kolom, show="headings", height=4)
        self.tree_obat.heading("nama_obat", text="Nama Obat", anchor="w")
        self.tree_obat.heading("dosis", text="Dosis", anchor="w")
        self.tree_obat.heading("aturan_pakai", text="Jumlah", anchor="w")
        self.tree_obat.heading("jumlah", text="Aturan Pakai", anchor="w")

        self.tree_obat.column("nama_obat", anchor="w", width=250)
        self.tree_obat.column("dosis", anchor="w", width=100)
        self.tree_obat.column("aturan_pakai", anchor="w", width=125)
        self.tree_obat.column("jumlah", anchor="w", width=250)

        self.tree_obat.grid(row=0, column=0, columnspan=2, sticky="nsew")

        # Tombol bersihkan resep
        self.btn_bersihkan = ttk.Button(
            frame_obat, text="Bersihkan", style="Button.TButton", command=self.bersihkan_resep
        )
        self.btn_bersihkan.grid(
            row=2, column=0, sticky="e", pady=(5, 10), padx=0)

        # Tombol Simpan resep
        self.btn_simpan_resep = ttk.Button(
            frame_obat, text="Simpan Resep", style="Button.TButton",  command=self.simpan_resep
        )
        self.btn_simpan_resep.grid(
            row=2, column=1, sticky="w", pady=(5, 10), padx=0)


