from database import koneksi_database
from models.obat_model import ObatModel

class ObatDAO:
    def __init__(self):
        self.conn = koneksi_database()
        self.cursor = self.conn.cursor()
        
    def get_data_obat(self):
        sql = "SELECT * FROM obat"
        self.cursor.execute(sql)
        return self.cursor.fetchall()