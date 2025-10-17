# -*- coding: utf-8 -*-
"""
Dihedral Block Composite Visualizer
===================================
This script visualizes the construction method presented in the paper
"Systematic Construction of Amicable Numbers of Strength 5 by
Dihedral Block Configuration" based on a given parameter n.

Usage:
1. Run this script from your terminal:
   python visualize_dihedral_blocks_en.py
2. When prompted, enter an integer n (>= 2) and press Enter.
3. A plot window will appear showing the visualization.
4. Close the plot to enter a new value for n.
5. To exit the program, enter 'q'.
"""

import numpy as np
import matplotlib.pyplot as plt

def create_dihedral_block(n):
    """
    Generates the Type-I dihedral block composite based on n.

    Args:
        n (int): An integer >= 2, defining the size of the cyclic base block.

    Returns:
        numpy.ndarray: The 2n x 2n dihedral block composite matrix.
    """
    # Step 1: Create the cyclic base block B
    # B[u,v] = (v-u) mod n
    B = np.array([[(v - u) % n for v in range(n)] for u in range(n)])

    # Step 2: Apply reflection operations and assemble the composite M
    # M = [[B, H(B)], [V(B), H(V(B))]]
    # H(B) is a horizontal flip (np.fliplr), V(B) is a vertical flip (np.flipud)
    M = np.block([
        [B, np.fliplr(B)],
        [np.flipud(B), np.flipud(np.fliplr(B))]
    ])
    return M

def visualize_block(matrix, n):
    """
    Displays the given matrix as a color-coded plot using matplotlib.

    Args:
        matrix (numpy.ndarray): The matrix to display.
        n (int): The parameter n, used for titles and color mapping.
    """
    fig, ax = plt.subplots(figsize=(9, 9), dpi=100)
    
    # Select a colormap based on n.
    # Use a categorical map for small n for clear color distinction.
    # Use a continuous map for large n.
    cmap = plt.get_cmap('Paired', n) if n <= 12 else plt.get_cmap('viridis', n)
    
    # Plot the matrix. interpolation='nearest' keeps pixels square.
    im = ax.imshow(matrix, cmap=cmap, interpolation='nearest')

    # Add a colorbar to show the mapping from colors to symbol indices.
    cbar = fig.colorbar(im, ax=ax, ticks=np.arange(n), spacing='proportional')
    cbar.set_label('Symbol Index $s_r$', rotation=270, labelpad=20, fontsize=14)

    # Set title and labels.
    ax.set_title(f'Dihedral Block Composite (Type I), n = {n}', fontsize=18, pad=20)
    
    # Display a grid to separate the cells.
    size = 2 * n
    ax.set_xticks(np.arange(size) - 0.5, minor=True)
    ax.set_yticks(np.arange(size) - 0.5, minor=True)
    ax.grid(which="minor", color="white", linestyle='-', linewidth=1.5)
    
    # Highlight the boundaries of the four main blocks with a thicker line.
    ax.axhline(n - 0.5, color='black', linewidth=3)
    ax.axvline(n - 0.5, color='black', linewidth=3)
    
    # Hide axis ticks as they are not needed.
    ax.tick_params(which="major", bottom=False, left=False, labelbottom=False, labelleft=False)

    plt.tight_layout()
    plt.show()

def main():
    """
    Main execution function. Handles user input and calls the visualization.
    """
    print("=" * 55)
    print(" Dihedral Block Composite Visualization Tool")
    print("=" * 55)
    
    while True:
        try:
            prompt = "Enter a value for n (integer >= 2, or 'q' to quit): "
            user_input = input(prompt)
            
            if user_input.lower() == 'q':
                print("Exiting the program. Thank you for using it.")
                break
            
            n = int(user_input)
            
            if n < 2:
                print("Error: n must be an integer greater than or equal to 2.")
                continue
            
            print(f"Generating and displaying the dihedral block composite for n = {n}...")
            dihedral_matrix = create_dihedral_block(n)
            visualize_block(dihedral_matrix, n)

        except ValueError:
            print("Error: Please enter a valid integer or 'q'.")
        except Exception as e:
            print(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    main()
