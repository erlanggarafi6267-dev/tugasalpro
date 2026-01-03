import csv
import os
from datetime import datetime
from src.auth.auth import clear

BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(__file__)))
DATA_DIR = os.path.join(BASE_DIR, "Data")
LAPORAN_FILE = os.path.join(DATA_DIR, "laporan.csv")

# =========================
# WARNA ANSI
# =========================
RESET = "\033[0m"
GREEN = "\033[32m"
YELLOW = "\033[33m"
RED = "\033[31m"
CYAN = "\033[36m"
BOLD = "\033[1m"

# =========================
# WARNA KETINGGIAN
# =========================
def warna_tinggi(tinggi):
    try:
        tinggi = int(tinggi)
    except:
        return RESET

    if tinggi < 30:
        return GREEN
    elif tinggi < 70:
        return YELLOW
    else:
        return RED

# =========================
# REKOMENDASI MASYARAKAT
# =========================
def rekomendasi_masyarakat(tinggi):
    tinggi = int(tinggi)
    if tinggi < 30:
        return "Kondisi aman, tetap waspada"
    elif tinggi < 70:
        return "Siapkan barang penting & pantau kondisi"
    else:
        return "SEGERA EVAKUASI ke tempat aman!"

# =========================
# LEVEL RISIKO
# =========================
def level_risiko(tinggi):
    tinggi = int(tinggi)
    if tinggi < 30:
        return "AMAN 🟢"
    elif tinggi < 70:
        return "WASPADA 🟡"
    else:
        return "BAHAYA 🔴"

# =========================
# NOTIFIKASI LINTAS USER
# =========================
def notifikasi_lintas_user(tinggi):
    tinggi = int(tinggi)
    if tinggi >= 70:
        return "🚨 Petugas menerima NOTIFIKASI EVAKUASI"
    elif tinggi >= 30:
        return "⚠️ Petugas sedang MEMANTAU laporan Anda"
    else:
        return "ℹ️ Laporan dicatat untuk monitoring"

# =========================
# STATUS TERAKHIR USER
# =========================
def status_terkini_user(username):
    if not os.path.exists(LAPORAN_FILE):
        return None

    terakhir = None
    with open(LAPORAN_FILE) as f:
        for r in csv.DictReader(f):
            if r["username"] == username:
                terakhir = r
    return terakhir

def input_tinggi_valid():
    try:
        t = int(input("🌊 Tinggi air (cm): "))
        if t < 0:
            raise ValueError
        return t
    except ValueError:
        print("❌ Tinggi air harus angka positif!")
        return None

# =========================
# DASHBOARD MASYARAKAT
# =========================
def dashboard_masyarakat(username="Masyarakat"):
    if not username:
        username = "Masyarakat"
    while True:
        clear()
        print(BOLD + CYAN + "=" * 65)
        print("👤 DASHBOARD MASYARAKAT")
        print(f"👋 Selamat datang, {username}")
        print("=" * 65 + RESET)

        print("1. 🚨 Kirim Laporan Banjir")
        print("2. 📄 Riwayat Laporan Saya")
        print("3. 📊 Statistik Laporan Saya")
        print("4. 🧭 Status & Rekomendasi Terkini")
        print("5. 🚨 Peringatan Dini (Early Warning)")
        print("0. 🔓 Logout")

        pilih = input("\nPilih menu: ")

        # =========================
        # 1. KIRIM LAPORAN
        # =========================
        if pilih == "1":
            clear()
            print(BOLD + CYAN + "🚨 KIRIM LAPORAN BANJIR" + RESET)
            lokasi = input("📍 Lokasi kejadian : ")
            tinggi = input_tinggi_valid()    
            if tinggi is None:
                input("ENTER...")
                continue

            waktu = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

            if not os.path.exists(LAPORAN_FILE):
                with open(LAPORAN_FILE, "w", newline="", encoding="utf-8") as f:
                    csv.writer(f).writerow(
                        ["username", "lokasi", "tinggi", "waktu"]
                    )

            with open(LAPORAN_FILE, "a", newline="", encoding="utf-8") as f:
                csv.writer(f).writerow(
                    [username, lokasi, tinggi, waktu]
                )

            print(warna_tinggi(tinggi) + "\n✅ LAPORAN BERHASIL DIKIRIM" + RESET)
            print(BOLD + "📢 NOTIFIKASI REAL-TIME" + RESET)
            print("➡️ Rekomendasi :", rekomendasi_masyarakat(tinggi))
            print("➡️ Status     :", notifikasi_lintas_user(tinggi))

            input("\nENTER...")

        # =========================
        # 2. RIWAYAT LAPORAN
        # =========================
        elif pilih == "2":
            clear()
            print(BOLD + CYAN + "📄 RIWAYAT LAPORAN SAYA" + RESET)
            print("-" * 65)

            ada = False
            if os.path.exists(LAPORAN_FILE):
                with open(LAPORAN_FILE, encoding="utf-8") as f:
                    for r in csv.DictReader(f):
                        if r["username"] == username:
                            ada = True
                            print(
                                f"{warna_tinggi(r['tinggi'])}"
                                f"📍 {r['lokasi']} | "
                                f"{r['tinggi']} cm | "
                                f"{r['waktu']} | "
                                f"{level_risiko(r['tinggi'])}"
                                f"{RESET}"
                            )

            if not ada:
                print("❌ Belum ada laporan")

            input("\nENTER...")

        # =========================
        # 3. STATISTIK
        # =========================
        elif pilih == "3":
            clear()
            print(BOLD + CYAN + "📊 STATISTIK LAPORAN" + RESET)
            print("-" * 65)

            total = 0
            max_tinggi = 0
            min_tinggi = None
            sum_tinggi = 0

            if os.path.exists(LAPORAN_FILE):
                with open(LAPORAN_FILE, encoding="utf-8") as f:
                    for r in csv.DictReader(f):
                        if r["username"] == username:
                            total += 1
                            t = int(r["tinggi"])
                            max_tinggi = max(max_tinggi, t)
                            min_tinggi = t if min_tinggi is None else min(min_tinggi, t)
                            sum_tinggi += t
            if total > 0:
                rata_tinggi = sum_tinggi / total
                print(f"🧾 Total laporan     : {total}")
                print(f"🌊 Tertinggi tercatat: {max_tinggi} cm")
                print(f"🌊 Terendah tercatat : {min_tinggi} cm")
                print(f"📊 Rata-rata tinggi  : {rata_tinggi:.2f} cm")
            else:
                print("❌ Belum ada laporan")

            input("\nENTER...")

        # =========================
        # 4. STATUS TERKINI
        # =========================
        elif pilih == "4":
            clear()
            print(BOLD + CYAN + "🧭 STATUS & REKOMENDASI TERKINI" + RESET)
            print("-" * 65)

            data = status_terkini_user(username)
            if not data:
                print("❌ Belum ada laporan")
            else:
                print(f"📍 Lokasi : {data['lokasi']}")
                print(f"🌊 Tinggi : {data['tinggi']} cm")
                print(f"⚠️ Risiko : {level_risiko(data['tinggi'])}")
                print(f"🧠 Rekomendasi : {rekomendasi_masyarakat(data['tinggi'])}")
                print(f"📡 Status : {notifikasi_lintas_user(data['tinggi'])}")

            input("\nENTER...")

        # =========================
        # 5. PERINGATAN DINI
        # =========================
        elif pilih == "5":
            clear()
            print(BOLD + RED + "🚨 PERINGATAN DINI BANJIR" + RESET)
            print("-" * 65)

            data = status_terkini_user(username)
            if not data:
                print("❌ Tidak ada data peringatan")
            else:
                tinggi = int(data["tinggi"])
                if tinggi >= 70:
                    print(RED + "⛔ EVAKUASI SEGERA!" + RESET)
                elif tinggi >= 30:
                    print(YELLOW + "⚠️ SIAGA BANJIR" + RESET)
                else:
                    print(GREEN + "🟢 KONDISI AMAN" + RESET)

            input("\nENTER...")

        elif pilih == "0":
            print("TERIMAKASIH SEMOGA TIDAK TERJADI APA-APA")
            break