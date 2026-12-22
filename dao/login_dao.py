from database import koneksi_database
from models.login_model import LoginModel

class LoginDAO:
    def __init__(self):
        self.conn = koneksi_database()
        self.cursor = self.conn.cursor()
        
    def cek_login(self, username, password):
        sql = """
            SELECT id_user, nama, role
            FROM users
            WHERE username = %s AND password = %s
        """
        self.cursor.execute(sql, (username, password))
        return self.cursor.fetchone()  # Mengembalikan tuple (id_user, nama, role) atau None

    def tutup_koneksi(self):
        if self.cursor:
            self.cursor.close()
        if self.conn:
            self.conn.close()
