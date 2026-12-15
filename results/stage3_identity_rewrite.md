# Certificates rewritten as combinations of chord lifts of four-term identities

Written by `python -m src.stage3_identity_rewrite`; every combination below was verified exactly
(coefficients solved as fractions, then sum of coefficient × generator compared with the certificate in integers).
An experiment; see `notes/cloud-rewrite-158.md`. A generator `[+w1 -w2 -w3 +w4] on ring vertices S with chords D`
is the four-term identity n(w1) - n(w2) - n(w3) + n(w4) = 0 of the cycle through S, lifted.
"Sums" is the number of non-empty sums that the direct check B^T y = 0 has to add up.

## 1:merge (ring size 6): 6 entries, 12 sums; 6 generators

- Generators available: 69; rank 16; identities 16; invariant factors [1] (exact). Every integer identity is an integer combination: yes.
- Exhaustive search (exact): no combination with rational coefficients uses fewer than 6 generators. Exactly 1: 0 sets, 0 integer. Exactly 2: 0 sets, 0 integer. Exactly 3: 0 sets, 0 integer. Exactly 4: 0 sets, 0 integer. Exactly 5: 0 sets, 0 integer. Exactly 6: 4 sets, 0 integer.
- Smallest number proved: with rational coefficients yes; with integer coefficients yes.
- Heuristic search: 200 restarts, 5578 exchanges, 3.9 s (limit 300.0 s, load average 5.6).

### Fewest generators found: 6 (denominators [1, 2], largest coefficient 1)

- -1 × [+abacac -abacad -abacbc +abacbd]
- 1/2 × [+ababc -abacb -abcbd +abcdb] on ring vertices 1,2,3,4,6
- 1/2 × [+abcab -abcac -abcdb +abcdc] on ring vertices 1,2,4,5,6
- 1/2 × [+ababc -abacd -abcbc +abcdc] on ring vertices 2,3,4,5,6
- 1 × [+abab -abac -abcb +abcd] on ring vertices 1,4,5,6
- -1 × [+abab -abac -abcb +abcd] on ring vertices 1,4,5,6 with chords 1-3

### Fewest generators found with integer coefficients: 7 (denominators [1], largest coefficient 2)

- -2 × [+ababac -abacad -abcbac +abcdac]
- -2 × [+ababcb -abacbc -abcbdb +abcdbd]
- 1 × [+abacac -abacad -abacbc +abacbd]
- 1 × [+abcbab -abcbac -abcbdb +abcbdc]
- 1 × [+abcdac -abcdad -abcdbc +abcdbd]
- -1 × [+ababc -abacd -abcbc +abcdc] on ring vertices 1,2,3,4,5
- 1 × [+abab -abac -abcb +abcd] on ring vertices 1,2,3,4

## 5:merge (ring size 8): 22 entries, 65 sums; 110 generators

- Generators available: 2534; rank 183; identities 183; invariant factors [1] (exact). Every integer identity is an integer combination: yes.
- Exhaustive search (exact): no combination with rational coefficients uses fewer than 4 generators. Exactly 1: 0 sets, 0 integer. Exactly 2: 0 sets, 0 integer. Exactly 3: 0 sets, 0 integer.
- Smallest number proved: with rational coefficients no; with integer coefficients no.
- Heuristic search: 10 restarts, 946 exchanges, 300.0 s (limit 300.0 s, load average 6.9).

### Fewest generators found: 110 (denominators [1, 2], largest coefficient 14)

- -6 × [+ababcacb -ababcadb -ababcbcb +ababcbdb]
- 3 × [+ababcbad -abacbcad -abcbdbac +abcdbdac]
- -2 × [+ababcbcb -abacbcbc -abcbdbdb +abcdbdbd]
- -1 × [+abacacab -abacadab -abacbcab +abacbdab]
- -1 × [+abacdcac -abacdcad -abacdcbc +abacdcbd]
- 1 × [+abcacbab -abcadbab -abcbcbab +abcbdbab]
- -2 × [+abcacdab -abcadcab -abcbcdab +abcbdcab]
- 2 × [+abcdcacb -abcdcadb -abcdcbcb +abcdcbdb]
- -1 × [+ababcad -abacbad -abcbdac +abcdbac] on ring vertices 1,2,3,4,5,6,7
- 1/2 × [+abcdacb -abcdadb -abcdbcb +abcdbdb] on ring vertices 1,2,3,4,5,6,7
- 3/2 × [+ababcad -abacbad -abcbdac +abcdbac] on ring vertices 1,2,3,4,5,6,8
- 3/2 × [+ababcbc -abacbcb -abcbdbd +abcdbdb] on ring vertices 1,2,3,4,5,6,8
- -10 × [+abcbabd -abcbacd -abcbdbd +abcbdcd] on ring vertices 1,2,3,4,5,6,8
- 10 × [+abcbadb -abcbadc -abcbdab +abcbdac] on ring vertices 1,2,3,4,5,6,8
- 4 × [+ababcbd -abacbcd -abcbdbc +abcdbdc] on ring vertices 1,2,3,4,5,7,8
- 3 × [-abacabd +abacadb +abcacbd -abcacdb] on ring vertices 1,2,3,4,5,7,8
- -2 × [+abacacd -abacadc -abacbcd +abacbdc] on ring vertices 1,2,3,4,5,7,8
- 2 × [+abcbadb -abcbadc -abcbdab +abcbdac] on ring vertices 1,2,3,4,5,7,8
- -1 × [+ababcad -abacbad -abcbdac +abcdbac] on ring vertices 1,2,3,4,6,7,8
- -1 × [+ababcbc -abacbcb -abcbdbd +abcdbdb] on ring vertices 1,2,3,4,6,7,8
- -1/2 × [+abcdcac -abcdcad -abcdcbc +abcdcbd] on ring vertices 1,2,3,4,6,7,8
- -14 × [-ababcad +abacbad +abcbdac -abcdbac] on ring vertices 1,2,3,5,6,7,8
- 2 × [+abacacb -abacacd -abcacab +abcacad] on ring vertices 1,2,3,5,6,7,8
- 13 × [+abacacd -abacadc -abacbcd +abacbdc] on ring vertices 1,2,3,5,6,7,8
- 3 × [+abacbdb -abacdbd -abcabdb +abcadbd] on ring vertices 1,2,3,5,6,7,8
- -8 × [-abcacdc +abcadcd +abcbcdc -abcbdcd] on ring vertices 1,2,3,5,6,7,8
- -14 × [+abcdacb -abcdadb -abcdbcb +abcdbdb] on ring vertices 1,2,3,5,6,7,8
- -1/2 × [+ababcac -ababcad -ababcbc +ababcbd] on ring vertices 1,2,4,5,6,7,8
- -1 × [-ababcbc +abacbcb +abcbdbd -abcdbdb] on ring vertices 1,2,4,5,6,7,8
- -3 × [+abacacd -abacadc -abacbcd +abacbdc] on ring vertices 1,2,4,5,6,7,8
- -3 × [+abcacab -abcadab -abcbcab +abcbdab] on ring vertices 1,3,4,5,6,7,8
- -3 × [+abcacdc -abcadcd -abcbcdc +abcbdcd] on ring vertices 1,3,4,5,6,7,8
- 2 × [-abcadab +abcadac +abcdadb -abcdadc] on ring vertices 1,3,4,5,6,7,8
- 2 × [-abcbcab +abcbcac +abcbcdb -abcbcdc] on ring vertices 1,3,4,5,6,7,8
- 3/2 × [+abcdacb -abcdadb -abcdbcb +abcdbdb] on ring vertices 1,3,4,5,6,7,8
- 1 × [+abcdcac -abcdcad -abcdcbc +abcdcbd] on ring vertices 1,3,4,5,6,7,8
- 1 × [+ababcac -abacdad -abcbcac +abcdcac] on ring vertices 2,3,4,5,6,7,8
- -8 × [-abacacd +abacadc +abacbcd -abacbdc] on ring vertices 2,3,4,5,6,7,8
- 1 × [+abcacab -abcadab -abcbcab +abcbdab] on ring vertices 2,3,4,5,6,7,8
- -5 × [-abcadab +abcadac +abcdadb -abcdadc] on ring vertices 2,3,4,5,6,7,8
- -1 × [+abcbabd -abcbacd -abcbdbd +abcbdcd] on ring vertices 2,3,4,5,6,7,8
- 1 × [+abcacb -abcadb -abcbcb +abcbdb] on ring vertices 1,2,3,4,5,6 with chords 6-8
- 2 × [+abcadb -abcadc -abcdab +abcdac] on ring vertices 1,2,3,4,5,6 with chords 6-8
- -1/2 × [+ababcb -abacbc -abcbdb +abcdbd] on ring vertices 1,2,3,4,5,7
- 1 × [+abacac -abacad -abacbc +abacbd] on ring vertices 1,2,3,4,5,7
- -1 × [+ababac -abacad -abcbac +abcdac] on ring vertices 1,2,3,4,5,8 with chords 5-7
- 2 × [-abacab +abacad +abcacb -abcacd] on ring vertices 1,2,3,4,5,8 with chords 6-8
- 2 × [-abcabd +abcacd +abcdbd -abcdcd] on ring vertices 1,2,3,4,6,7
- 1 × [+abacbd -abacdb -abcabd +abcadb] on ring vertices 1,2,3,4,6,8
- -1 × [+abcacd -abcadc -abcbcd +abcbdc] on ring vertices 1,2,3,4,6,8
- 2 × [-abcabd +abcacd +abcdbd -abcdcd] on ring vertices 1,2,3,4,7,8 with chords 5-7
- 1 × [+abcacd -abcadc -abcbcd +abcbdc] on ring vertices 1,2,3,4,7,8 with chords 5-7
- -1 × [-ababcd +abacbd +abcbdc -abcdbc] on ring vertices 1,2,3,5,6,7
- -3 × [+abacab -abacad -abcacb +abcacd] on ring vertices 1,2,3,5,6,7
- 5/2 × [-abcacb +abcadb +abcbcb -abcbdb] on ring vertices 1,2,3,5,6,7
- 10 × [+abcdac -abcdad -abcdbc +abcdbd] on ring vertices 1,2,3,5,6,7
- 4 × [+abacac -abacad -abacbc +abacbd] on ring vertices 1,2,3,5,6,8
- -5/2 × [-abcacd +abcadc +abcbcd -abcbdc] on ring vertices 1,2,3,5,6,8
- 6 × [+abcdac -abcdad -abcdbc +abcdbd] on ring vertices 1,2,3,5,6,8
- 8 × [-abcabd +abcacd +abcdbd -abcdcd] on ring vertices 1,2,3,5,7,8
- -1 × [-abcadb +abcadc +abcdab -abcdac] on ring vertices 1,2,3,6,7,8 with chords 4-6
- 1 × [+abacac -abacad -abacbc +abacbd] on ring vertices 1,2,4,5,6,7
- 1 × [+abcacb -abcadb -abcbcb +abcbdb] on ring vertices 1,2,4,5,6,7
- 3/2 × [-abcbab +abcbac +abcbdb -abcbdc] on ring vertices 1,2,4,5,6,8
- 1 × [-abacac +abacad +abacbc -abacbd] on ring vertices 1,2,4,5,7,8
- 1/2 × [-abcbab +abcbac +abcbdb -abcbdc] on ring vertices 1,2,4,5,7,8
- 3 × [+abacab -abacad -abcacb +abcacd] on ring vertices 1,2,5,6,7,8 with chords 2-4
- -1 × [+abacac -abacad -abacbc +abacbd] on ring vertices 1,2,5,6,7,8 with chords 2-4
- 1 × [+abacac -abacad -abacbc +abacbd] on ring vertices 1,2,5,6,7,8 with chords 3-5
- 4 × [-abacbd +abacdb +abcabd -abcadb] on ring vertices 1,2,5,6,7,8 with chords 3-5
- 1 × [+abcbab -abcbac -abcbdb +abcbdc] on ring vertices 1,2,5,6,7,8 with chords 3-5
- -2 × [+abcdac -abcdad -abcdbc +abcdbd] on ring vertices 1,3,4,5,6,7
- 8 × [+abacab -abacad -abcacb +abcacd] on ring vertices 1,3,4,5,6,8
- -1 × [+abcbab -abcbac -abcbdb +abcbdc] on ring vertices 1,3,4,5,6,8
- -2 × [-ababcd +abacbd +abcbdc -abcdbc] on ring vertices 1,3,4,5,7,8
- 1 × [-abcbab +abcbac +abcbdb -abcbdc] on ring vertices 1,3,4,6,7,8
- -6 × [-abcabd +abcacd +abcdbd -abcdcd] on ring vertices 1,3,5,6,7,8
- 7/2 × [+abcacb -abcadb -abcbcb +abcbdb] on ring vertices 1,3,5,6,7,8
- 1 × [+abacab -abacad -abcacb +abcacd] on ring vertices 1,4,5,6,7,8 with chords 1-3
- 1 × [+abacab -abacad -abcacb +abcacd] on ring vertices 1,4,5,6,7,8 with chords 2-4
- 2 × [-abcabd +abcacd +abcdbd -abcdcd] on ring vertices 1,4,5,6,7,8 with chords 2-4
- -1 × [+abcbab -abcbac -abcbdb +abcbdc] on ring vertices 1,4,5,6,7,8
- 1 × [+abcdac -abcdad -abcdbc +abcdbd] on ring vertices 1,4,5,6,7,8 with chords 2-4
- 4 × [-abacac +abacad +abacbc -abacbd] on ring vertices 2,3,4,5,6,7 with chords 7-1
- -1/2 × [+abacbd -abacdb -abcabd +abcadb] on ring vertices 2,3,4,5,6,7 with chords 8-2
- 1/2 × [+abcadb -abcadc -abcdab +abcdac] on ring vertices 2,3,4,5,6,7 with chords 8-2
- -1/2 × [+abcabd -abcacd -abcdbd +abcdcd] on ring vertices 2,3,4,5,6,8
- -1 × [-abacab +abacad +abcacb -abcacd] on ring vertices 2,3,4,6,7,8
- 3/2 × [-abcbab +abcbac +abcbdb -abcbdc] on ring vertices 2,3,4,6,7,8
- -5/2 × [-ababcd +abacbd +abcbdc -abcdbc] on ring vertices 2,3,5,6,7,8
- -1/2 × [+abacab -abacad -abcacb +abcacd] on ring vertices 2,3,5,6,7,8
- -2 × [-abacbd +abacdb +abcabd -abcadb] on ring vertices 2,4,5,6,7,8
- -1 × [+abcacd -abcadc -abcbcd +abcbdc] on ring vertices 2,4,5,6,7,8
- -1 × [+abcabd -abcacd -abcdbd +abcdcd] on ring vertices 3,4,5,6,7,8 with chords 8-2
- -3 × [-abcadb +abcadc +abcdab -abcdac] on ring vertices 3,4,5,6,7,8 with chords 1-3
- -2 × [+abacb -abacd -abcab +abcad] on ring vertices 1,2,3,4,6 with chords 7-1
- -1 × [-abcab +abcac +abcdb -abcdc] on ring vertices 1,2,3,5,7
- 1 × [-ababc +abacd +abcbc -abcdc] on ring vertices 1,2,3,6,8 with chords 4-6
- 1 × [+abcab -abcac -abcdb +abcdc] on ring vertices 1,3,4,5,7
- -12 × [-abacb +abacd +abcab -abcad] on ring vertices 1,3,5,6,8
- -3 × [-abcab +abcac +abcdb -abcdc] on ring vertices 1,4,5,6,7 with chords 2-4
- 1 × [+ababc -abacb -abcbd +abcdb] on ring vertices 1,5,6,7,8 with chords 1-4, 2-4
- 1 × [-abacb +abacd +abcab -abcad] on ring vertices 2,3,4,5,6 with chords 6-1, 7-1
- 1 × [+ababc -abacd -abcbc +abcdc] on ring vertices 2,3,4,5,8 with chords 5-7
- -1/2 × [-abcab +abcac +abcdb -abcdc] on ring vertices 2,3,4,5,8 with chords 5-7
- 8 × [+ababc -abacb -abcbd +abcdb] on ring vertices 2,3,6,7,8 with chords 3-5
- -1 × [+abcac -abcad -abcbc +abcbd] on ring vertices 2,3,6,7,8 with chords 3-5
- -11/2 × [-ababc +abacb +abcbd -abcdb] on ring vertices 2,5,6,7,8 with chords 3-5
- -1/2 × [+abcab -abcac -abcdb +abcdc] on ring vertices 2,5,6,7,8 with chords 3-5
- 1 × [+ababc -abacb -abcbd +abcdb] on ring vertices 4,5,6,7,8 with chords 1-3, 1-4

### Fewest generators found with integer coefficients: none found

## 8:merge (ring size 8): 28 entries, 83 sums; 123 generators

- Generators available: 2534; rank 183; identities 183; invariant factors [1] (exact). Every integer identity is an integer combination: yes.
- Exhaustive search (exact): no combination with rational coefficients uses fewer than 4 generators. Exactly 1: 0 sets, 0 integer. Exactly 2: 0 sets, 0 integer. Exactly 3: 0 sets, 0 integer.
- Smallest number proved: with rational coefficients no; with integer coefficients no.
- Heuristic search: 12 restarts, 916 exchanges, 300.1 s (limit 300.0 s, load average 7.0).

### Fewest generators found: 123 (denominators [1, 2], largest coefficient 15)

- -5 × [+ababcbcb -abacbcbc -abcbdbdb +abcdbdbd]
- 1 × [+ababcdad -abacbdad -abcbdcac +abcdbcac]
- 5 × [+abacacab -abacacad -abcacacb +abcacacd]
- -6 × [+abacacab -abacadab -abacbcab +abacbdab]
- -1 × [+abcacbab -abcadbab -abcbcbab +abcbdbab]
- 2 × [+abcacdab -abcadcab -abcbcdab +abcbdcab]
- 2 × [+abcbcadb -abcbcadc -abcbcdab +abcbcdac]
- 6 × [+abcdcdac -abcdcdad -abcdcdbc +abcdcdbd]
- 4 × [+ababcac -abacdad -abcbcac +abcdcac] on ring vertices 1,2,3,4,5,6,7
- -12 × [+abcabad -abcacad -abcdbad +abcdcad] on ring vertices 1,2,3,4,5,6,7
- 1 × [+abcacdb -abcadcb -abcbcdb +abcbdcb] on ring vertices 1,2,3,4,5,6,7
- 2 × [+abcadab -abcadac -abcdadb +abcdadc] on ring vertices 1,2,3,4,5,6,7
- 3 × [+abcbabd -abcbacd -abcbdbd +abcbdcd] on ring vertices 1,2,3,4,5,6,7
- 5 × [+abcdacb -abcdadb -abcdbcb +abcdbdb] on ring vertices 1,2,3,4,5,6,7
- -9/2 × [+abcdcac -abcdcad -abcdcbc +abcdcbd] on ring vertices 1,2,3,4,5,6,7
- 4 × [+ababcbc -abacbcb -abcbdbd +abcdbdb] on ring vertices 1,2,3,4,5,6,8
- 9 × [+abacbdb -abacdbd -abcabdb +abcadbd] on ring vertices 1,2,3,4,5,6,8
- -10 × [+abcacdb -abcadcb -abcbcdb +abcbdcb] on ring vertices 1,2,3,4,5,6,8
- -4 × [+abcacdc -abcadcd -abcbcdc +abcbdcd] on ring vertices 1,2,3,4,5,6,8
- -4 × [+abcbabd -abcbacd -abcbdbd +abcbdcd] on ring vertices 1,2,3,4,5,6,8
- 9 × [+ababcad -abacbad -abcbdac +abcdbac] on ring vertices 1,2,3,4,5,7,8
- 5/2 × [+abacacb -abacacd -abcacab +abcacad] on ring vertices 1,2,3,4,5,7,8
- 9 × [+abacacd -abacadc -abacbcd +abacbdc] on ring vertices 1,2,3,4,5,7,8
- -3 × [+abacbdb -abacdbd -abcabdb +abcadbd] on ring vertices 1,2,3,4,5,7,8
- -2 × [+abcadab -abcadac -abcdadb +abcdadc] on ring vertices 1,2,3,4,5,7,8
- 11 × [-abcbabd +abcbacd +abcbdbd -abcbdcd] on ring vertices 1,2,3,4,5,7,8
- -1 × [+ababcac -ababcad -ababcbc +ababcbd] on ring vertices 1,2,3,4,6,7,8
- -12 × [+ababcad -abacbad -abcbdac +abcdbac] on ring vertices 1,2,3,4,6,7,8
- 2 × [+ababcbd -abacbcd -abcbdbc +abcdbdc] on ring vertices 1,2,3,4,6,7,8
- -11 × [+abacabd -abacadb -abcacbd +abcacdb] on ring vertices 1,2,3,4,6,7,8
- -3 × [-abacacb +abacadb +abacbcb -abacbdb] on ring vertices 1,2,3,4,6,7,8
- 9 × [-abcabad +abcacad +abcdbad -abcdcad] on ring vertices 1,2,3,4,6,7,8
- 6 × [-abcbadb +abcbadc +abcbdab -abcbdac] on ring vertices 1,2,3,4,6,7,8
- 3 × [+ababcac -ababcad -ababcbc +ababcbd] on ring vertices 1,2,3,5,6,7,8
- -3 × [-ababcbd +abacbcd +abcbdbc -abcdbdc] on ring vertices 1,2,3,5,6,7,8
- 2 × [+abacabd -abacadb -abcacbd +abcacdb] on ring vertices 1,2,3,5,6,7,8
- -4 × [+abcdacb -abcdadb -abcdbcb +abcdbdb] on ring vertices 1,2,3,5,6,7,8
- -6 × [+abcdcac -abcdcad -abcdcbc +abcdcbd] on ring vertices 1,2,3,5,6,7,8
- 4 × [-ababcbc +abacbcb +abcbdbd -abcdbdb] on ring vertices 1,2,4,5,6,7,8
- 3 × [-ababcbd +abacbcd +abcbdbc -abcdbdc] on ring vertices 1,2,4,5,6,7,8
- 1 × [+abacacb -abacadb -abacbcb +abacbdb] on ring vertices 1,2,4,5,6,7,8
- -11 × [+abcabad -abcacad -abcdbad +abcdcad] on ring vertices 1,2,4,5,6,7,8
- -5 × [+abcacdc -abcadcd -abcbcdc +abcbdcd] on ring vertices 1,2,4,5,6,7,8
- 3 × [+abcbabd -abcbacd -abcbdbd +abcbdcd] on ring vertices 1,2,4,5,6,7,8
- -15 × [+abcdcac -abcdcad -abcdcbc +abcdcbd] on ring vertices 1,2,4,5,6,7,8
- 5/2 × [+ababcac -ababcad -ababcbc +ababcbd] on ring vertices 1,3,4,5,6,7,8
- -5 × [-ababcad +abacbad +abcbdac -abcdbac] on ring vertices 1,3,4,5,6,7,8
- 1 × [+abacacd -abacadc -abacbcd +abacbdc] on ring vertices 1,3,4,5,6,7,8
- 11 × [+abacbdb -abacdbd -abcabdb +abcadbd] on ring vertices 1,3,4,5,6,7,8
- -5 × [+abcacab -abcadab -abcbcab +abcbdab] on ring vertices 1,3,4,5,6,7,8
- -6 × [+abcacdb -abcadcb -abcbcdb +abcbdcb] on ring vertices 1,3,4,5,6,7,8
- -6 × [-abcbadb +abcbadc +abcbdab -abcbdac] on ring vertices 1,3,4,5,6,7,8
- 10 × [+ababcbd -abacbcd -abcbdbc +abcdbdc] on ring vertices 2,3,4,5,6,7,8
- 4 × [-abacacb +abacacd +abcacab -abcacad] on ring vertices 2,3,4,5,6,7,8
- -5 × [+abacacb -abacadb -abacbcb +abacbdb] on ring vertices 2,3,4,5,6,7,8
- -6 × [+abcacab -abcadab -abcbcab +abcbdab] on ring vertices 2,3,4,5,6,7,8
- 1 × [+abcacdb -abcadcb -abcbcdb +abcbdcb] on ring vertices 2,3,4,5,6,7,8
- -4 × [-abcbcab +abcbcac +abcbcdb -abcbcdc] on ring vertices 2,3,4,5,6,7,8
- 1 × [+abcabd -abcacd -abcdbd +abcdcd] on ring vertices 1,2,3,4,5,6
- 3 × [+ababac -abacad -abcbac +abcdac] on ring vertices 1,2,3,4,5,8 with chords 6-8
- -10 × [+abcabd -abcacd -abcdbd +abcdcd] on ring vertices 1,2,3,4,5,8 with chords 5-7
- 2 × [+abcacb -abcadb -abcbcb +abcbdb] on ring vertices 1,2,3,4,5,8 with chords 6-8
- -2 × [+ababac -abacad -abcbac +abcdac] on ring vertices 1,2,3,4,6,8
- 4 × [-abacab +abacad +abcacb -abcacd] on ring vertices 1,2,3,4,6,8
- -2 × [+abcacb -abcadb -abcbcb +abcbdb] on ring vertices 1,2,3,4,6,8
- -1 × [+abcadb -abcadc -abcdab +abcdac] on ring vertices 1,2,3,4,7,8 with chords 5-7
- -6 × [+abacbd -abacdb -abcabd +abcadb] on ring vertices 1,2,3,5,7,8
- -1 × [-abcbab +abcbac +abcbdb -abcbdc] on ring vertices 1,2,3,5,7,8
- -10 × [+ababac -abacad -abcbac +abcdac] on ring vertices 1,2,3,6,7,8 with chords 3-5
- -1 × [+abcabd -abcacd -abcdbd +abcdcd] on ring vertices 1,2,3,6,7,8 with chords 3-5
- 1 × [+abacac -abacad -abacbc +abacbd] on ring vertices 1,2,4,5,6,7
- -1 × [+abcdac -abcdad -abcdbc +abcdbd] on ring vertices 1,2,4,5,6,8
- -1 × [-abcbab +abcbac +abcbdb -abcbdc] on ring vertices 1,2,4,5,7,8
- -2 × [-ababac +abacad +abcbac -abcdac] on ring vertices 1,2,4,6,7,8
- -2 × [+ababcd -abacbd -abcbdc +abcdbc] on ring vertices 1,2,5,6,7,8 with chords 2-4
- -2 × [+abacab -abacad -abcacb +abcacd] on ring vertices 1,2,5,6,7,8
- -3 × [-abacab +abacad +abcacb -abcacd] on ring vertices 1,2,5,6,7,8 with chords 3-5
- 7 × [-abcdac +abcdad +abcdbc -abcdbd] on ring vertices 1,2,5,6,7,8 with chords 2-4
- 3 × [-ababac +abacad +abcbac -abcdac] on ring vertices 1,3,4,5,6,7
- -5 × [+abcbab -abcbac -abcbdb +abcbdc] on ring vertices 1,3,4,5,6,8
- 6 × [+abacbd -abacdb -abcabd +abcadb] on ring vertices 1,3,4,5,7,8
- -2 × [-abcdac +abcdad +abcdbc -abcdbd] on ring vertices 1,3,4,5,7,8
- 3 × [+abcabd -abcacd -abcdbd +abcdcd] on ring vertices 1,3,4,6,7,8
- 1 × [+abacac -abacad -abacbc +abacbd] on ring vertices 1,3,5,6,7,8
- -2 × [-abcbab +abcbac +abcbdb -abcbdc] on ring vertices 1,3,5,6,7,8
- 2 × [+abacac -abacad -abacbc +abacbd] on ring vertices 1,4,5,6,7,8 with chords 2-4
- -2 × [+abcacd -abcadc -abcbcd +abcbdc] on ring vertices 1,4,5,6,7,8 with chords 1-3
- -4 × [-abcbab +abcbac +abcbdb -abcbdc] on ring vertices 1,4,5,6,7,8 with chords 2-4
- 2 × [+ababac -abacad -abcbac +abcdac] on ring vertices 2,3,4,5,6,7 with chords 7-1
- 4 × [+abcadb -abcadc -abcdab +abcdac] on ring vertices 2,3,4,5,6,7 with chords 8-2
- -7/2 × [-abcbab +abcbac +abcbdb -abcbdc] on ring vertices 2,3,4,5,6,7 with chords 7-1
- -2 × [+ababac -abacad -abcbac +abcdac] on ring vertices 2,3,4,5,7,8
- 5 × [-ababcb +abacbc +abcbdb -abcdbd] on ring vertices 2,3,4,5,7,8
- -3 × [-ababcd +abacbd +abcbdc -abcdbc] on ring vertices 2,3,4,6,7,8
- 2 × [+abcabd -abcacd -abcdbd +abcdcd] on ring vertices 2,3,4,6,7,8
- -2 × [-abcdac +abcdad +abcdbc -abcdbd] on ring vertices 2,3,4,6,7,8
- -10 × [+ababcb -abacbc -abcbdb +abcdbd] on ring vertices 2,3,5,6,7,8
- -7 × [-abcacb +abcadb +abcbcb -abcbdb] on ring vertices 2,3,5,6,7,8
- 6 × [-ababcb +abacbc +abcbdb -abcdbd] on ring vertices 2,4,5,6,7,8
- -2 × [+ababac -abacad -abcbac +abcdac] on ring vertices 3,4,5,6,7,8 with chords 8-2
- -3 × [+abcabd -abcacd -abcdbd +abcdcd] on ring vertices 3,4,5,6,7,8 with chords 8-2
- -5 × [+ababc -abacb -abcbd +abcdb] on ring vertices 1,2,3,4,5 with chords 5-7, 7-1
- -3 × [+abcac -abcad -abcbc +abcbd] on ring vertices 1,2,3,4,5 with chords 5-7, 7-1
- 7 × [+abacb -abacd -abcab +abcad] on ring vertices 1,2,3,4,6 with chords 6-8
- -1 × [-abacb +abacd +abcab -abcad] on ring vertices 1,2,3,4,7 with chords 5-7
- 1 × [+ababc -abacd -abcbc +abcdc] on ring vertices 1,2,3,4,8 with chords 4-6, 4-7
- 4 × [-ababc +abacb +abcbd -abcdb] on ring vertices 1,2,3,5,7
- 2 × [-abacb +abacd +abcab -abcad] on ring vertices 1,2,3,5,8 with chords 5-7
- 2 × [+ababc -abacb -abcbd +abcdb] on ring vertices 1,2,3,7,8 with chords 3-6, 4-6
- 1 × [+abcac -abcad -abcbc +abcbd] on ring vertices 1,2,4,5,6 with chords 6-8
- 1 × [-abcac +abcad +abcbc -abcbd] on ring vertices 1,2,6,7,8 with chords 3-5, 3-6
- 4 × [-abcac +abcad +abcbc -abcbd] on ring vertices 1,2,6,7,8 with chords 2-4, 4-6
- -3 × [-abcab +abcac +abcdb -abcdc] on ring vertices 1,3,4,7,8 with chords 4-6
- -2 × [-ababc +abacd +abcbc -abcdc] on ring vertices 1,4,5,6,7 with chords 2-4
- 3 × [-ababc +abacd +abcbc -abcdc] on ring vertices 1,5,6,7,8 with chords 2-5, 3-5
- -3 × [+ababc -abacb -abcbd +abcdb] on ring vertices 2,3,4,5,6 with chords 6-8, 8-2
- -3 × [-abcac +abcad +abcbc -abcbd] on ring vertices 2,3,4,5,6 with chords 6-8, 8-2
- -4 × [-abcab +abcac +abcdb -abcdc] on ring vertices 2,4,5,6,7
- -8 × [-ababc +abacb +abcbd -abcdb] on ring vertices 2,4,5,7,8
- -4 × [+ababc -abacb -abcbd +abcdb] on ring vertices 3,4,5,6,7 with chords 7-1, 7-2
- 1 × [+abacb -abacd -abcab +abcad] on ring vertices 4,5,6,7,8 with chords 8-3, 1-3
- 2 × [-abcac +abcad +abcbc -abcbd] on ring vertices 4,5,6,7,8 with chords 8-3, 1-3
- 1 × [+abab -abac -abcb +abcd] on ring vertices 1,2,3,8 with chords 3-6

### Fewest generators found with integer coefficients: none found
