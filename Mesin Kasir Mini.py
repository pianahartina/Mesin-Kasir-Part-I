import pandas as pd
from datetime import datetime
import locale

try:
    locale.setlocale(locale.LC_TIME, 'id_ID.utf8')
except:
    pass

# 1. Python baca database produk dari Excel
df_produk = pd.read_excel("produk.xlsx")
df_produk.set_index("Kode", inplace=True) #biar gampang dicari

keranjang = [] #wadah struk

print("=== MESIN KASIR MINI RIFATH===")
sekarang = datetime.now()
print(f"{sekarang.strftime('%A, %d-%m-%Y %H:%M:%S')}")
print("Ketik KODE barang + Enter. Ketik SELESAI buat cetak Struk")
print("=" * 35)

# 2. Loop input sampe user ketik "selesai"
while True:
    kode_scan = input("Scan Kode: ").upper()
    if kode_scan == "SELESAI":
        break
    if kode_scan in df_produk.index:
        # Ambil data dari excel pake .loc
        nama = df_produk.loc[kode_scan, "Nama Barang"]
        warna = df_produk.loc[kode_scan, "Warna Barang"]
        ukuran = df_produk.loc[kode_scan, "Ukuran Barang"]
        harga = df_produk.loc[kode_scan, "Harga"]
        qty = int(input(f"{nama} {warna} UK{ukuran} - Qty: "))

        # simpan ke keranjang + detail warna ukuran
        nama_lengkap = f"{nama} {warna} UK{ukuran}"
        keranjang.append([kode_scan, nama, qty, harga, qty*harga])
        print(f"Ditambah: {nama_lengkap} x{qty}")
    else:
        print("Kode barang tidak ditemukan. Silakan coba lagi.")

# 3. Cetak Struk pake kode struk 
total_qty = 0
total_belanja = 0
no = 1

for kode, nama, qty, harga, subtotal in keranjang:
    total_qty += qty
    total_belanja += subtotal

    print(f"{no}# {kode} {nama}")
    print(f"  {qty} PCS X {harga:,} {subtotal:,}")
    no += 1

print("=" * 35)
print(f"Total Qty       : {total_qty}")
print(f"Total Belanja   Rp.  {total_belanja:,}")
print(f"Nilai Hemat     Rp. 0")
print(f"Diskon Item     Rp. 0")
print("-" * 20 + "(-)")
print(f"Sub Total   Rp.  {total_belanja:,}")
print("\nPEMBAYARAN")
print("-" * 20)
print("Kartu : ")
print("1112333445******67")
print(f"QRIS     Rp. {total_belanja:,}")
print("\nTERIMAKASIH TELAH BERBELANJA DI")
print("=== RIFATH BABY STORE ===")
print("KAMI TUNGGU KEDATANGAN ANDA KEMBALI")