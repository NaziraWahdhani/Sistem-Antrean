import tkinter as tk
from tkinter import ttk
from dao.dashboard_dao import DashboardDAO


class Dashboard():
    def __init__(self, root, id_user=None, nama=None, role=None):
        self.root = root
        self.id_user = id_user
        self.nama = nama
        self.role = (role or "").strip().lower()

        root.title("Aplikasi Antrean dan Pemeriksaan Pasien")
        root.geometry("1000x700")
        root.state("zoomed")
        root.configure(bg="white")

        self.layout()
        self.tampil_data()

    def layout(self):
        header = tk.Frame(self.root, bg="white")
        header.pack(fill="x", padx=25, pady=20)

        tk.Label(header, text="KLINIK SEHAT",
                 font=("Arial", 20, "bold"), bg="white").pack(anchor="w")

        # Tombol aksi cepat sesuai role
        nav_frame = tk.Frame(header, bg="white")
        nav_frame.pack(side="right")

        if self.role == "dokter":
            ttk.Button(
                nav_frame, text="Mulai Pemeriksaan", command=self.buka_diagnosa
            ).pack(side="left", padx=5)
        elif self.role == "petugas":
            ttk.Button(
                nav_frame, text="Tambah Pasien", command=self.tambah_data_pasien
            ).pack(side="left", padx=5)
            ttk.Button(
                nav_frame, text="Pendaftaran Antrean", command=self.buka_pendaftaran
            ).pack(side="left", padx=5)
        ttk.Button(
            nav_frame, text="Log Out", command=self.logout
        ).pack(side="left", padx=5)

        frame = tk.Frame(self.root, bg="white", padx=25, pady=15)
        frame.pack(fill="both", expand=True, padx=25, pady=10)

        tk.Label(frame, text="Dashboard Admin",
                 font=("Arial", 18, "bold"), bg="white").pack(anchor="w")

        tk.Label(frame, text="Selamat datang di halaman utama klinik",
                 font=("Arial", 11), bg="white").pack(anchor="w", pady=5)

        tk.Label(frame, text="Ringkasan Klinik Hari Ini",
                 font=("Arial", 14, "bold"), bg="white").pack(anchor="w", pady=15)

        frame1 = tk.Frame(frame, bg="white")
        frame1.pack(fill="x")

        kotak1 = tk.Frame(frame1, bg="white", bd=1, relief="solid",
                          padx=20, pady=10)
        kotak1.pack(side="left", expand=True, fill="x", padx=5)

        tk.Label(kotak1, text="Total Pasien",
                 font=("Arial", 11), bg="white").pack()

        self.lbl_total_pasien = tk.Label(kotak1, text="0",
                                         font=("Arial", 20, "bold"), bg="white")
        self.lbl_total_pasien.pack(pady=5)

        kotak2 = tk.Frame(frame1, bg="white", bd=1, relief="solid",
                          padx=20, pady=10)
        kotak2.pack(side="left", expand=True, fill="x", padx=5)

        tk.Label(kotak2, text="Menunggu",
                 font=("Arial", 11), bg="white").pack()

        self.lbl_pasien_menunggu = tk.Label(kotak2, text="0",
                                            font=("Arial", 20, "bold"), bg="white")
        self.lbl_pasien_menunggu.pack(pady=5)

        kotak3 = tk.Frame(frame1, bg="white", bd=1, relief="solid",
                          padx=20, pady=10)
        kotak3.pack(side="left", expand=True, fill="x", padx=5)

        tk.Label(kotak3, text="Selesai",
                 font=("Arial", 11), bg="white").pack()

        self.lbl_pasien_selesai = tk.Label(kotak3, text="0",
                                           font=("Arial", 20, "bold"), bg="white")
        self.lbl_pasien_selesai.pack(pady=5)

        frame2 = tk.Frame(frame, bg="white")
        frame2.pack(fill="both", expand=True, pady=15)

        frame3 = tk.LabelFrame(
            frame2,
            text="Daftar Pasien",
            font=("Arial", 12, "bold"),
            bg="white",
        )
        frame3.pack(side="left", fill="both", expand=True, padx=5)

        kolom_pasien = (
            "nik",
            "nama_pasien",
            "jenis_kelamin",
            "tanggal_lahir",
            "alamat",
            "no_telp",
        )
        self.tabel1 = ttk.Treeview(
            frame3,
            columns=kolom_pasien,
            show="headings",
            height=5,
        )

        self.tabel1.heading("nik", text="NIK")
        self.tabel1.heading("nama_pasien", text="Nama Pasien")
        self.tabel1.heading("jenis_kelamin", text="Jenis Kelamin")
        self.tabel1.heading("tanggal_lahir", text="Tanggal Lahir")
        self.tabel1.heading("alamat", text="Alamat")
        self.tabel1.heading("no_telp", text="No. Telepon")

        self.tabel1.column("nik", width=140, anchor="center")
        self.tabel1.column("nama_pasien", width=150, anchor="w")
        self.tabel1.column("jenis_kelamin", width=100, anchor="center")
        self.tabel1.column("tanggal_lahir", width=110, anchor="center")
        self.tabel1.column("alamat", width=180, anchor="w")
        self.tabel1.column("no_telp", width=120, anchor="center")

        self.tabel1.pack(fill="both", expand=True, padx=5, pady=5)

        frame4 = tk.LabelFrame(frame2, text="Jadwal Dokter",
                               font=("Arial", 12, "bold"), bg="white")
        frame4.pack(side="left", fill="both", expand=True, padx=5)
        self.frame_jadwal_dokter = tk.Frame(frame4, bg="white")
        self.frame_jadwal_dokter.pack(
            fill="both", expand=True, padx=10, pady=10)

        frame5 = tk.LabelFrame(frame, text="Antrean Pasien",
                               font=("Arial", 12, "bold"), bg="white")
        frame5.pack(fill="both", expand=True, pady=5)

        self.tabel2 = ttk.Treeview(frame5,
                                   columns=("Nomor", "Nama", "Status"),
                                   show="headings", height=3)

        self.tabel2.heading("Nomor", text="Nomor Antrean")
        self.tabel2.heading("Nama", text="Nama Pasien")
        self.tabel2.heading("Status", text="Status")

        self.tabel2.column("Nomor", width=150, anchor="center")
        self.tabel2.column("Nama", width=150, anchor="center")
        self.tabel2.column("Status", width=150, anchor="center")

        self.tabel2.pack(fill="both", expand=True, padx=10, pady=10)

        tk.Label(self.root, text="Klinik Sehat",
                 font=("Arial", 10), bg="white").pack(pady=5)

    def tampil_data(self):
        dao = DashboardDAO()
        try:
            total, menunggu, selesai = dao.get_ringkasan_antrean()
            self.lbl_total_pasien.config(text=str(total))
            self.lbl_pasien_menunggu.config(text=str(menunggu))
            self.lbl_pasien_selesai.config(text=str(selesai))

            for item in self.tabel1.get_children():
                self.tabel1.delete(item)

            data_pasien = dao.get_pasien()
            for nik, nama_pasien, jenis_kelamin, tanggal_lahir, alamat, no_telp in data_pasien:
                self.tabel1.insert("", "end", values=(
                    nik, nama_pasien, jenis_kelamin, tanggal_lahir, alamat, no_telp
                ))

            for item in self.tabel2.get_children():
                self.tabel2.delete(item)

            data_antrean = dao.get_daftar_antrean()
            for no_antrean, nama_pasien, status in data_antrean:
                self.tabel2.insert("", "end", values=(
                    no_antrean, nama_pasien, status))

            jadwal_dokter = dao.get_jadwal_dokter()
            if jadwal_dokter:
                for nama, jadwal_praktik in jadwal_dokter:
                    teks_jadwal = f"{nama} | {jadwal_praktik or 'Jadwal belum diatur'}"
                    tk.Label(
                        self.frame_jadwal_dokter,
                        text=teks_jadwal,
                        bg="white",
                        font=("Arial", 11),
                    ).pack(pady=10)
            else:
                tk.Label(
                    self.frame_jadwal_dokter,
                    text="Belum ada data jadwal dokter.",
                    bg="white",
                    font=("Arial", 11),
                ).pack(pady=10)

        except Exception as e:
            print("Gagal mengambil data:", e)
        finally:
            dao.tutup_koneksi()

    def buka_diagnosa(self):
        for widget in self.root.winfo_children():
            widget.destroy()
        from views.diagnosa import Diagnosa
        Diagnosa(self.root, id_user=self.id_user,
                 nama=self.nama, role=self.role)

    def buka_pendaftaran(self):
        for widget in self.root.winfo_children():
            widget.destroy()
        from views.pendaftaran import Pendaftaran
        Pendaftaran(self.root, id_user=self.id_user,
                    nama=self.nama, role=self.role)

    def tambah_data_pasien(self):
        for widget in self.root.winfo_children():
            widget.destroy()
        from views.pasien import Pasien
        Pasien(self.root, id_user=self.id_user, nama=self.nama, role=self.role)

    def logout(self):
        for widget in self.root.winfo_children():
            widget.destroy()
        from views.login import Login
        Login(self.root)
