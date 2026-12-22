import tkinter as tk
from tkinter import ttk, messagebox
from dao.login_dao import LoginDAO
from views.dashboard import Dashboard

class Login:
    def __init__(self, root):
        self.root = root
        self.root.title("Aplikasi Antrean dan Pemeriksaan Pasien")
        self.root.geometry("1280x720")
        self.root.resizable(True, True)
        try:
            self.root.state("zoomed")
        except tk.TclError:
            self.root.attributes("-zoomed", True)

        self.layout()

    def layout(self):
        # Background utama
        background = tk.Frame(self.root, bg="#EEF4FA")
        background.pack(fill="both", expand=True)

        # Kotak utama
        kotak_utama = tk.Frame(background, bg="white", width=600, height=600)
        kotak_utama.place(relx=0.5, rely=0.5, anchor="center")

        # Mempertahankan ukuran kotak
        kotak_utama.pack_propagate(False)

        judul = ttk.Label(
            kotak_utama,
            text="KLINIK SEHAT",
            font=("Arial", 25, "bold"))
        judul.pack(pady=(50, 20))

        form_frame = tk.Frame(kotak_utama, bg="white", padx=80)
        form_frame.pack(fill="x")

        # Username
        self.label_username = ttk.Label(form_frame, text="Email/Username")
        self.label_username.pack(anchor="w", pady=(10, 5))

        self.entry_username = ttk.Entry(form_frame, width=60)
        self.entry_username.pack(fill="x", ipady=8, pady=(0, 15))

        # Password
        self.label_password = ttk.Label(form_frame, text="Password")
        self.label_password.pack(anchor="w", pady=(5, 5))

        self.entry_password = ttk.Entry(form_frame, width=60)
        self.entry_password.pack(fill="x", ipady=8, pady=(0, 25))

        myButton1 = tk.Button(form_frame, text="Masuk", command=self.masuk,
                              cursor="hand2", bg="#03A9F4", fg="white", width=51, height=2)
        myButton1.pack(fill="x", pady=10)

    def masuk(self):
        # ini untuk mengambil data dari entry username dan password
        username = self.entry_username.get()
        password = self.entry_password.get().strip()
        
        if not username or not password:
            messagebox.showwarning("Peringatan", "Username dan password wajib diisi!")
            return
        
        dao = LoginDAO()
        
        try:
            hasil = dao.cek_login(username, password)
        except Exception as err:
            messagebox.showerror("Kesalahan Database", f"Gagal memproses login: {err}")
            return
        finally:
            dao.tutup_koneksi()

        if not hasil:
            messagebox.showerror("Login Gagal", "Username atau Password salah!")
            return
        
        id_user, nama, role = hasil
        role_bersih = str(role).strip().lower()

        messagebox.showinfo("Login Berhasil", f"Selamat Datang, {nama}!\nRole: {role}")
        self.dashboard(role_bersih, id_user, nama)
        
    def dashboard(self, role, id_user, nama):
        for widget in self.root.winfo_children():
            widget.destroy()

        if role == "dokter":
            # Arahkan ke halaman dokter (misalnya Diagnosa)
            Dashboard(self.root, id_user=id_user, role=role, nama=nama)
            messagebox.showinfo("Navigasi", f"Membuka halaman Dokter untuk {nama} (ID: {id_user})")
        elif role == "petugas":
            # Arahkan ke halaman petugas (misalnya Pendaftaran)
            Dashboard(self.root, id_user=id_user, role=role, nama=nama)
            messagebox.showinfo("Navigasi", f"Membuka halaman Petugas untuk {nama} (ID: {id_user})")
        else:
            messagebox.showwarning("Role Tidak Dikenal", f"Role '{role}' belum memiliki halaman tujuan.")
            self.layout()