from database import koneksi_database

class DashboardDAO:
    def __init__(self):
        self.conn = koneksi_database()
        self.cursor = self.conn.cursor()
        
    def get_ringkasan_antrean(self):
        # menghitung total pendaftaran, menunggu dan selesai
        self.cursor.execute("SELECT COUNT(*) FROM pendaftaran")
        total = self.cursor.fetchone()[0]
        
        self.cursor.execute(
            "SELECT COUNT(*) FROM pendaftaran WHERE status_antrean = 'Menunggu'"
        )
        menunggu = self.cursor.fetchone()[0]

        self.cursor.execute(
            "SELECT COUNT(*) FROM pendaftaran WHERE status_antrean = 'Selesai'"
        )
        selesai = self.cursor.fetchone()[0]

        return total, menunggu, selesai
    
    def get_pasien(self):
        sql = "SELECT nik, nama_pasien, jenis_kelamin, tanggal_lahir, alamat, no_telp FROM pasien ORDER BY id_pasien DESC"
        self.cursor.execute(sql)
        return self.cursor.fetchall()
    
    def get_daftar_antrean(self):
        sql = """
            SELECT pendaftaran.nomor_antrean,
                   pasien.nama_pasien,
                   pendaftaran.status_antrean
            FROM pendaftaran
            JOIN pasien ON pendaftaran.id_pasien = pasien.id_pasien
            WHERE status_antrean = 'Menunggu' OR status_antrean = 'Diperiksa'
            ORDER BY pendaftaran.id_pendaftaran ASC
        """
        self.cursor.execute(sql)
        return self.cursor.fetchall()
    
    def get_jadwal_dokter(self):
        sql = """
            SELECT nama, jadwal_praktik
            FROM users
            WHERE role = 'dokter'
            ORDER BY id_user ASC
        """
        self.cursor.execute(sql)
        return self.cursor.fetchall()

    def tutup_koneksi(self):
        if self.cursor:
            self.cursor.close()
        if self.conn:
            self.conn.close()