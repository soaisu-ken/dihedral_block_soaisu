import numpy as np
from collections import defaultdict

def verify_conjecture(n):
    """Verify conjecture for parameter n"""

    # Create cyclic base block B[u,v] = (v-u) mod n
    B = np.array([[(v-u) % n for v in range(n)] for u in range(n)])

    # Create Type-I dihedral block: M = [[B, H(B)], [V(B), H(V(B))]]
    M = np.block([
        [B, np.fliplr(B)],
        [np.flipud(B), np.flipud(np.fliplr(B))]
    ])

    # Create natural matrix N[i,j] = 2n*i + j + 1
    N = np.array([[2*n*i + j + 1 for j in range(2*n)] for i in range(2*n)])

    # Extract sets A_r = {N[i,j] | M[i,j] = r}
    A_sets = defaultdict(list)
    for i in range(2*n):
        for j in range(2*n):
            A_sets[M[i,j]].append(N[i,j])

    # Compute power sums P_k(A_r)
    P = {}
    for r in range(n):
        for k in range(1, 6):
            P[(r, k)] = sum(a**k for a in A_sets[r])

    # Check Strength-3: all A_r have equal P_k for k=1,2,3
    strength3 = all(P[(r, k)] == P[(0, k)]
                    for r in range(1, n) for k in range(1, 4))

    # Check Strength-5: pairs (A_r, A_{n-r}) match for k=1..5
    strength5 = all(P[(r, k)] == P[(n-r, k)]
                    for r in range(1, (n-1)//2 + 1) for k in range(1, 6))

    return strength3, strength5, P

# Verify for n = 2 to 100
print("n   Str-3  Str-5  Status")
print("-" * 30)
for n in range(2, 101):
    s3, s5, _ = verify_conjecture(n)
    status = "✓" if (s3 and s5) else "✗"
    print(f"{n:<4} {'PASS' if s3 else 'FAIL':<7} {'PASS' if s5 else 'FAIL':<7} {status}")

print("\nVerification complete for n = 2 to 100")