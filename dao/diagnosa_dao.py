from database import koneksi_database
from models.diagnosa_model import DiagnosaModel


class DiagnosaDAO:
    def __init__(self):
        self.conn = koneksi_database()
        self.cursor = self.conn.cursor()

    def simpan_diagnosa(self, diagnosa: DiagnosaModel):
        sql = "INSERT INTO diagnosa (id_pendaftaran, keluhan, hasil_pemeriksaan, nama_diagnosa, catatan, tanggal_diagnosa) VALUES (%s, %s, %s, %s, %s, %s)"

        data = (
            diagnosa.id_pendaftaran,
            diagnosa.keluhan,
            diagnosa.hasil_pemeriksaan,
            diagnosa.nama_diagnosa,
            diagnosa.catatan,
            diagnosa.tanggal_diagnosa
        )

        self.cursor.execute(sql, data)
        self.conn.commit()

    def get_pasien_by_id_pendaftaran(self, id_pendaftaran):
        sql = "SELECT pendaftaran.tanggal_kunjungan, pendaftaran.nomor_antrean, pasien.nama_pasien, users.nama FROM pendaftaran JOIN pasien ON pendaftaran.id_pasien = pasien.id_pasien JOIN users ON pendaftaran.id_dokter = users.id_user WHERE id_pendaftaran = %s"
        self.cursor.execute(sql, (id_pendaftaran,))
        return self.cursor.fetchone()

    def get_next_pasien_menunggu(self):
        sql = """
            SELECT pendaftaran.id_pendaftaran, 
                pendaftaran.nomor_antrean, 
                pendaftaran.tanggal_kunjungan, 
                pasien.nama_pasien, 
                users.nama 
            FROM pendaftaran 
            JOIN pasien ON pendaftaran.id_pasien = pasien.id_pasien 
            JOIN users ON pendaftaran.id_dokter = users.id_user WHERE pendaftaran.status_antrean = 'Menunggu' 
            ORDER BY pendaftaran.id_pendaftaran ASC 
            LIMIT 1
        """
        self.cursor.execute(sql)
        return self.cursor.fetchone()
    
    def update_status(self, id_pendaftaran, status_baru):
        sql = "UPDATE pendaftaran SET status_antrean = %s WHERE id_pendaftaran = %s"
        self.cursor.execute(sql, (status_baru, id_pendaftaran))
        self.conn.commit()
