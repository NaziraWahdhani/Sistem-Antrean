import tkinter as tk
from tkinter import ttk, messagebox
from models.diagnosa_model import DiagnosaModel
from dao.diagnosa_dao import DiagnosaDAO
from views.resep import Resep


class Diagnosa:
    def __init__(self, root, id_user=None, nama=None, role=None):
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

        # Inisialisai variabel penyimpan id aktif
        self.id_pendaftaran_aktif = None

        # inisialisasi semua komponen GUI
        self.configure_styles()
        self.layout()
        self.load_antrean_berikutnya()

    # Fungsi untuk menampilkan data antrean pasien berdasarkan id_pendaftaran secra asc
    def load_antrean_berikutnya(self):
        dao = DiagnosaDAO()
        data = dao.get_next_pasien_menunggu()

        if data:
            self.id_pendaftaran_aktif = data[0]

            self.label_no_antrean.config(text=data[1])  # No. Antrean
            self.label_nama_pasien.config(text=data[3])  # Nama Pasien
            self.label_tanggal_kunjungan.config(
                text=data[2])  # Tanggal Kunjungan
            self.label_dokter.config(text=data[4])  # Dokter

            # Ubah status pasien menjadi diperiksa
            dao.update_status(self.id_pendaftaran_aktif, 'Diperiksa')
        else:
            messagebox.showinfo(
                "Informasi", "Semua antrean pasien sudah diperiksa.")

    # Fungsi untuk menyimpan data diagnosa ke database
    def simpan_diagnosa(self):
        # id_pendaftaran = self.entry_no_antrean.get()
        keluhan = self.entry_keluhan.get()
        hasil_pemeriksaan = self.entry_hasil.get()
        nama_diagnosa = self.entry_nama_diagnosa.get()
        catatan = self.entry_catatan.get()
        # Ganti dengan tanggal yang sesuai
        tanggal_diagnosa = self.entry_tanggal_diagnosa.get()

        # Mebuat objek DiagnosaModel
        diagnosa = DiagnosaModel(
            id_diagnosa=None,  # ID akan di-generate oleh database
            # Ganti dengan ID pendaftaran yang sesuai
            id_pendaftaran=self.id_pendaftaran_aktif,
            keluhan=keluhan,
            hasil_pemeriksaann=hasil_pemeriksaan,
            nama_diagnosa=nama_diagnosa,
            catatan=catatan,
            tanggal_diagnosa=tanggal_diagnosa  # Ganti dengan tanggal yang sesuai
        )

        dao = DiagnosaDAO()
        dao.simpan_diagnosa(diagnosa)

        messagebox.showinfo("Berhasil", "Data diagnosa berhasil disimpan!")

        # Mengambil semua widget anak dari root
        for widget in self.root.winfo_children():
            widget.destroy()

        Resep(self.root, id_user=self.id_user, nama=self.nama,
              role=self.role, id_pendaftaran=self.id_pendaftaran_aktif)

    def configure_styles(self):
        style = ttk.Style()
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

    def kembali_dashboard(self):
        for widget in self.root.winfo_children():
            widget.destroy()
        from views.dashboard import Dashboard

        Dashboard(
            self.root,
            id_user=self.id_user,
            nama=self.nama,
            role=self.role,
        )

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
            text="Form Pemeriksaan Pasien",
            font=("Arial", 22, "bold"),
            foreground="#111111",
            background="#F0F0F0"
        )
        judul.pack(pady=(20, 0))

        subjudul = ttk.Label(
            self.root,
            text="Pengelolaan pemeriksaan pasien",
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
        self.label_no_antrean.grid(row=1, column=0, sticky="w", pady=(0, 2))

        ttk.Label(
            frame_pasien, text="Nama Pasien", style="LabelJudulField.TLabel"
        ).grid(row=2, column=0, sticky="w")
        self.label_nama_pasien = ttk.Label(
            frame_pasien, text="-", style="NilaiField.TLabel")
        self.label_nama_pasien.grid(row=3, column=0, sticky="w", pady=(0, 10))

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
        self.label_dokter.grid(row=3, column=1, sticky="w", pady=(0, 10))

        # Frame pembungkus resep dan daftar obat
        frame_konten = ttk.Frame(self.root)
        frame_konten.pack(
            fill="both",
            expand=True,
            padx=60,
            pady=10
        )

        frame_diagnosa = tk.LabelFrame(
            frame_konten,
            bg="#F0F0F0",
            text="Diagnosa",
            font=("Arial", 14, "bold"),
        )
        frame_diagnosa.grid(row=0, column=0, sticky="nsew",
                            padx=(0, 10), pady=10)

        ttk.Label(
            frame_diagnosa, text="Keluhan Pasien", style="LabelJudulField.TLabel"
        ).grid(row=0, column=0, sticky="w", padx=10, pady=(10, 2))
        self.entry_keluhan = ttk.Entry(
            frame_diagnosa, style="Form.TEntry", width=50)
        self.entry_keluhan.grid(
            row=1, column=0, sticky="ew", padx=10, pady=(0, 10))

        ttk.Label(
            frame_diagnosa, text="Hasil Pemeriksaan", style="LabelJudulField.TLabel"
        ).grid(row=0, column=1, sticky="w", padx=10, pady=(10, 2))
        self.entry_hasil = ttk.Entry(
            frame_diagnosa, style="Form.TEntry", width=50)
        self.entry_hasil.grid(
            row=1, column=1, sticky="ew", padx=10, pady=(0, 10))

        ttk.Label(
            frame_diagnosa, text="Tanggal Diagnosa (YYYY-MM-DD)", style="LabelJudulField.TLabel"
        ).grid(row=0, column=2, sticky="w", padx=10, pady=(10, 2))
        self.entry_tanggal_diagnosa = ttk.Entry(
            frame_diagnosa, style="Form.TEntry", width=50)
        self.entry_tanggal_diagnosa.grid(
            row=1, column=2, sticky="ew", padx=10, pady=(0, 10))

        ttk.Label(
            frame_diagnosa, text="Nama Diagnosa", style="LabelJudulField.TLabel"
        ).grid(row=2, column=0, sticky="w", padx=10, pady=(10, 2))
        self.entry_nama_diagnosa = ttk.Entry(
            frame_diagnosa, style="Form.TEntry", width=50)
        self.entry_nama_diagnosa.grid(
            row=3, column=0, sticky="ew", padx=10, pady=(0, 10))

        ttk.Label(
            frame_diagnosa, text="Catatan", style="LabelJudulField.TLabel"
        ).grid(row=2, column=1, sticky="w", padx=10, pady=(10, 2))
        self.entry_catatan = ttk.Entry(
            frame_diagnosa, style="Form.TEntry", width=50)
        self.entry_catatan.grid(
            row=3, column=1, sticky="ew", padx=10, pady=(0, 10))

        # Buat frame pembungkus khusus tombol di row=4, membentang selebar kolom form
        frame_tombol = ttk.Frame(frame_diagnosa)
        # sesuaikan columnspan dengan total kolom form
        frame_tombol.grid(row=4, column=0, columnspan=3, pady=10)

        # Masukkan kedua tombol ke frame_tombol (otomatis terpusat di tengah)
        self.button_simpan = ttk.Button(
            frame_tombol, text="Simpan Diagnosa", style="Button.TButton", command=self.simpan_diagnosa
        )
        self.button_simpan.grid(row=0, column=0, padx=5)


# root = tk.Tk()
# halaman_pemeriksaan = Diagnosa(root)
# halaman_pemeriksaan.layout()
# root.mainloop()
