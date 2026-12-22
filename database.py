import mysql.connector

def koneksi_database():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="klinik"
    )
    
