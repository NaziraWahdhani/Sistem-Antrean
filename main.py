import tkinter as tk
import database
import views.login as login

if __name__ == "__main__":
    conn = database.koneksi_database()    
    root = tk.Tk()
    
    app = login.Login(root)
    root.mainloop()
    