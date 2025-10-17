# 💞 Soaisu Verification Toolkit

A suite of Python programs for verifying and visualizing the **Soaisu (相愛数)** conjecture through cyclic and dihedral block constructions.
These tools allow both **batch verification** across many parameters and **detailed analysis** for specific ( n ).
All programs rely solely on **integer arithmetic** for exact reproducibility.

---

## 🔹 Program A — `batch_verifier.py`

**Purpose:**
Performs **batch verification** of the *Soaisu* conjecture across a range of parameters ( n ).
This program generates **cyclic** and **dihedral composite matrices** (Type I structure),
computes power sums, and automatically checks for **Strength-3** and **Strength-5** consistency among the generated symbol sets.

**Features:**

* Automatically tests ( n = 2 ) to ( 100 )
* Computes **power sums** up to the 5th order
* Detects **global Soaisu consistency** (Strength ❤︎❤︎❤︎)
* Identifies **paired symmetry** (Strength ❤︎❤︎❤︎❤︎❤︎ between ( A_r ) and ( A_{n-r} ))
* Outputs a concise verification table

**Usage:**

```bash
python batch_verifier.py
```

**Sample Output:**

```
n   Str-3   Str-5   Status
------------------------------
2   PASS    PASS    ✓
3   PASS    FAIL    ✗
...
Verification complete for n = 2 to 100
```

**Notes:**

* Each test constructs a ( 2n \times 2n ) dihedral matrix using the relation
  ( M = \begin{bmatrix} B & H(B) \ V(B) & H(V(B)) \end{bmatrix} )
  where ( B[u,v] = (v - u) \bmod n ).
* The resulting Soaisu sets ( A_r = { N[i,j] \mid M[i,j] = r } )
  are verified for equality in 1st–5th power sums.
* This program provides **global verification** across all ( n ), complementing the interactive analysis in Program B.

---

## 🔹 Program B — `strength_analyzer.py`

**Purpose:**
Performs **interactive, detailed analysis** of *Soaisu* structures for a single parameter ( n ).
It computes and compares **power sums** for each set ( S_r ),
detects *Strength-5* (❤︎❤︎❤︎❤︎❤︎) pairs, and highlights self-dual symmetry.

**Features:**

* Displays **power sums** (1st–5th degree, extensible to higher orders)
* Detects **Strength-5 pairs** ( (S_r, S_{n-r}) )
* Recognizes **self-dual sets** for even ( n )
* Outputs results in a **tabular academic format**

**Usage:**

```bash
python strength_analyzer.py
```

**Interactive Prompt:**

```
Enter the value for n to test (integer ≥ 2): 8
```

**Sample Output:**

```
Number of elements in each set: 16

Set     Sum of 1st powers     2nd             3rd             4th             5th
----------------------------------------------------------------------------------------
S_0              4,112         703,152        135,268,352     27,774,472,464    5,944,279,304,192
S_1              4,112         703,152        135,268,352     27,763,118,352    5,936,984,287,232
...

✓ Qualifies as Soaisu Sets ❤︎❤︎❤︎ (Strength 3: global match for 1st–3rd powers)

--- Pairs that match up to the 5th power (Strength 5) ---
  Pair (S_1, S_7) match for 1st–5th powers (Strength 5)
  Pair (S_2, S_6) match for 1st–5th powers (Strength 5)
  Pair (S_3, S_5) match for 1st–5th powers (Strength 5)
```

**Notes:**

* Computation uses exact integer arithmetic (no rounding).
* Results can be extended to higher-order powers (e.g., up to 20th).
* Designed for *structural exploration* of Soaisu symmetry.

---

## 🔹 Program C — `dihedral_block_visualizer.py`

**Purpose:**
Provides a **graphical visualization** of the *dihedral block composition* underlying the Soaisu construction method.
Each block represents one of the ( n ) symbolic classes, showing rotational and reflective symmetries.

**Features:**

* Generates **2n × 2n** colored matrix plots
* Visualizes **fourfold dihedral symmetry**
* Enables intuitive understanding of block pairing in Soaisu systems

**Usage:**

```bash
python dihedral_block_visualizer.py
```

**Interactive Prompt:**

```
Enter the value for n to visualize (integer ≥ 2): 10
```

A matplotlib window will display the dihedral composite pattern,
with each color representing a distinct symbol class.

---

## 🧮 Requirements

* Python ≥ 3.8
* NumPy ≥ 1.22
* Matplotlib ≥ 3.5

Install dependencies:

```bash
pip install numpy matplotlib
```

---

## 🧾 License

This project is released under the **MIT License**,
allowing open academic and educational reuse.
See the `LICENSE` file for details.

---

## 📚 Citation

If you use this toolkit in academic work, please cite as:

> Kenichi Takemura, *Verification of Soaisu Structures via Dihedral Block Composition*,
> GitHub Repository:

