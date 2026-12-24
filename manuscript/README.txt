Equality in Saha's bound for Ha's spanning-tree problem on adjacent degree sums
Haobo Ma and Wenlin Zhang, 2026
Creative Commons Attribution 4.0 International (CC BY 4.0)

Run tectonic note.tex with Tectonic 0.17.0, or run pdflatex note.tex twice.
The bibliography is included in note.tex.

Theorem 1 classifies the obstructions at equality by a written proof.
Theorem 2 is the spanning-tree assertion of Saha's Theorem 1.1 in
contrapositive form. Section 4 identifies the Lean declarations for the
obstruction bound, the sufficient conditions and the outside count.

Optional finite check
Run python3 check.py with assertions enabled. For orders 1 through 6 it
enumerates all labelled trees, propagates the least possible maximum
adjacent degree sum to their supergraphs and tests Theorem 2 by searching
independent sets, for 2 <= k <= n. Theorem 1 is tested in both directions
whenever n=kq+2 and q>=2. The independent part is detected as n-q vertices
with the same q neighbours. The only applicable pair in this range is
(k,q)=(2,2).

Each row gives n, a list and a dictionary. List index 0 is the number of
connected graphs, index 1 is unused, and index k counts graphs without
a suitable tree. The dictionary gives counts of the joins by k. Expect
27476 connected graphs in total and 30 joins in the last row.
