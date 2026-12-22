import tkinter as tk
from tkinter import ttk, messagebox
from dao.pendaftaran_dao import PendaftaranDAO
from models.pendaftaran_model import PendaftaranModel


class Pendaftaran:
    def __init__(self, root, id_user=None, nama=None, role=None):
        self.root = root
        self.id_user = id_user
        self.nama = nama
        self.role = (role or "").strip().lower()

        self.map_pasien = {}
        self.map_dokter = {}

        root.title("Aplikasi Antrean dan Pemeriksaan Pasien")
        root.geometry("1000x700")
        root.state("zoomed")
        root.configure(bg="white")

        self.layout()
        self.muat_pilihan()

    def layout(self):
        self.root.geometry("500x600")
        self.root.resizable(True, True)

        label1 = ttk.Label(self.root, text="PENDAFTARAN ANTREAN",
                           font=("Arial", 22, "bold"))
        label1.pack(pady=10)

        label2 = ttk.Label(self.root, text="KLINIK SEHAT",
                           font=("Arial", 13))
        label2.pack(pady=10)

        frame = ttk.Frame(self.root, padding=30)
        frame.pack(fill="both", expand=True, padx=20, pady=10)

        # Pilih Nama Pasien (Combobox)
        ttk.Label(frame, text="Pilih Nama Pasien").pack(anchor="w", pady=5)
        self.combo_pasien = ttk.Combobox(frame, state="readonly")
        self.combo_pasien.pack(fill="x", ipady=5, pady=5)

        ttk.Label(frame, text="Pilih Dokter").pack(anchor="w", pady=5)
        self.combo_dokter = ttk.Combobox(frame, state="readonly")
        self.combo_dokter.pack(fill="x", ipady=5, pady=5)

        label5 = ttk.Label(frame, text="Tanggal Kunjungan (YYYY-MM-DD)")
        label5.pack(anchor="w", pady=5)

        self.entry_tanggal = ttk.Entry(frame)
        self.entry_tanggal.pack(fill="x", ipady=7, pady=5)

        label6 = ttk.Label(frame, text="Nomor Antrean")
        label6.pack(anchor="w", pady=5)

        self.nomor = tk.StringVar()

        entry_nomor = ttk.Entry(frame, textvariable=self.nomor,
                                state="readonly")
        entry_nomor.pack(fill="x", ipady=5, pady=5)

        button1 = ttk.Button(frame, text="DAFTAR ANTREAN", command=self.daftar)
        button1.pack(fill="x", pady=10)

        button2 = ttk.Button(frame, text="KEMBALI KE DASHBOARD",
                             command=self.kembali_dashboard)
        button2.pack(fill="x", pady=5)

    # Tampilkan data pasien dan dokter
    def muat_pilihan(self):
        dao = PendaftaranDAO()
        try:
            # Muat daftar pasien ke Combobox
            daftar_pasien = dao.get_daftar_pasien()
            self.map_pasien.clear()
            opsi_pasien = []
            for id_pasien, nik, nama_pasien in daftar_pasien:
                label = f"{nama_pasien} ({nik})" if nik else nama_pasien
                self.map_pasien[label] = (id_pasien, nama_pasien)
                opsi_pasien.append(label)
            self.combo_pasien["values"] = opsi_pasien

            # Muat daftar dokter ke Combobox jika tersedia di tabel users
            daftar_dokter = dao.get_daftar_dokter()
            if daftar_dokter:
                self.map_dokter.clear()
                opsi_dokter = []
                for id_user, nama, jadwal_praktik in daftar_dokter:
                    label = f"{nama} ({jadwal_praktik})" if jadwal_praktik else nama
                    self.map_dokter[label] = id_user
                    opsi_dokter.append(label)
                self.combo_dokter["values"] = opsi_dokter

        except Exception as e:
            messagebox.showerror("Error", f"Gagal memuat data pilihan: {e}")
        finally:
            dao.tutup_koneksi()

    # Fungsi pendaftaran
    def daftar(self):
        pilihan_pasien = self.combo_pasien.get().strip()
        pilihan_dokter = self.combo_dokter.get().strip()
        tanggal_kunjungan = self.entry_tanggal.get().strip()

        if not pilihan_pasien or not pilihan_dokter or not tanggal_kunjungan:
            messagebox.showwarning("Peringatan", "Semua data harus diisi!")
            return

        if pilihan_pasien not in self.map_pasien:
            messagebox.showwarning("Peringatan", "Data pasien tidak valid!")
            return

        id_pasien, nama_pasien = self.map_pasien[pilihan_pasien]
        id_dokter = self.map_dokter.get(pilihan_dokter)

        if id_dokter is None:
            messagebox.showwarning(
                "Peringatan",
                "Data dokter tidak ditemukan di database. Periksa tabel users.",
            )
            return

        model = PendaftaranModel(
            id_pendaftaran=None,
            id_pasien=id_pasien,
            id_dokter=id_dokter,
            tanggal_kunjungan=tanggal_kunjungan,
            nomor_antrean=None,
            status_antrean="menunggu",
        )

        dao = PendaftaranDAO()
        try:
            nomor_antrean = dao.simpan_pendaftaran(model)
            self.nomor.set(nomor_antrean)

            messagebox.showinfo(
                "Pendaftaran Berhasil",
                f"Nomor Antrean : {nomor_antrean}\n"
                f"Nama Pasien : {nama_pasien}\n"
                f"Dokter : {pilihan_dokter}\n"
                f"Tanggal Kunjungan : {tanggal_kunjungan}",
            )

            self.combo_pasien.set("")
            self.combo_dokter.set("")
            self.entry_tanggal.delete(0, tk.END)

        except Exception as e:
            messagebox.showerror("Pendaftaran Gagal", str(e))
        finally:
            dao.tutup_koneksi()

    def kembali_dashboard(self):
        for widget in self.root.winfo_children():
            widget.destroy()
        from views.dashboard import Dashboard

        Dashboard(
            self.root, id_user=self.id_user, nama=self.nama, role=self.role
        )
