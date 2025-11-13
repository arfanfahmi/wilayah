#!/usr/bin/env python3
import math
import time
import sys
import os

# Hilangkan limit konversi integer ke string
sys.set_int_max_str_digits(0)

def main():
    n = 100_000_000_000  # 100 miliar

    print(f"=" * 80)
    print(f"PERHITUNGAN {n:,}! (100 MILIAR FAKTORIAL)")
    print(f"=" * 80)
    print()

    # Estimasi jumlah digit menggunakan Stirling's approximation
    import math as m
    log10_estimate = n * m.log10(n) - n * m.log10(m.e) + 0.5 * m.log10(2 * m.pi * n)
    print(f"Estimasi jumlah digit: {log10_estimate:,.0f}")
    print(f"Estimasi ukuran file: {log10_estimate / (1024**3):.2f} GB")
    print()

    print("Memulai perhitungan faktorial...")
    start_time = time.time()

    try:
        result = math.factorial(n)
        calc_time = time.time() - start_time

        print(f"✓ Perhitungan faktorial selesai dalam {calc_time:.2f} detik!")
        print()

        # Ukuran dalam memori
        import sys
        size_bytes = sys.getsizeof(result)
        size_mb = size_bytes / (1024**2)
        size_gb = size_bytes / (1024**3)
        print(f"Ukuran di memori: {size_gb:.2f} GB ({size_bytes:,} bytes)")
        print()

        # Hitung digit real (ini bisa sangat lambat)
        print("Mengkonversi ke string untuk menghitung jumlah digit eksak...")
        print("(Peringatan: ini bisa memakan waktu sangat lama dan banyak memori)")
        str_start = time.time()

        result_str = str(result)
        str_time = time.time() - str_start

        actual_digits = len(result_str)
        print(f"✓ Konversi selesai dalam {str_time:.2f} detik")
        print(f"Jumlah digit eksak: {actual_digits:,}")
        print()

        # Simpan ke file
        output_file = f"{n}_factorial.txt"
        print(f"Menyimpan hasil ke file: {output_file}")
        file_start = time.time()

        with open(output_file, 'w') as f:
            f.write(f"Hasil dari {n:,}!\n")
            f.write(f"Jumlah digit: {actual_digits:,}\n")
            f.write(f"Waktu perhitungan: {calc_time:.2f} detik\n")
            f.write(f"Waktu konversi string: {str_time:.2f} detik\n")
            f.write(f"\n{result_str}\n")

        file_time = time.time() - file_start
        file_size = os.path.getsize(output_file)
        print(f"✓ File berhasil disimpan dalam {file_time:.2f} detik")
        print(f"Ukuran file: {file_size / (1024**3):.2f} GB ({file_size:,} bytes)")
        print()

        total_time = time.time() - start_time
        print(f"=" * 80)
        print(f"TOTAL WAKTU: {total_time:.2f} detik ({total_time/60:.2f} menit)")
        print(f"=" * 80)

        # Tampilkan 100 digit pertama dan terakhir
        print()
        print("100 digit pertama:")
        print(result_str[:100])
        print()
        print("100 digit terakhir:")
        print(result_str[-100:])

    except MemoryError as e:
        print(f"✗ MemoryError: Kehabisan memori!")
        print(f"  Waktu sebelum error: {time.time() - start_time:.2f} detik")
        print(f"  {e}")
        sys.exit(1)
    except Exception as e:
        print(f"✗ Error: {e}")
        print(f"  Waktu sebelum error: {time.time() - start_time:.2f} detik")
        sys.exit(1)

if __name__ == "__main__":
    main()
