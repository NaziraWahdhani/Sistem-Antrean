import tkinter as tk
from tkinter import ttk, messagebox
from dao.pasien_dao import PasienDAO
from models.pasien_model import PasienModel
from datetime import datetime

class Pasien:
    def __init__(self, root, id_user=None, nama=None, role=None):
        self.root = root
        self.id_user = id_user
        self.nama = nama
        self.role = (role or "").strip().lower()
        self.nik_lama = None

        self.root.title("Data Pasien Klinik")
        self.root.geometry("1280x900")
        try:
            self.root.state("zoomed")
        except tk.TclError:
            self.root.attributes("-zoomed", True)
        self.root.configure(bg="#F2F2F2")

        self.layout()
        self.tampil_data()

    def layout(self):
        # Header
        header = tk.Frame(self.root, bg="#F2F2F2")
        header.pack(fill="x", padx=25, pady=(15, 10))

        judul_box = tk.Frame(header, bg="#F2F2F2")
        judul_box.pack(side="left")

        tk.Label(
            judul_box,
            text="DATA PASIEN KLINIK",
            font=("Arial", 22, "bold"),
            bg="#F2F2F2",
            fg="#173B57",
        ).pack(anchor="w")

        tk.Label(
            judul_box,
            text="Sistem Informasi Pendaftaran dan Pemeriksaan Pasien",
            font=("Arial", 11),
            bg="#F2F2F2",
            fg="#555555",
        ).pack(anchor="w")

        btn_nav = tk.Frame(header, bg="#F2F2F2")
        btn_nav.pack(side="right")

        ttk.Button(
            btn_nav, text="Ke Pendaftaran", command=self.buka_pendaftaran
        ).pack(side="left", padx=5)
        ttk.Button(
            btn_nav, text="Kembali ke Dashboard", command=self.kembali_dashboard
        ).pack(side="left", padx=5)

        # Frame utama
        frame_utama = tk.Frame(
            self.root, bg="white", bd=1, relief="solid", padx=20, pady=15
        )
        frame_utama.pack(fill="both", expand=True, padx=25, pady=(0, 20))

        # Bagian atas: Form input (kiri) & Cari pasien (kanan)
        atas = tk.Frame(frame_utama, bg="white")
        atas.pack(fill="x", pady=(0, 15))
        atas.columnconfigure(0, weight=1)
        atas.columnconfigure(1, weight=1)

        # Form Data Pasien
        form_frame = tk.LabelFrame(
            atas,
            text="Form Data Pasien",
            font=("Arial", 14, "bold"),
            bg="white",
            fg="#173B57",
            padx=15,
            pady=12,
        )
        form_frame.grid(row=0, column=0, sticky="nsew", padx=(0, 10))
        form_frame.columnconfigure(1, weight=1)

        ttk.Label(form_frame, text="NIK").grid(row=0, column=0, sticky="w", pady=6)
        self.entry_nik = ttk.Entry(form_frame)
        self.entry_nik.grid(row=0, column=1, sticky="ew", padx=(10, 0), pady=6)

        ttk.Label(form_frame, text="Nama Pasien").grid(row=1, column=0, sticky="w", pady=6)
        self.entry_nama = ttk.Entry(form_frame)
        self.entry_nama.grid(row=1, column=1, sticky="ew", padx=(10, 0), pady=6)

        ttk.Label(form_frame, text="Tanggal Lahir (YYYY-MM-DD)").grid(
            row=2, column=0, sticky="w", pady=6
        )
        self.entry_tanggal = ttk.Entry(form_frame)
        self.entry_tanggal.grid(row=2, column=1, sticky="ew", padx=(10, 0), pady=6)
        
        ttk.Label(form_frame, text="Alamat").grid(row=3, column=0, sticky="w", pady=6)
        self.entry_alamat = ttk.Entry(form_frame)
        self.entry_alamat.grid(row=3, column=1, sticky="ew", padx=(10, 0), pady=6)

        ttk.Label(form_frame, text="No. Telepon").grid(row=4, column=0, sticky="w", pady=6)
        self.entry_telepon = ttk.Entry(form_frame)
        self.entry_telepon.grid(row=4, column=1, sticky="ew", padx=(10, 0), pady=6)

        ttk.Label(form_frame, text="Jenis Kelamin").grid(row=5, column=0, sticky="w", pady=6)
        self.jenis_kelamin = tk.StringVar(value="Perempuan")
        jk_frame = tk.Frame(form_frame, bg="white")
        jk_frame.grid(row=5, column=1, sticky="w", padx=(10, 0), pady=6)

        tk.Radiobutton(
            jk_frame,
            text="Laki-laki",
            variable=self.jenis_kelamin,
            value="Laki-laki",
            bg="white",
        ).pack(side="left", padx=(0, 15))
        tk.Radiobutton(
            jk_frame,
            text="Perempuan",
            variable=self.jenis_kelamin,
            value="Perempuan",
            bg="white",
        ).pack(side="left")

        aksi_frame = tk.Frame(form_frame, bg="white")
        aksi_frame.grid(row=6, column=0, columnspan=2, sticky="w", pady=(12, 0))

        tk.Button(
            aksi_frame, text="Simpan", width=13, command=self.simpan_data
        ).pack(side="left", padx=(0, 8))
        tk.Button(
            aksi_frame, text="Edit", width=13, command=self.edit_data
        ).pack(side="left", padx=(0, 8))
        tk.Button(
            aksi_frame, text="Hapus", width=13, command=self.hapus_data
        ).pack(side="left", padx=(0, 8))
        tk.Button(
            aksi_frame, text="Bersihkan", width=13, command=self.bersihkan_data
        ).pack(side="left")

        # Cari Data Pasien
        cari_frame = tk.LabelFrame(
            atas,
            text="Cari Data Pasien",
            font=("Arial", 14, "bold"),
            bg="white",
            fg="#173B57",
            padx=15,
            pady=12,
        )
        cari_frame.grid(row=0, column=1, sticky="nsew", padx=(10, 0))
        cari_frame.columnconfigure(1, weight=1)

        ttk.Label(cari_frame, text="Masukkan NIK Pasien").grid(
            row=0, column=0, sticky="w", pady=6
        )
        self.entry_cari = ttk.Entry(cari_frame)
        self.entry_cari.grid(row=0, column=1, sticky="ew", padx=10, pady=6)
        tk.Button(
            cari_frame, text="Cari", width=12, command=self.cari_data
        ).grid(row=0, column=2, pady=6)

        tk.Label(
            cari_frame,
            text="Informasi Data Pasien",
            font=("Arial", 12, "bold"),
            bg="white",
        ).grid(row=1, column=0, columnspan=3, sticky="w", pady=(12, 6))

        self.hasil_nama = tk.StringVar()
        self.hasil_tanggal = tk.StringVar()
        self.hasil_alamat = tk.StringVar()
        self.hasil_telepon = tk.StringVar()
        self.hasil_jk = tk.StringVar()

        info_rows = [
            ("Nama Pasien", self.hasil_nama),
            ("Tanggal Lahir", self.hasil_tanggal),
            ("Alamat", self.hasil_alamat),
            ("No. Telepon", self.hasil_telepon),
            ("Jenis Kelamin", self.hasil_jk),
        ]

        for idx, (label_teks, var_nilai) in enumerate(info_rows, start=2):
            ttk.Label(cari_frame, text=label_teks).grid(
                row=idx, column=0, sticky="w", pady=3
            )
            ttk.Label(cari_frame, text=":").grid(
                row=idx, column=1, sticky="w", padx=(6, 0), pady=3
            )
            ttk.Label(cari_frame, textvariable=var_nilai).grid(
                row=idx, column=1, sticky="w", padx=(20, 0), pady=3
            )

        tk.Button(
            cari_frame,
            text="Bersihkan Hasil",
            width=18,
            command=self.bersihkan_hasil,
        ).grid(row=8, column=0, columnspan=3, sticky="w", pady=(12, 0))

        # Bagian bawah: Tabel daftar pasien
        frame_daftar = tk.LabelFrame(
            frame_utama,
            text="Daftar Data Pasien",
            font=("Arial", 14, "bold"),
            bg="white",
            bd=1,
            relief="solid",
            padx=10,
            pady=10,
        )
        frame_daftar.pack(fill="both", expand=True)

        kolom = ("nik", "nama", "tanggal", "alamat", "telepon", "jenis_kelamin")
        self.tabel_pasien = ttk.Treeview(
            frame_daftar, columns=kolom, show="headings"
        )

        headings = {
            "nik": ("NIK", 160),
            "nama": ("Nama Pasien", 200),
            "tanggal": ("Tanggal Lahir", 140),
            "alamat": ("Alamat", 260),
            "telepon": ("No. Telepon", 160),
            "jenis_kelamin": ("Jenis Kelamin", 140),
        }
        for col, (teks, lebar) in headings.items():
            self.tabel_pasien.heading(col, text=teks)
            self.tabel_pasien.column(col, width=lebar, anchor="w")

        scrollbar = ttk.Scrollbar(
            frame_daftar, orient="vertical", command=self.tabel_pasien.yview
        )
        self.tabel_pasien.configure(yscrollcommand=scrollbar.set)

        self.tabel_pasien.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
    def tampil_data(self):
        dao = PasienDAO()
        try:
            for item in self.tabel_pasien.get_children():
                self.tabel_pasien.delete(item)

            for row in dao.tampil_data():
                self.tabel_pasien.insert("", tk.END, values=row)
        except Exception as e:
            messagebox.showerror("Error", f"Gagal memuat data pasien: {e}")
        # finally:
        #     dao.tutup_koneksi()

    def simpan_data(self):
        nik = self.entry_nik.get().strip()
        nama_pasien = self.entry_nama.get().strip()
        tanggal_lahir = self.entry_tanggal.get().strip()
        alamat = self.entry_alamat.get().strip()
        no_telp = self.entry_telepon.get().strip()
        jenis_kelamin = self.jenis_kelamin.get().strip()

        if not nik or not nama_pasien:
            messagebox.showwarning("Peringatan", "NIK dan Nama Pasien wajib diisi!")
            return
        
        if not (len(nik) == 16 and nik.isdigit()):
            messagebox.showwarning("Peringatan", "NIK harus terdiri dari 16 digit angka!")
            return

        # 2. Validasi format tanggal lahir YYYY/MM/DD
        if not self.entry_tanggal:
            messagebox.showwarning("Peringatan", "Tanggal lahir wajib diisi (format: YYYY-MM-DD)!")
            return


        pasien = PasienModel(
            id_pasien=None,
            nik=nik,
            nama_pasien=nama_pasien,
            tanggal_lahir=tanggal_lahir,
            alamat=alamat,
            no_telp=no_telp,
            jenis_kelamin=jenis_kelamin,
        )

        dao = PasienDAO()
        try:
            dao.simpan_data(pasien)
            messagebox.showinfo("Informasi", "Data pasien berhasil disimpan")
            self.tampil_data()
            self.bersihkan_data()
        except Exception as e:
            messagebox.showerror("Error", f"Gagal menyimpan data pasien: {e}")

    def cari_data(self):
        nik_cari = self.entry_cari.get().strip()
        if not nik_cari:
            messagebox.showwarning("Peringatan", "Masukkan NIK pasien terlebih dahulu!")
            return

        dao = PasienDAO()
        try:
            hasil = dao.cari_by_nik(nik_cari)
            if hasil:
                self.nik_lama = hasil[0]

                self.entry_nik.delete(0, tk.END)
                self.entry_nik.insert(0, hasil[0])

                self.entry_nama.delete(0, tk.END)
                self.entry_nama.insert(0, hasil[1])

                self.entry_tanggal.delete(0, tk.END)
                self.entry_tanggal.insert(0, str(hasil[2]))

                self.entry_alamat.delete(0, tk.END)
                self.entry_alamat.insert(0, hasil[3])

                self.entry_telepon.delete(0, tk.END)
                self.entry_telepon.insert(0, hasil[4])

                self.jenis_kelamin.set(hasil[5])

                self.hasil_nama.set(str(hasil[1]))
                self.hasil_tanggal.set(str(hasil[2]))
                self.hasil_alamat.set(str(hasil[3]))
                self.hasil_telepon.set(str(hasil[4]))
                self.hasil_jk.set(str(hasil[5]))

                messagebox.showinfo("Informasi", "Data pasien ditemukan")
            else:
                self.nik_lama = None
                self.hasil_nama.set("")
                self.hasil_tanggal.set("")
                self.hasil_alamat.set("")
                self.hasil_telepon.set("")
                self.hasil_jk.set("")
                messagebox.showwarning("Peringatan", "Data pasien tidak ditemukan")
        except Exception as e:
            messagebox.showerror("Error", f"Gagal mencari data pasien: {e}")
        finally:
            dao.tutup_koneksi()

    def edit_data(self):
        if self.nik_lama is None:
            messagebox.showwarning("Peringatan", "Cari data terlebih dahulu")
            return

        nik = self.entry_nik.get().strip()
        nama_pasien = self.entry_nama.get().strip()
        tanggal_lahir = self.entry_tanggal.get().strip()
        alamat = self.entry_alamat.get().strip()
        no_telp = self.entry_telepon.get().strip()
        jenis_kelamin = self.jenis_kelamin.get().strip()

        if not nik or not nama_pasien:
            messagebox.showwarning("Peringatan", "NIK dan Nama Pasien wajib diisi!")
            return

        pasien = PasienModel(
            id_pasien=None,
            nik=nik,
            nama_pasien=nama_pasien,
            tanggal_lahir=tanggal_lahir,
            alamat=alamat,
            no_telp=no_telp,
            jenis_kelamin=jenis_kelamin,
        )

        dao = PasienDAO()
        try:
            dao.edit_data(pasien, self.nik_lama)
            messagebox.showinfo("Informasi", "Data pasien berhasil diubah")
            self.nik_lama = None
            self.tampil_data()
            self.bersihkan_data()
            self.bersihkan_hasil()
        except Exception as e:
            messagebox.showerror("Error", f"Gagal mengubah data pasien: {e}")
        finally:
            dao.tutup_koneksi()

    def hapus_data(self):
        if self.nik_lama is None:
            messagebox.showwarning("Peringatan", "Cari data terlebih dahulu")
            return

        if messagebox.askyesno("Konfirmasi", "Apakah kamu yakin ingin menghapus data ini?"):
            dao = PasienDAO()
            try:
                dao.hapus_pasien_by_nik(self.nik_lama)
                messagebox.showinfo("Informasi", "Data pasien berhasil dihapus")
                self.nik_lama = None
                self.tampil_data()
                self.bersihkan_data()
                self.bersihkan_hasil()
            except Exception as e:
                messagebox.showerror("Error", f"Gagal menghapus data pasien: {e}")
            finally:
                dao.tutup_koneksi()

    def bersihkan_data(self):
        self.entry_nik.delete(0, tk.END)
        self.entry_nama.delete(0, tk.END)
        self.entry_tanggal.delete(0, tk.END)
        self.entry_alamat.delete(0, tk.END)
        self.entry_telepon.delete(0, tk.END)
        self.jenis_kelamin.set("Perempuan")
        self.nik_lama = None

    def bersihkan_hasil(self):
        self.entry_cari.delete(0, tk.END)
        self.hasil_nama.set("")
        self.hasil_tanggal.set("")
        self.hasil_alamat.set("")
        self.hasil_telepon.set("")
        self.hasil_jk.set("")
        self.nik_lama = None

    def buka_pendaftaran(self):
        for widget in self.root.winfo_children():
            widget.destroy()
        from views.pendaftaran import Pendaftaran

        Pendaftaran(
            self.root, id_user=self.id_user, nama=self.nama, role=self.role
        )

    def kembali_dashboard(self):
        for widget in self.root.winfo_children():
            widget.destroy()
        from views.dashboard import Dashboard

        Dashboard(
            self.root, id_user=self.id_user, nama=self.nama, role=self.role
        )
