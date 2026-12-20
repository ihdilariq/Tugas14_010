# ============================================================
# excel_handler.py
# Deskripsi: Membaca & menulis data peminjaman ke file Excel
#            beserta formatting (styling) dan baris ringkasan
# ============================================================

import os

from openpyxl import Workbook, load_workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter

from konfigurasi import HEADER_KOLOM, NAMA_FILE_EXCEL, NAMA_SHEET
from perhitungan import buat_data_peminjaman, hitung_ringkasan

FORMAT_RUPIAH = '"Rp"#,##0'
BORDER_TIPIS = Border(
    left=Side(style="thin"),
    right=Side(style="thin"),
    top=Side(style="thin"),
    bottom=Side(style="thin"),
)
LEBAR_KOLOM = {"A": 5, "B": 14, "C": 30, "D": 20, "E": 13, "F": 16, "G": 14}


def file_excel_ada():
    """Mengecek apakah file Excel peminjaman sudah ada."""
    return os.path.exists(NAMA_FILE_EXCEL)


def baca_semua_peminjaman():
    """Membaca semua data peminjaman dari Excel; list kosong jika file belum ada."""
    if not file_excel_ada():
        return []

    workbook = load_workbook(NAMA_FILE_EXCEL)
    sheet = workbook.active
    daftar_peminjaman = []

    # Data dimulai dari baris 2; berhenti saat kolom No bukan angka (baris kosong/ringkasan)
    for baris in sheet.iter_rows(min_row=2, max_col=7, values_only=True):
        nomor = baris[0]
        if not isinstance(nomor, int):
            break
        daftar_peminjaman.append(
            buat_data_peminjaman(
                nomor=nomor,
                kode_buku=str(baris[1]),
                judul_buku=str(baris[2]),
                peminjam=str(baris[3]),
                lama_pinjam=int(baris[4]),
            )
        )
    workbook.close()
    return daftar_peminjaman


def _terapkan_style_header(sheet):
    """Memberi style header: bold, teks biru, background kuning, rata tengah."""
    isi_kuning = PatternFill(start_color="FFFF00", end_color="FFFF00", fill_type="solid")
    font_header = Font(bold=True, color="0000FF")
    for nomor_kolom in range(1, len(HEADER_KOLOM) + 1):
        sel = sheet.cell(row=1, column=nomor_kolom)
        sel.font = font_header
        sel.fill = isi_kuning
        sel.alignment = Alignment(horizontal="center", vertical="center")
        sel.border = BORDER_TIPIS
    sheet.row_dimensions[1].height = 25


def _tulis_baris_ringkasan(sheet, nomor_baris, label, nilai, format_angka):
    """Menulis satu baris ringkasan (label di A:E, nilai di kolom F) dengan border."""
    sheet.merge_cells(start_row=nomor_baris, start_column=1, end_row=nomor_baris, end_column=5)
    sheet.cell(row=nomor_baris, column=1, value=label).font = Font(bold=True)
    sel_nilai = sheet.cell(row=nomor_baris, column=6, value=nilai)
    sel_nilai.number_format = format_angka
    sel_nilai.alignment = Alignment(horizontal="right")
    for nomor_kolom in range(1, 7):
        sheet.cell(row=nomor_baris, column=nomor_kolom).border = BORDER_TIPIS


def simpan_semua_peminjaman(daftar_peminjaman):
    """Menulis ulang seluruh data + ringkasan ke Excel. Return True jika berhasil."""
    workbook = Workbook()
    sheet = workbook.active
    sheet.title = NAMA_SHEET

    # Header
    sheet.append(HEADER_KOLOM)
    _terapkan_style_header(sheet)

    # Baris data
    for data in daftar_peminjaman:
        sheet.append([
            data["no"],
            data["kode_buku"],
            data["judul_buku"],
            data["peminjam"],
            data["lama_pinjam"],
            data["total_biaya"],
            data["status"],
        ])
        nomor_baris = sheet.max_row
        for nomor_kolom in range(1, 8):
            sel = sheet.cell(row=nomor_baris, column=nomor_kolom)
            sel.border = BORDER_TIPIS
            if nomor_kolom in (1, 5, 7):
                sel.alignment = Alignment(horizontal="center")
        sheet.cell(row=nomor_baris, column=6).number_format = FORMAT_RUPIAH

    # Ringkasan: 1 baris kosong lalu 3 baris ringkasan
    ringkasan = hitung_ringkasan(daftar_peminjaman)
    baris_ringkasan_pertama = sheet.max_row + 2
    _tulis_baris_ringkasan(sheet, baris_ringkasan_pertama,
                           "Total Biaya Peminjaman", ringkasan["total_biaya"], FORMAT_RUPIAH)
    _tulis_baris_ringkasan(sheet, baris_ringkasan_pertama + 1,
                           "Rata-rata Lama Pinjam", ringkasan["rata_rata_lama_pinjam"], "0.00")
    _tulis_baris_ringkasan(sheet, baris_ringkasan_pertama + 2,
                           "Jumlah Peminjaman Terlambat", ringkasan["jumlah_terlambat"], "0")

    # Lebar kolom & freeze panes
    for huruf_kolom, lebar in LEBAR_KOLOM.items():
        sheet.column_dimensions[huruf_kolom].width = lebar
    sheet.freeze_panes = "A2"

    try:
        workbook.save(NAMA_FILE_EXCEL)
    except PermissionError:
        print(f"[ERROR] Gagal menyimpan. Tutup dulu file '{NAMA_FILE_EXCEL}' "
              "jika sedang terbuka di Excel, lalu coba lagi.")
        return False
    return True