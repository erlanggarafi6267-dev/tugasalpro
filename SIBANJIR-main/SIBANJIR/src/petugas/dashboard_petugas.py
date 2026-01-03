import csv
import os
from datetime import datetime
from collections import Counter
import matplotlib.pyplot as plt
from src.auth.auth import clear

# =========================
# Direktori dan file
# =========================
BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(__file__)))
DATA_DIR = os.path.join(BASE_DIR, "Data")

LAPORAN_FILE = os.path.join(DATA_DIR, "laporan.csv")
NOTIFIKASI_FILE = os.path.join(DATA_DIR, "notifikasi.csv")
REKOMENDASI_FILE = os.path.join(DATA_DIR, "rekomendasi_lokasi.csv")

# =========================
# Warna & format
# =========================
RESET = "\033[0m"
GREEN = "\033[32m"
YELLOW = "\033[33m"
RED = "\033[31m"
BLUE = "\033[34m"
CYAN = "\033[36m"
BOLD = "\033[1m"

# =========================
# INIT FILE
# =========================
def init_notifikasi():
    if not os.path.exists(DATA_DIR):
        os.makedirs(DATA_DIR)
    if not os.path.exists(NOTIFIKASI_FILE):
        with open(NOTIFIKASI_FILE, "w", newline="", encoding="utf-8") as f:
            csv.writer(f).writerow(["tujuan", "pesan", "waktu"])

def init_rekomendasi_file():
    if not os.path.exists(DATA_DIR):
        os.makedirs(DATA_DIR)

    if not os.path.exists(REKOMENDASI_FILE):
        with open(REKOMENDASI_FILE, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["lokasi_keyword", "tinggi_min", "tinggi_max", "rekomendasi"])
            writer.writerow(["sungai", 0, 29, "Monitoring debit sungai"])
            writer.writerow(["sungai", 30, 69, "Siaga pintu air & warga sekitar"])
            writer.writerow(["sungai", 70, 999, "Evakuasi & koordinasi BPBD"])
            writer.writerow(["perumahan", 0, 29, "Monitoring lingkungan"])
            writer.writerow(["perumahan", 30, 69, "Siaga warga & logistik"])
            writer.writerow(["perumahan", 70, 999, "Evakuasi warga & buka posko"])
            writer.writerow(["jalan", 0, 29, "Pantau genangan"])
            writer.writerow(["jalan", 30, 69, "Alihkan arus lalu lintas"])
            writer.writerow(["jalan", 70, 999, "Tutup akses & evakuasi"])

# =========================
# UTILITAS
# =========================
def kirim_notifikasi(tujuan, pesan):
    init_notifikasi()
    waktu = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(NOTIFIKASI_FILE, "a", newline="", encoding="utf-8") as f:
        csv.writer(f).writerow([tujuan, pesan, waktu])

def baca_csv_aman(path):
    if not os.path.exists(path):
        return []
    try:
        with open(path, encoding="utf-8") as f:
            return list(csv.DictReader(f))
    except Exception as e:
        print("❌ Gagal membaca data:", e)
        return []

# =========================
# LOGIKA BANJIR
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

def tipe_tindakan(tinggi):
    tinggi = int(tinggi)
    if tinggi < 30:
        return "Monitoring"
    elif tinggi < 70:
        return "Siaga"
    else:
        return "Evakuasi & Medis"

def rekomendasi_lokasi(lokasi, tinggi):
    init_rekomendasi_file()
    data = baca_csv_aman(REKOMENDASI_FILE)

    lokasi = lokasi.lower()
    tinggi = int(tinggi)

    for r in data:
        if r["lokasi_keyword"] in lokasi:
            if int(r["tinggi_min"]) <= tinggi <= int(r["tinggi_max"]):
                return r["rekomendasi"]

    return "Monitoring rutin"

# =========================
# GRAFIK
# =========================
def grafik_laporan_lokasi():
    data = baca_csv_aman(LAPORAN_FILE)
    if not data:
        input("❌ Tidak ada data grafik. ENTER...")
        return

    lokasi = [d["lokasi"] for d in data]
    hitung = Counter(lokasi)

    plt.bar(hitung.keys(), hitung.values())
    plt.title("Jumlah Laporan per Lokasi")
    plt.xlabel("Lokasi")
    plt.ylabel("Jumlah")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()

def grafik_rata_tinggi():
    data = baca_csv_aman(LAPORAN_FILE)
    if not data:
        input("❌ Tidak ada data grafik. ENTER...")
        return

    lokasi_data = {}
    for d in data:
        lokasi_data.setdefault(d["lokasi"], []).append(int(d["tinggi"]))

    lokasi = list(lokasi_data.keys())
    rata = [sum(v)/len(v) for v in lokasi_data.values()]

    plt.bar(lokasi, rata)
    plt.title("Rata-rata Tinggi Air per Lokasi")
    plt.ylabel("cm")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()

# =========================
# DASHBOARD PETUGAS
# =========================
def dashboard_petugas(username="Petugas"):
    init_notifikasi()
    init_rekomendasi_file()

    while True:
        clear()
        print(BOLD + BLUE + "="*65)
        print("🛡️ DASHBOARD PETUGAS")
        print(f"👮 Petugas : {username}")
        print("="*65 + RESET)

        print("1. 📋 Lihat Semua Laporan")
        print("2. 📊 Statistik")
        print("3. 🔔 Notifikasi Masuk")
        print("4. 📈 Grafik Laporan")
        print("0. 🔓 Logout")

        pilih = input("\nPilih menu: ")

        if pilih == "1":
            clear()
            data = baca_csv_aman(LAPORAN_FILE)
            if not data:
                input("❌ Belum ada laporan. ENTER...")
                continue

            for d in data:
                warna = warna_tinggi(d["tinggi"])
                print(f"{warna}👤 {d['username']} | 📍 {d['lokasi']} | {d['tinggi']} cm | {d['waktu']}{RESET}")
                print("   🧭", tipe_tindakan(d["tinggi"]))
                print("   🧠", rekomendasi_lokasi(d["lokasi"], d["tinggi"]))
                print("-"*60)

                if int(d["tinggi"]) >= 70:
                    kirim_notifikasi(
                        "petugas",
                        f"🚨 DARURAT {d['lokasi']} ({d['tinggi']} cm)"
                    )

            input("\nENTER...")

        elif pilih == "2":
            data = baca_csv_aman(LAPORAN_FILE)
            aman = waspada = bahaya = 0
            for d in data:
                t = int(d["tinggi"])
                if t < 30: aman += 1
                elif t < 70: waspada += 1
                else: bahaya += 1

            print(GREEN + f"Aman: {aman}" + RESET)
            print(YELLOW + f"Waspada: {waspada}" + RESET)
            print(RED + f"Bahaya: {bahaya}" + RESET)
            input("\nENTER...")

        elif pilih == "3":
            clear()
            data = baca_csv_aman(NOTIFIKASI_FILE)
            ada = False
            for r in data:
                if r["tujuan"] == "petugas":
                    ada = True
                    print(f"{r['waktu']} | {r['pesan']}")
            if not ada:
                print("📭 Belum ada notifikasi")
            input("\nENTER...")

        elif pilih == "4":
            clear()
            print(BOLD + CYAN + "📊 GRAFIK LAPORAN BANJIR" + RESET)
            print("1. Grafik laporan lokasi")
            print("2. Grafik rata-rata tinggi air")
            p = input("Pilih grafik: ")

            if p == "1":
                grafik_laporan_lokasi()
            elif p == "2":
                grafik_rata_tinggi()

        elif pilih == "0":
            clear()
            print("✅ Logout Berhasil")
            break