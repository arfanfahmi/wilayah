#!/usr/bin/env python3
import math
import time
import sys

# Hilangkan limit konversi integer ke string
sys.set_int_max_str_digits(0)

def calculate_factorial(n):
    """Calculate factorial of n"""
    print(f"Menghitung {n}! ...", file=sys.stderr)
    start_time = time.time()

    result = math.factorial(n)

    elapsed = time.time() - start_time

    # Hitung jumlah digit (ini bisa lambat untuk angka sangat besar)
    print("Menghitung jumlah digit...", file=sys.stderr)
    digit_start = time.time()
    num_digits = len(str(result))
    digit_elapsed = time.time() - digit_start

    print(f"Selesai dalam {elapsed:.2f} detik (+ {digit_elapsed:.2f}s untuk menghitung digit)", file=sys.stderr)
    print(f"Jumlah digit: {num_digits:,}", file=sys.stderr)

    return result

if __name__ == "__main__":
    target = 100_000_000_000  # 100 miliar

    # Mari kita coba dengan angka yang semakin besar
    test_values = [
        100_000,      # 100 ribu
        1_000_000,    # 1 juta
        10_000_000,   # 10 juta
        100_000_000,  # 100 juta
        1_000_000_000, # 1 miliar
        # 100_000_000_000  # 100 miliar - kita coba step by step dulu
    ]

    print("=== Perhitungan Faktorial Bertahap ===\n", file=sys.stderr)

    for n in test_values:
        try:
            result = calculate_factorial(n)
            print(f"\n{n}! = {result}\n")
            print("="*80, file=sys.stderr)
        except MemoryError:
            print(f"MemoryError pada {n}!", file=sys.stderr)
            break
        except KeyboardInterrupt:
            print(f"Dihentikan pada {n}!", file=sys.stderr)
            break

    # Sekarang coba yang 100 miliar
    print(f"\nSekarang mencoba {target:,}! ...", file=sys.stderr)
    try:
        result = calculate_factorial(target)
        print(f"\n{target}! = {result}\n")
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
