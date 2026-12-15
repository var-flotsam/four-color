# Certificates rewritten as combinations of chord lifts of four-term identities (ring size 10 version)

Written by `python -m src.stage3_identity_rewrite_r10`; every combination listed was verified in exact
integer arithmetic on all ring colourings, and again from the text of its terms alone. An experiment; see `notes/cloud-rewrite-77.md`. A generator
`[+w1 -w2 -w3 +w4] on ring vertices S with chords D` is the four-term identity
n(w1) - n(w2) - n(w3) + n(w4) = 0 of the cycle through S, lifted to the whole ring.
"Positions" is the number of ring colourings on which the lifted generator is not zero.
Solver statements (linear and integer programmes) are floating point; "optimal" for a reduced
set of generators says nothing about all generators.

## 1:merge (ring size 6)

- certificate: 6 non-zero entries, 12 sums when checked directly, reducer `2~6 3~5`
- generators: 69 after removing duplicates (by ring size of the four-term identity: {'4': 27, '5': 30, '6': 12}), 732 non-zero entries
- exact, modulo 1048573: rank of the sums 15, rank of the generators 16, colourings 31; the generators span every identity, so a rational combination exists
- only the 42 generators with at most 8 positions (rank modulo the prime 15), linear programme (floating point): The problem is infeasible. (HiGHS Status 8: model_status is Infeasible; primal_status is None)
- only the 63 generators with at most 16 positions (rank modulo the prime 15), linear programme (floating point): The problem is infeasible. (HiGHS Status 8: model_status is Infeasible; primal_status is None)
- linear programme (floating point), cost of a generator = Euclidean length of the generator: smallest cost found 11.602188 with 15 generators after 1 rounds of column generation, 0.0 s; no generator prices in, so optimal over all generators
- reweighted linear programme, round 1; 69 columns (columns the column generation ended with): ; 15 generators; exact check passed (rounded to denominators at most 720); 0.0 s
- reweighted linear programme, round 2; 69 columns (columns the column generation ended with): ; 15 generators; exact check passed (rounded to denominators at most 720); 0.0 s
- reweighted linear programme, round 3; 69 columns (columns the column generation ended with): ; 15 generators; exact check passed (rounded to denominators at most 720); 0.0 s
- integer, sum |c|; 15 columns (the generators used by the rational combinations found above): The problem is infeasible. (HiGHS Status 8: model_status is Infeasible; primal_status is None); exact check not passed; 0.0 s
- integer, sum |c|; 22 columns (those, and the generators with |dual.g| >= (1 - 1e-6) w in the last linear programme): The problem is infeasible. (HiGHS Status 8: model_status is Infeasible; primal_status is None); exact check not passed; 0.0 s
- integer, sum |c|; 69 columns (the working set of the column generation): Optimization terminated successfully. (HiGHS Status 7: Optimal); 8 generators, sum of |coefficients| 8.0; solver bound 8.000; exact check passed; 2.1 s
- integer, number of generators (|c| <= 6); 20 columns (the generators used by the combinations found above): Optimization terminated successfully. (HiGHS Status 7: Optimal); 8 generators; solver bound 8.000; exact check passed; 0.2 s
- integer, number of generators (|c| <= 6); 69 columns (all generators): Optimization terminated successfully. (HiGHS Status 7: Optimal); 7 generators; solver bound 7.000; exact check passed; 64.0 s
- neighbourhood: integer, sum w |c|; 22 columns (generators with at most 0 positions outside the 25 positions touched by the certificate and the 7-generator combination): Optimization terminated successfully. (HiGHS Status 7: Optimal); 7 generators, sum of |coefficients| 9.0; solver bound 22.659; exact check passed; 0.0 s
- neighbourhood: fewest generators, real |c| <= 2; 22 columns (generators with at most 0 positions outside the 25 positions touched by the certificate and the 7-generator combination): Optimization terminated successfully. (HiGHS Status 7: Optimal); 6 generators; solver bound 6.000; exact check passed (rounded to denominators at most 720); 0.3 s
- neighbourhood: integer, sum w |c|; 65 columns (generators with at most 4 positions outside the 25 positions touched by the certificate and the 7-generator combination): Optimization terminated successfully. (HiGHS Status 7: Optimal); 7 generators, sum of |coefficients| 9.0; solver bound 22.659; exact check passed; 1.2 s
- peak memory 154 MB

### Integer combination with the fewest generators found: 7 generators

From: integer programme for the number of generators on all generators. By ring size of the four-term identity: {'4': 1, '5': 3, '6': 3}; denominators [1]; sum of |coefficients| 12 (about 12.000). Not shown to be the fewest possible.

- -2 × [+ababac -abacad -abcbac +abcdac]  (4 positions)
- -2 × [+ababcb -abacbc -abcbdb +abcdbd]  (4 positions)
- 3 × [+abcbab -abcbac -abcbdb +abcbdc]  (4 positions)
- -1 × [+ababc -abacd -abcbc +abcdc] on ring vertices 1,2,3,4,5  (8 positions)
- 1 × [+abcac -abcad -abcbc +abcbd] on ring vertices 1,2,4,5,6  (8 positions)
- -2 × [-abcab +abcac +abcdb -abcdc] on ring vertices 1,3,4,5,6  (8 positions)
- 1 × [+abab -abac -abcb +abcd] on ring vertices 1,2,3,4  (25 positions)

### Rational combination with the fewest generators found: 6 generators

From: programme for the number of generators on the 22 generators with at most 0 positions outside the 25 positions touched by the certificate and the 7-generator combination; rounded to denominators at most 720. By ring size of the four-term identity: {'4': 2, '5': 3, '6': 1}; denominators [1, 2]; sum of |coefficients| 9/2 (about 4.500). Not shown to be the fewest possible.

- -1 × [+abacac -abacad -abacbc +abacbd]  (4 positions)
- 1/2 × [+ababc -abacb -abcbd +abcdb] on ring vertices 1,2,3,4,6  (8 positions)
- 1/2 × [+abcab -abcac -abcdb +abcdc] on ring vertices 1,2,4,5,6  (8 positions)
- 1/2 × [+ababc -abacd -abcbc +abcdc] on ring vertices 2,3,4,5,6  (8 positions)
- 1 × [+abab -abac -abcb +abcd] on ring vertices 1,4,5,6  (25 positions)
- -1 × [+abab -abac -abcb +abcd] on ring vertices 1,4,5,6 with chords 1-3  (14 positions)

## 77:merge (ring size 10)

- certificate: 12 non-zero entries, 176 sums when checked directly, reducer `1~3~5 6~10 7~9`
- generators: 85040 after removing duplicates (by ring size of the four-term identity: {'4': 24650, '5': 32060, '6': 18600, '7': 7140, '8': 2080, '9': 450, '10': 60}), 21699620 non-zero entries
- exact, modulo 1048573: rank of the sums 603, rank of the generators 1858, colourings 2461; the generators span every identity, so a rational combination exists
- only the 510 generators with at most 8 positions (rank modulo the prime 390), linear programme (floating point): The problem is infeasible. (HiGHS Status 8: model_status is Infeasible; primal_status is None)
- only the 2270 generators with at most 16 positions (rank modulo the prime 1302), linear programme (floating point): The problem is infeasible. (HiGHS Status 8: model_status is Infeasible; primal_status is None)
- only the 7210 generators with at most 32 positions (rank modulo the prime 1811), linear programme (floating point): The problem is infeasible. (HiGHS Status 8: model_status is Infeasible; primal_status is None)
- only the 18100 generators with at most 64 positions (rank modulo the prime 1856), linear programme (floating point): The problem is infeasible. (HiGHS Status 8: model_status is Infeasible; primal_status is None)
- linear programme (floating point), cost of a generator = Euclidean length of the generator: smallest cost found 89.88466 with 95 generators after 4 rounds of column generation, 901.9 s; NOT shown optimal over all generators (stopped: solver: Time limit reached. (HiGHS Status 13: model_status is Time limit reached; primal_status is Feasible))
- reweighted linear programme, round 1; 8000 columns (columns the column generation ended with): ; 82 generators; exact check passed (rounded to denominators at most 720); 87.5 s
- reweighted linear programme, round 2; 8000 columns (columns the column generation ended with): ; 80 generators; exact check passed (rounded to denominators at most 720); 79.2 s
- reweighted linear programme, round 3; 8000 columns (columns the column generation ended with): ; 80 generators; exact check passed (rounded to denominators at most 720); 68.5 s
- integer, sum |c|; 100 columns (the generators used by the rational combinations found above): The problem is infeasible. (HiGHS Status 8: model_status is Infeasible; primal_status is None); exact check not passed; 0.0 s
- integer, sum |c|; 4783 columns (those, and the generators with |dual.g| >= (1 - 1e-6) w in the last linear programme): Time limit reached. (HiGHS Status 13: model_status is Time limit reached; primal_status is None); exact check not passed; 300.2 s
- integer, sum |c|; 16257 columns (the working set of the column generation): skipped (size)
- neighbourhood: integer, sum w |c|; 691 columns (generators with at most 0 positions outside the 716 positions touched by the certificate and the 80-generator combination): The problem is infeasible. (HiGHS Status 8: model_status is Infeasible; primal_status is None); exact check not passed; 0.2 s
- neighbourhood: fewest generators, real |c| <= 2; 691 columns (generators with at most 0 positions outside the 716 positions touched by the certificate and the 80-generator combination): Time limit reached. (HiGHS Status 13: Time limit reached); 58 generators; solver bound 18.000; exact check passed (rounded to denominators at most 720); 780.0 s
- neighbourhood: integer, sum w |c|; 936 columns (generators with at most 4 positions outside the 716 positions touched by the certificate and the 80-generator combination): The problem is infeasible. (HiGHS Status 8: model_status is Infeasible; primal_status is None); exact check not passed; 0.6 s
- peak memory 1459 MB

### Rational combination with the fewest generators found: 58 generators

From: programme for the number of generators on the 691 generators with at most 0 positions outside the 716 positions touched by the certificate and the 80-generator combination; rounded to denominators at most 720. By ring size of the four-term identity: {'6': 18, '7': 11, '8': 18, '9': 7, '10': 4}; denominators [2, 4, 8]; sum of |coefficients| 15 (about 15.000). Not shown to be the fewest possible.

- -1/4 × [+ababcbadad -abacbcadad -abcbdbacac +abcdbdacac]  (4 positions)
- -1/4 × [+abacacabab -abacadabab -abacbcabab +abacbdabab]  (4 positions)
- -1/4 × [+abacacacab -abacacacad -abcacacacb +abcacacacd]  (4 positions)
- 1/4 × [+abcacdcdcb -abcadcdcdb -abcbcdcdcb +abcbdcdcdb]  (4 positions)
- 1/4 × [+abcadadab -abcadadac -abcdadadb +abcdadadc] on ring vertices 1,2,3,4,6,7,8,9,10  (8 positions)
- 1/4 × [+abacacacb -abacacacd -abcacacab +abcacacad] on ring vertices 1,2,3,5,6,7,8,9,10  (8 positions)
- 1/4 × [+abacacdcb -abacadcdb -abacbcdcb +abacbdcdb] on ring vertices 1,2,4,5,6,7,8,9,10  (8 positions)
- -1/4 × [+abcbcadab -abcbcadac -abcbcdadb +abcbcdadc] on ring vertices 1,2,4,5,6,7,8,9,10  (8 positions)
- 1/4 × [-abcabadad +abcacadad +abcdbadad -abcdcadad] on ring vertices 1,3,4,5,6,7,8,9,10  (8 positions)
- -1/4 × [+abacacdcb -abacadcdb -abacbcdcb +abacbdcdb] on ring vertices 2,3,4,5,6,7,8,9,10  (8 positions)
- -1/2 × [+abcacabab -abcadabab -abcbcabab +abcbdabab] on ring vertices 2,3,4,5,6,7,8,9,10  (8 positions)
- 1/4 × [+abacacab -abacadab -abacbcab +abacbdab] on ring vertices 1,2,3,4,5,6,7,8  (28 positions)
- -1/4 × [+abacacab -abacadab -abacbcab +abacbdab] on ring vertices 1,2,3,4,5,6,7,8 with chords 1-9  (16 positions)
- -1/4 × [+abcacdcb -abcadcdb -abcbcdcb +abcbdcdb] on ring vertices 1,2,3,4,5,8,9,10  (28 positions)
- 1/4 × [+abcacdcb -abcadcdb -abcbcdcb +abcbdcdb] on ring vertices 1,2,3,4,5,8,9,10 with chords 5-7  (16 positions)
- -1/4 × [+ababcdad -abacbdad -abcbdcac +abcdbcac] on ring vertices 1,2,3,4,6,7,8,9  (16 positions)
- 1/4 × [+ababacac -abacadad -abcbacac +abcdacac] on ring vertices 1,2,3,4,7,8,9,10  (28 positions)
- -1/4 × [+ababacac -abacadad -abcbacac +abcdacac] on ring vertices 1,2,3,4,7,8,9,10 with chords 4-6  (16 positions)
- 1/2 × [+abacacab -abacacad -abcacacb +abcacacd] on ring vertices 1,2,3,4,7,8,9,10  (28 positions)
- -1/2 × [+abacacab -abacacad -abcacacb +abcacacd] on ring vertices 1,2,3,4,7,8,9,10 with chords 4-6  (16 positions)
- -1/4 × [+abacacab -abacacad -abcacacb +abcacacd] on ring vertices 1,2,3,4,7,8,9,10 with chords 5-7  (16 positions)
- -1/4 × [+abacacab -abacacad -abcacacb +abcacacd] on ring vertices 1,2,3,6,7,8,9,10 with chords 3-5  (16 positions)
- 1/4 × [+ababacac -abacadad -abcbacac +abcdacac] on ring vertices 1,4,5,6,7,8,9,10  (28 positions)
- -1/2 × [+ababacac -abacadad -abcbacac +abcdacac] on ring vertices 1,4,5,6,7,8,9,10 with chords 1-3  (16 positions)
- 1/4 × [+ababcbcb -abacbcbc -abcbdbdb +abcdbdbd] on ring vertices 2,3,4,5,6,7,8,9  (28 positions)
- -1/4 × [+ababcbcb -abacbcbc -abcbdbdb +abcdbdbd] on ring vertices 2,3,4,5,6,7,8,9 with chords 2-10  (16 positions)
- 1/4 × [+abacabdb -abacadbd -abcacbdb +abcacdbd] on ring vertices 2,3,4,5,6,7,8,9  (28 positions)
- 1/4 × [-abacabdb +abacadbd +abcacbdb -abcacdbd] on ring vertices 2,3,4,5,6,7,8,9 with chords 1-9  (16 positions)
- -1/4 × [+ababcbcd -abacbcbd -abcbdbdc +abcdbdbc] on ring vertices 2,3,4,5,7,8,9,10  (16 positions)
- -1/4 × [+abacacb -abacacd -abcacab +abcacad] on ring vertices 1,2,3,7,8,9,10  (80 positions)
- 1/4 × [+abacacb -abacacd -abcacab +abcacad] on ring vertices 1,2,3,7,8,9,10 with chords 3-6, 4-6  (32 positions)
- -1/4 × [-abcadab +abcadac +abcdadb -abcdadc] on ring vertices 1,2,3,7,8,9,10 with chords 4-7, 5-7  (32 positions)
- 1/4 × [+abcadab -abcadac -abcdadb +abcdadc] on ring vertices 1,2,4,7,8,9,10  (56 positions)
- -1/4 × [-abacacb +abacacd +abcacab -abcacad] on ring vertices 1,2,6,7,8,9,10 with chords 2-4, 4-6  (32 positions)
- -1/4 × [+ababcac -abacdad -abcbcac +abcdcac] on ring vertices 3,4,5,6,7,8,9  (80 positions)
- 1/4 × [+ababcac -abacdad -abcbcac +abcdcac] on ring vertices 3,4,5,6,7,8,9 with chords 1-9, 2-9  (32 positions)
- 1/4 × [+ababcac -abacdad -abcbcac +abcdcac] on ring vertices 3,4,5,6,7,8,9 with chords 2-9, 2-10  (32 positions)
- 1/4 × [+ababcac -abacdad -abcbcac +abcdcac] on ring vertices 3,4,5,6,7,8,9 with chords 2-10, 3-10  (32 positions)
- 1/4 × [+ababcbd -abacbcd -abcbdbc +abcdbdc] on ring vertices 4,5,6,7,8,9,10 with chords 2-10, 3-10  (32 positions)
- 1/4 × [-ababcbd +abacbcd +abcbdbc -abcdbdc] on ring vertices 4,5,6,7,8,9,10 with chords 2-4  (56 positions)
- -1/4 × [-abacab +abacad +abcacb -abcacd] on ring vertices 1,2,7,8,9,10 with chords 3-5  (160 positions)
- -1/4 × [+abacab -abacad -abcacb +abcacd] on ring vertices 1,2,7,8,9,10 with chords 4-7  (196 positions)
- 1/4 × [+abacab -abacad -abcacb +abcacd] on ring vertices 1,2,7,8,9,10 with chords 4-6, 4-7  (112 positions)
- 1/4 × [-abacab +abacad +abcacb -abcacd] on ring vertices 1,2,7,8,9,10 with chords 3-7, 4-6, 4-7  (64 positions)
- 1/4 × [-abacab +abacad +abcacb -abcacd] on ring vertices 1,2,7,8,9,10 with chords 3-5, 3-7, 5-7  (64 positions)
- -1/4 × [+ababcb -abacbc -abcbdb +abcdbd] on ring vertices 2,3,4,5,8,9  (196 positions)
- 1/4 × [+ababcb -abacbc -abcbdb +abcdbd] on ring vertices 2,3,4,5,8,9 with chords 5-7  (112 positions)
- 1/4 × [+ababcb -abacbc -abcbdb +abcdbd] on ring vertices 2,3,4,7,8,9 with chords 2-10  (112 positions)
- 1/4 × [-ababcb +abacbc +abcbdb -abcdbd] on ring vertices 2,3,4,7,8,9 with chords 5-7, 2-10  (64 positions)
- -1/4 × [+ababcb -abacbc -abcbdb +abcdbd] on ring vertices 2,3,6,7,8,9  (196 positions)
- -1/4 × [-ababcb +abacbc +abcbdb -abcdbd] on ring vertices 2,3,6,7,8,9 with chords 1-9  (112 positions)
- -1/4 × [-ababcb +abacbc +abcbdb -abcdbd] on ring vertices 2,3,6,7,8,9 with chords 4-6  (112 positions)
- -1/4 × [+ababcb -abacbc -abcbdb +abcdbd] on ring vertices 2,3,6,7,8,9 with chords 4-6, 1-9  (64 positions)
- -1/8 × [-ababcb +abacbc +abcbdb -abcdbd] on ring vertices 4,5,6,7,8,9 with chords 1-9  (160 positions)
- -1/8 × [-ababcb +abacbc +abcbdb -abcdbd] on ring vertices 4,5,6,7,8,9 with chords 3-9  (160 positions)
- -1/4 × [+ababcb -abacbc -abcbdb +abcdbd] on ring vertices 4,5,6,7,8,9 with chords 3-10  (196 positions)
- 1/8 × [+ababcb -abacbc -abcbdb +abcdbd] on ring vertices 4,5,6,7,8,9 with chords 1-3  (160 positions)
- -1/8 × [+ababcb -abacbc -abcbdb +abcdbd] on ring vertices 4,5,6,7,8,9 with chords 1-9, 3-9, 1-3  (64 positions)
