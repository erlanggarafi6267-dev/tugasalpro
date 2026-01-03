import csv
import os
from datetime import datetime

# ==============================
# PATH FILE
# ==============================
BASE_DIR = os.path.dirname(os.path.dirname(__file__))
DATA_DIR = os.path.join(BASE_DIR, "Data")

USER_FILE = os.path.join(DATA_DIR, "users.csv")
LOGIN_LOG_FILE = os.path.join(DATA_DIR, "riwayat_login.csv")

# ==============================
# UTIL TAMPILAN
# ==============================
def clear():
    os.system("cls" if os.name == "nt" else "clear")

def garis():
    print("=" * 55)

def pause(teks="Tekan ENTER untuk lanjut..."):
    input(f"\n{teks}")

# ==============================
# INIT FILE (AMAN)
# ==============================
def init_user_file():
    if not os.path.exists(DATA_DIR):
        os.makedirs(DATA_DIR)

    if not os.path.exists(USER_FILE):
        with open(USER_FILE, "w", newline="", encoding="utf-8") as f:
            csv.writer(f).writerow(["username", "password", "role"])

    if not os.path.exists(LOGIN_LOG_FILE):
        with open(LOGIN_LOG_FILE, "w", newline="", encoding="utf-8") as f:
            csv.writer(f).writerow(["username", "role", "waktu"])

# ==============================
# REGISTER
# ==============================
def register():
    init_user_file()
    clear()
    garis()
    print("📝 REGISTRASI AKUN")
    garis()
    print("1. 👤 Masyarakat")
    print("2. 🛡️ Petugas")
    garis()

    pilihan = input("Pilih role: ")

    if pilihan == "1":
        role = "masyarakat"
    elif pilihan == "2":
        role = "petugas"
    else:
        pause("❌ Pilihan tidak valid!")
        return

    clear()
    garis()
    print("✏️ DATA AKUN")
    garis()
    username = input("Username : ")
    password = input("Password : ")

    with open(USER_FILE, "r", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            if row["username"] == username:
                pause("❌ Username sudah terdaftar!")
                return

    with open(USER_FILE, "a", newline="", encoding="utf-8") as f:
        csv.writer(f).writerow([username, password, role])

    pause("✅ Registrasi berhasil!")

# ==============================
# LOGIN
# ==============================
def login():
    init_user_file()
    clear()
    garis()
    print("🔐 LOGIN APLIKASI")
    garis()

    username = input("Username : ")
    password = input("Password : ")

    with open(USER_FILE, "r", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            if row["username"] == username and row["password"] == password:
                role = row["role"]
                waktu = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

                with open(LOGIN_LOG_FILE, "a", newline="", encoding="utf-8") as log:
                    csv.writer(log).writerow([username, role, waktu])

                clear()
                garis()
                print("✅ LOGIN BERHASIL")
                print(f"👤 User : {username}")
                print(f"🔑 Role : {role}")
                garis()
                pause()
                return role

    pause("❌ Username atau password salah!")
    return None
