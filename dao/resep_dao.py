from database import koneksi_database
from models.resep_model import ResepModel


class ResepDAO:
    def __init__(self):
        self.conn = koneksi_database()
        self.cursor = self.conn.cursor()

    def get_data_resep(self, id_pendaftaran):
        sql = """
            SELECT pendaftaran.id_pendaftaran,
                pendaftaran.nomor_antrean,
                pendaftaran.tanggal_kunjungan,
                pasien.nama_pasien,
                users.nama,
                diagnosa.nama_diagnosa
            FROM pendaftaran
            JOIN pasien ON pendaftaran.id_pasien = pasien.id_pasien
            JOIN users ON pendaftaran.id_dokter = users.id_user
            JOIN diagnosa ON pendaftaran.id_pendaftaran = diagnosa.id_pendaftaran
            WHERE id_pendaftaran = %s
        """
        self.cursor.execute(sql, (id_pendaftaran))
        return self.cursor.fetchone()

    def get_next_pasien_periksa(self, id_pendaftaran):
        sql = """
            SELECT pendaftaran.id_pendaftaran, 
                pendaftaran.nomor_antrean, 
                pendaftaran.tanggal_kunjungan, 
                pasien.nama_pasien, 
                users.nama,
                diagnosa.nama_diagnosa,
                diagnosa.id_diagnosa
            FROM pendaftaran
            JOIN pasien ON pendaftaran.id_pasien = pasien.id_pasien
            JOIN users ON pendaftaran.id_dokter = users.id_user
            JOIN diagnosa ON diagnosa.id_pendaftaran = pendaftaran.id_pendaftaran
            WHERE pendaftaran.id_pendaftaran = %s
            ORDER BY diagnosa.id_diagnosa DESC
            LIMIT 1
        """
        self.cursor.execute(sql, (id_pendaftaran,))
        return self.cursor.fetchone()

    def update_status(self, id_pendaftaran, status_baru):
        sql = "UPDATE pendaftaran SET status_antrean = %s WHERE id_pendaftaran = %s"
        self.cursor.execute(sql, (status_baru, id_pendaftaran))
        self.conn.commit()

    def simpan_resep(self, resep: ResepModel):
        sql = """
            INSERT INTO resep (id_diagnosa, id_obat, dosis, aturan_pakai, jumlah_obat)
            VALUES (%s, %s, %s, %s, %s)
        """
        data = (
            resep.id_diagnosa,
            resep.id_obat,
            resep.dosis,
            resep.aturan_pakai,
            resep.jumlah_obat,
        )
        try:
            self.cursor.execute(sql, (data))
            self.conn.commit()
        except Exception:
            self.conn.rollback()
            raise