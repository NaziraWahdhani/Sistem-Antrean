from database import koneksi_database
from models.pendaftaran_model import PendaftaranModel

class PendaftaranDAO:
    def __init__(self):
        self.conn = koneksi_database()
        self.cursor = self.conn.cursor()
        
    def get_daftar_pasien(self):
        sql = """
            SELECT id_pasien, nik, nama_pasien
            FROM pasien
            ORDER BY nama_pasien ASC
        """
        self.cursor.execute(sql)
        return self.cursor.fetchall()
    
    def get_daftar_dokter(self):
        sql = """
            SELECT id_user, nama, jadwal_praktik
            FROM users
            WHERE role = 'dokter'
            ORDER BY id_user ASC
        """
        self.cursor.execute(sql)
        return self.cursor.fetchall()
    
    def generate_nomor_antrean(self):
        sql = """
            SELECT MAX(CAST(SUBSTRING_INDEX(nomor_antrean, '-', -1) AS UNSIGNED))
            FROM pendaftaran
        """
        self.cursor.execute(sql)
        terakhir = self.cursor.fetchone()[0]
        berikutnya = 1 if terakhir is None else int(terakhir) + 1
        return f"A-{berikutnya:03d}"
    
    def simpan_pendaftaran(self, data: PendaftaranModel) -> str:
        try:
            nomor_antrean = self.generate_nomor_antrean()

            sql = """
                INSERT INTO pendaftaran
                    (id_pasien, id_dokter, tanggal_kunjungan, nomor_antrean, status_antrean)
                VALUES (%s, %s, %s, %s, %s)
            """
            nilai = (
                data.id_pasien,
                data.id_dokter,
                data.tanggal_kunjungan,
                nomor_antrean,
                data.status_antrean or "menunggu",
            )
            self.cursor.execute(sql, nilai)
            self.conn.commit()

            data.nomor_antrean = nomor_antrean
            return nomor_antrean

        except Exception:
            self.conn.rollback()
            raise

    def tutup_koneksi(self):
        if self.cursor:
            self.cursor.close()
        if self.conn:
            self.conn.close()
