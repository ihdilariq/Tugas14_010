# ============================================================
# main.py
# Deskripsi: Titik masuk program; hanya menampilkan menu dan
#            memanggil fungsi dari modul lain (tanpa logika CRUD)
# ============================================================

from fitur_crud import (
    hapus_peminjaman,
    lihat_peminjaman,
    tambah_peminjaman,
    ubah_peminjaman,
)
from tampilan import tampilkan_menu_utama


def main():
    """Perulangan menu utama sampai pengguna memilih Keluar."""
    while True:
        tampilkan_menu_utama()
        pilihan_menu = input("Pilih menu [1-5]: ").strip()

        if pilihan_menu == "1":
            tambah_peminjaman()
        elif pilihan_menu == "2":
            lihat_peminjaman()
        elif pilihan_menu == "3":
            ubah_peminjaman()
        elif pilihan_menu == "4":
            hapus_peminjaman()
        elif pilihan_menu == "5":
            print("\nTerima kasih! Program selesai.")
            break
        else:
            print("\n[ERROR] Pilihan tidak valid. Masukkan angka 1-5.")


if __name__ == "__main__":
    main()