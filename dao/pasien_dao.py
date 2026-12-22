from database import koneksi_database
from models.pasien_model import PasienModel

class PasienDAO():
    def __init__(self):
        self.conn = koneksi_database()
        self.cursor = self.conn.cursor()
        
    def tampil_data(self):
        sql = """
            SELECT nik, nama_pasien, tanggal_lahir, alamat, no_telp, jenis_kelamin
            FROM pasien
            ORDER BY id_pasien DESC
        """
        self.cursor.execute(sql)
        return self.cursor.fetchall()
        
    def simpan_data(self, pasien: PasienModel):
        sql = """ INSERT INTO pasien (nik, nama_pasien, tanggal_lahir, alamat, no_telp, jenis_kelamin) VALUES (%s, %s, %s, %s, %s, %s)
        """
        nilai = (
            pasien.nik,
            pasien.nama_pasien,
            pasien.tanggal_lahir,
            pasien.alamat,
            pasien.no_telp,
            pasien.jenis_kelamin
        )

        self.cursor.execute(sql, nilai)
        self.conn.commit()
        return self.cursor.lastrowid

    def cari_by_nik(self, nik: str):
        sql = """
            SELECT nik, nama_pasien, tanggal_lahir, alamat, no_telp, jenis_kelamin
            FROM pasien
            WHERE nik = %s
            LIMIT 1
        """
        self.cursor.execute(sql, (nik,))
        return self.cursor.fetchone()
    
    def edit_data(self, pasien: PasienModel, nik_lama: str):
        sql = """
            UPDATE pasien
            SET nik = %s,
                nama_pasien = %s,
                tanggal_lahir = %s,
                alamat = %s,
                no_telp = %s,
                jenis_kelamin = %s
            WHERE nik = %s
        """
        data = (
            pasien.nik,
            pasien.nama_pasien,
            pasien.tanggal_lahir,
            pasien.alamat,
            pasien.no_telp,
            pasien.jenis_kelamin,
            nik_lama,
        )
        self.cursor.execute(sql, data)
        self.conn.commit()

    def hapus_pasien_by_nik(self, nik: str):
        sql = "DELETE FROM pasien WHERE nik = %s"
        self.cursor.execute(sql, (nik,))
        self.conn.commit()

    def tutup_koneksi(self):
        if self.cursor:
            self.cursor.close()
        if self.conn:
            self.conn.close()
    
    
