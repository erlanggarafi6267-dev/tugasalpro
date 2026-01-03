from src.auth.auth import clear, init_user_file, register, login
from src.masyarakat.dashboard_masyarakat import dashboard_masyarakat
from src.petugas.dashboard_petugas import dashboard_petugas

# ================== WARNA ANSI ==================
RESET = "\033[0m"
BOLD = "\033[1m"
GREEN = "\033[32m"
YELLOW = "\033[33m"
RED = "\033[31m"
CYAN = "\033[36m"

# ================== HEADER ==================
def header():
    clear()
    print(BOLD + CYAN + "=" * 60)
    print("🌧️  SISTEM INFORMASI SIAGA BANJIR (SIBANJIR)")
    print("=" * 60 + RESET)

# ================== MAIN ==================
def main():
    init_user_file()   # wajib, sesuai auth.py

    while True:
        header()
        print(GREEN + "1. Login" + RESET)
        print(YELLOW + "2. Register" + RESET)
        print(RED + "0. Keluar" + RESET)

        pilih = input("\nPilih menu: ")

        # ================= LOGIN =================
        if pilih == "1":
            role = login()   # auth.py hanya return role

            if role is None:
                continue

            # ===== MASUK DASHBOARD =====
            if role == "masyarakat":
                dashboard_masyarakat()   # username default aman

            elif role == "petugas":
                dashboard_petugas()      # username default aman

        # ================= REGISTER =================
        elif pilih == "2":
            register()

        # ================= KELUAR =================
        elif pilih == "0":
            clear()
            print("👋 Terima kasih telah menggunakan SIBANJIR")
            break

        else:
            input("❌ Menu tidak valid! ENTER...")

# ================== RUN ==================
if __name__ == "__main__":
    main()
