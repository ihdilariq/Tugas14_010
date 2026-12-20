# ============================================================
# konfigurasi.py
# Deskripsi: Menyimpan konstanta yang dipakai di seluruh program
# ============================================================

NAMA_FILE_EXCEL = "peminjaman_buku.xlsx"

# Tarif sewa per hari (Rupiah)
TARIF_PER_HARI = 2000

# Batas hari peminjaman; lebih dari ini dianggap terlambat
BATAS_HARI_PINJAM = 7

STATUS_TERLAMBAT = "TERLAMBAT"
STATUS_TEPAT_WAKTU = "TEPAT WAKTU"

NAMA_SHEET = "Peminjaman"

HEADER_KOLOM = [
    "No",
    "Kode Buku",
    "Judul Buku",
    "Peminjam",
    "Lama Pinjam",
    "Total Biaya",
    "Status",
]