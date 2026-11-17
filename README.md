# CS1005 Discrete Structures — Network Motifs in an Email Network

Finding statistically significant 3-node directed network motifs in department subgraphs of the SNAP `email-Eu-core` dataset.

## Group Members
- **Member 1:** Umair Zer Ghaffari (`25i-0732`)
- **Member 2:** Abdullah Abdul Munaf (`25i-1053`)
- **Member 3:** Ahmed Shifak (`25i-0164`)

## Group Parameters ($R$)
- **Roll-number last 4 digits:** `0732, 1053, 0164`
- **$R$ (sum):** `1949`
- **Pair index ($R \bmod 190$):** `49` $\rightarrow$ `(i, j) = (2, 15)`
- **Selected Departments:** Dept `<top20[2]>` and Dept `<top20[15]>` *(fill in after running `main.py`)*
- **Random networks ($20 + (R \bmod 31)$):** `47`
- **Swap attempts per network ($(5 + (R \bmod 6)) \times |E|$):** `10 * |E|`
- **Base random seed:** `1949` (network $i$ uses `R + i`)

## How to Run
1. Install `matplotlib` (all other modules use the Python standard library):
   ```bash
   pip install matplotlib
