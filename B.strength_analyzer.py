import numpy as np
from itertools import combinations

def create_base_block(n):
    """Create n x n cyclic base block B with entries 0..n-1: B[u,v] = (v-u) mod n"""
    B = np.zeros((n, n), dtype=int)
    for u in range(n):
        for v in range(n):
            B[u, v] = (v - u) % n
    return B

def horizontal_flip(block):
    return np.fliplr(block)

def vertical_flip(block):
    return np.flipud(block)

def create_dihedral_type1(n):
    """Create Type-I dihedral composite M (2n x 2n) from base B"""
    B = create_base_block(n)
    H_B = horizontal_flip(B)
    V_B = vertical_flip(B)
    HV_B = horizontal_flip(V_B)  # same as vertical_flip(H_B)
    M = np.block([[B, H_B],
                  [V_B, HV_B]])
    return M

def create_natural_matrix_py(n):
    """Create 2n x 2n natural matrix N as Python nested lists of Python ints:
       N[i][j] = 2n * i + j + 1
    """
    size = 2 * n
    N = [[2 * n * i + j + 1 for j in range(size)] for i in range(size)]
    return N

def get_symbol_sets(M, N, n):
    """
    Given numpy M (2n x 2n) and Python N (2n x 2n), return dict of symbol -> sorted list of Python ints.
    """
    symbol_sets = {r: [] for r in range(n)}
    size = 2 * n
    for i in range(size):
        for j in range(size):
            r = int(M[i, j])  # symbol index
            symbol_sets[r].append(int(N[i][j]))
    # sort for determinism
    for r in symbol_sets:
        symbol_sets[r].sort()
    return symbol_sets

def power_sums_of_list(lst, k):
    """Compute k-th power sum with Python ints (exact)."""
    s = 0
    for v in lst:
        s += v ** k
    return s

def print_table_and_checks(symbol_sets, n):
    """Compute 1..5 power sums, print table, and check strengths."""
    # header
    header_cols = ["Set", "Sum of 1-th powers", "2nd", "3rd", "4th", "5th"]
    # compute
    power_sums = {r: [power_sums_of_list(symbol_sets[r], k) for k in range(1, 6)] for r in range(n)}

    # print header
    print("\nNumber of elements in each set: {}".format(len(next(iter(symbol_sets.values())))))
    print()
    fmt_head = "{:<8}{:>20}{:>20}{:>20}{:>22}{:>22}"
    print(fmt_head.format(*header_cols))
    print("-" * 112)
    # print rows
    fmt_row = "{:<8}{:>20,}{:>20,}{:>20,}{:>22,}{:>22,}"
    for r in range(n):
        sums = power_sums[r]
        print(fmt_row.format(f"S_{r}", sums[0], sums[1], sums[2], sums[3], sums[4]))

    # Global Strength-3: all sets equal for k=1,2,3?
    strength3_ok = all(power_sums[r][k] == power_sums[0][k] for r in range(1, n) for k in range(3))
    if strength3_ok:
        print("\n✓ Qualifies as Amicable-like Sets ❤︎❤︎❤︎ (Strength 3: global match for 1st–3rd powers)")
    else:
        print("\n✗ Does NOT qualify as Amicable-like Sets (global match for 1st–3rd powers failed)")

    # Pairwise Strength-5: check pairs (r, n-r)
    pairs = []
    for r in range(1, (n - 1) // 2 + 1):
        s_r = power_sums[r]
        s_nr = power_sums[n - r]
        if all(s_r[k] == s_nr[k] for k in range(5)):
            pairs.append((r, n - r))
    # Also, for even n, check r = n//2 self-dual
    self_dual = None
    if n % 2 == 0:
        mid = n // 2
        s_mid = power_sums[mid]
        if all(s_mid[k] == s_mid[k] for k in range(5)):  # trivially True; just mark existence
            self_dual = mid

    if pairs:
        print("\n--- Pairs that match up to the 5th power (Strength 5) ---")
        for a, b in pairs:
            print(f"  Pair (S_{a}, S_{b}) match for 1st–5th powers (Strength 5).")
    else:
        # As additional helpful info, run a full pairwise scan to show any pairs that match up to 5
        found_any = False
        for i, j in combinations(range(n), 2):
            if all(power_sums[i][k] == power_sums[j][k] for k in range(5)):
                if not found_any:
                    print("\n--- Other pairs that match up to the 5th power ---")
                    found_any = True
                print(f"  Pair (S_{i}, S_{j}) match for 1st–5th powers (Strength 5).")
        if not found_any:
            print("\nNo pairs were found that match all 1st–5th power sums.")

    return power_sums, strength3_ok, pairs, self_dual

def main():
    print("="*70)
    print("Verification of Amicable-like Sets from Dihedral Block Tiling (Type I)")
    print("="*70)

    try:
        n = int(input("\nEnter the value for n to test (integer >= 2): "))
    except Exception:
        print("Invalid input. Please enter an integer >= 2.")
        return
    if n < 2:
        print("n must be >= 2.")
        return

    print("\n" + "="*70)
    print(f"Checking n = {n} (Type I)")
    print("="*70)

    # Build structures
    M = create_dihedral_type1(n)          # numpy array
    N = create_natural_matrix_py(n)       # python nested lists of ints
    symbol_sets = get_symbol_sets(M, N, n)

    power_sums, strength3_ok, pairs, self_dual = print_table_and_checks(symbol_sets, n)

    print("\n" + "="*70)
    print(f"Verification complete for n = {n}.")
    print("="*70)

if __name__ == "__main__":
    main()
