import hashlib
import os

def calculate_hashes(file_path):
    """Menghitung hash MD5 dan SHA-256 dari sebuah file."""
    md5_hash = hashlib.md5()
    sha256_hash = hashlib.sha256()
    
    try:
        with open(file_path, "rb") as f:
            for byte_block in iter(lambda: f.read(4096), b""):
                md5_hash.update(byte_block)
                sha256_hash.update(byte_block)
        return md5_hash.hexdigest(), sha256_hash.hexdigest()
    except FileNotFoundError:
        print(f"Error: File '{file_path}' tidak ditemukan.")
        return None, None

def main():
    print("====================================================")
    print("      APLIKASI CEK INTEGRITAS FILE INTERAKTIF       ")
    print("====================================================\n")
    
    # Meminta pengguna memasukkan nama atau jalur file pertama
    file1 = input("Masukkan nama/jalur file pertama (ex: foto1.jpg atau doc.txt): ")
    md5_1, sha256_1 = calculate_hashes(file1)
    
    if md5_1:
        print(f"-> MD5    : {md5_1}")
        print(f"-> SHA-256: {sha256_1}\n")
    else:
        return # Berhenti jika file pertama tidak ditemukan

    # Meminta pengguna memasukkan nama atau jalur file kedua untuk dibandingkan
    file2 = input("Masukkan nama/jalur file kedua untuk perbandingan: ")
    md5_2, sha256_2 = calculate_hashes(file2)
    
    if md5_2:
        print(f"-> MD5    : {md5_2}")
        print(f"-> SHA-256: {sha256_2}\n")
    else:
        return # Berhenti jika file kedua tidak ditemukan
        
    print("================ VERIFIKASI INTEGRITAS ================")
    if md5_1 == md5_2:
        print("[OK] Hasil MD5   : Identik / File Tidak Berubah")
    else:
        print("[PERINGATAN] Hasil MD5   : BERBEDA!")
        
    if sha256_1 == sha256_2:
        print("[OK] Hasil SHA256: Identik / File Tidak Berubah")
    else:
        print("[PERINGATAN] Hasil SHA256: BERBEDA!")
    print("=======================================================")

if __name__ == "__main__":
    main()