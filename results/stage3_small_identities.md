# Smallest identity certificates found

Written by `python -m src.check_small_identities`; every certificate below passed its
exact check. Ring colourings are written as words in a, b, c, d, one letter per ring
vertex 1, 2, …, r, up to renaming the colours. See `lemmas/L004-counting-relations.md`.

## Configuration 1 (ring size 6): merge ring vertices 2~6 3~5

6 non-zero entries, largest 1; 6 extension witnesses; 12 non-empty sums with 36 terms.

Positive entries: ababab, ababcd, abcdab

Negative entries (each must extend into the configuration): ababcb, abacab, abcbad

Extensions (colours of vertices 7 to 10): ababcb by cdad; abacab by cdbd; abcacb by cdbd; abcbad by cadb; abcbcb by cdad; abcdcb by cabd.

Sums (blocks of the partition: colourings with their entries; partitions not listed have none):

- nothing merged: +1·ababab -1·ababcb +1·ababcd -1·abacab -1·abcbad +1·abcdab
- {4,6}: +1·ababab -1·ababcb
- {3,5}: +1·ababab -1·abacab
- {2,4}: +1·ababab -1·ababcb +1·ababcd -1·abcbad
- {2,4,6}: +1·ababab -1·ababcb
- {2,6}: +1·ababab -1·ababcb -1·abacab +1·abcdab
- {2,6} {3,5}: +1·ababab -1·abacab
- {1,3}: +1·ababab -1·ababcb +1·ababcd -1·abacab
- {1,3} {4,6}: +1·ababab -1·ababcb
- {1,3,5}: +1·ababab -1·abacab
- {1,5}: +1·ababab -1·abacab -1·abcbad +1·abcdab
- {1,5} {2,4}: +1·ababab -1·abcbad

The reducer allows 5 ring colourings. Of these, 4 extend into the configuration: abacab, abcacb, abcbcb, abcdcb. The other 1 all have a positive entry: ababab.

## Configuration 2 (ring size 7): contract [(1, 8), (3, 8), (8, 10)]

21 non-zero entries, largest 2; 16 extension witnesses; 32 non-empty sums with 158 terms.

Positive entries: ababcac, ababcbd, 2·ababcdb, abacacb, abacbdb, 2·abacdcd, 2·abcacac, 2·abcbdad, 2·abcdcad, 2·abcdcdb

Negative entries (each must extend into the configuration): ababcbc, 2·ababcdc, abacadc, abacbcb, abacdac, 2·abacdcb, 2·abcadad, 2·abcbcab, abcbcad, abcdcab, 2·abcdcdc

Extensions (colours of vertices 8 to 11): ababcbc by cdad; ababcdc by cdab; abacadc by dbcb; abacbcb by cdad; abacbcd by cdab; abacbdc by cdab; abacdac by dbcb; abacdbc by cbad; abacdbd by dbac; abacdcb by cbad; abacdcd by cbab; abcadad by dbcb; abcbcab by dabc; abcbcad by dabc; abcdcab by dabc; abcdcdc by dbab.

Sums (blocks of the partition: colourings with their entries; partitions not listed have none):

- nothing merged: +1·ababcac -1·ababcbc +1·ababcbd +2·ababcdb -2·ababcdc +1·abacacb -1·abacadc -1·abacbcb +1·abacbdb -1·abacdac -2·abacdcb +2·abacdcd +2·abcacac -2·abcadad -2·abcbcab -1·abcbcad +2·abcbdad -1·abcdcab +2·abcdcad +2·abcdcdb -2·abcdcdc
- {5,7}: +1·ababcac -1·ababcbc -2·ababcdc -1·abacbcb +1·abacbdb +2·abacdcd +2·abcacac -2·abcadad +2·abcbdad -2·abcdcdc
- {4,6}: -1·ababcbc +1·ababcbd +1·abacacb -1·abacbcb -2·abacdcb +2·abacdcd +2·abcacac -2·abcadad +2·abcdcdb -2·abcdcdc
- {4,7}: +2·ababcdb -1·abacadc -1·abacdac -2·abcbcab +2·abcdcad
- {3,5}: +1·abacacb -1·abacadc +2·abcacac -2·abcbcab -1·abcbcad -1·abcdcab +2·abcdcad +2·abcdcdb -2·abcdcdc
- {3,5,7}: +2·abcacac -2·abcdcdc
- {3,6}: +1·ababcac -1·abacdac
- {3,7}: +2·abcacac -2·abcdcdc
- {3,7} {4,6}: +2·abcacac -2·abcdcdc
- {2,4}: +1·ababcac -1·ababcbc +1·ababcbd +2·ababcdb -2·ababcdc -2·abcbcab -1·abcbcad +2·abcbdad
- {2,4} {5,7}: +1·ababcac -1·ababcbc -2·ababcdc +2·abcbdad
- {2,4,6}: -1·ababcbc +1·ababcbd
- {2,4,7}: +2·ababcdb -2·abcbcab
- {2,5}: -1·abacbcb +1·abacbdb
- {2,5,7}: -1·abacbcb +1·abacbdb
- {2,6}: -1·ababcbc +1·ababcbd
- {2,7}: +2·ababcdb +1·abacacb -1·abacbcb +1·abacbdb -2·abacdcb -2·abcbcab -1·abcdcab +2·abcdcdb
- {2,7} {4,6}: +1·abacacb -1·abacbcb -2·abacdcb +2·abcdcdb
- {2,7} {3,5}: +1·abacacb -2·abcbcab -1·abcdcab +2·abcdcdb
- {1,3}: +1·ababcac -1·ababcbc +1·ababcbd +2·ababcdb -2·ababcdc +1·abacacb -1·abacadc -1·abacbcb +1·abacbdb -1·abacdac -2·abacdcb +2·abacdcd
- {1,3} {5,7}: +1·ababcac -1·ababcbc -2·ababcdc -1·abacbcb +1·abacbdb +2·abacdcd
- {1,3} {4,6}: -1·ababcbc +1·ababcbd +1·abacacb -1·abacbcb -2·abacdcb +2·abacdcd
- {1,3} {4,7}: +2·ababcdb -1·abacadc -1·abacdac
- {1,3,5}: +1·abacacb -1·abacadc
- {1,3,6}: +1·ababcac -1·abacdac
- {1,4}: +2·abcacac -2·abcadad
- {1,4} {5,7}: +2·abcacac -2·abcadad
- {1,4,6}: +2·abcacac -2·abcadad
- {1,5}: +1·abacacb -1·abacadc
- {1,6}: +1·ababcac -1·abacdac +2·abcacac -2·abcadad -2·abcbcab -1·abcbcad +2·abcbdad -1·abcdcab +2·abcdcad
- {1,6} {3,5}: +2·abcacac -2·abcbcab -1·abcbcad -1·abcdcab +2·abcdcad
- {1,6} {2,4}: +1·ababcac -2·abcbcab -1·abcbcad +2·abcbdad

The reducer allows 12 ring colourings. Of these, 9 extend into the configuration: ababcbc, ababcdc, abacbcb, abacbcd, abacbdc, abacdbc, abacdbd, abacdcb, abacdcd. The other 3 all have a positive entry: ababcbd, ababcdb, abacbdb.

## Configuration 2 (ring size 7): merge ring vertices 1~3 4~7

19 non-zero entries, largest 3; 14 extension witnesses; 30 non-empty sums with 126 terms.

Positive entries: ababcdb, abacabc, abacbac, 3·abacdbd, abacdcb, 3·abcacdc, abcbcdb, 3·abcbdad, 2·abcdbad, 3·abcdbdc

Negative entries (each must extend into the configuration): ababcac, 2·ababcdc, abacacb, 3·abacbdc, 3·abcadbd, 2·abcbdab, 3·abcdbac, abcdcbd, 3·abcdcdc

Extensions (colours of vertices 8 to 11): ababacb by cdbd; ababcab by cdbd; ababcac by cdbd; ababcdc by cdab; abacacb by cdbd; abacadc by dbcb; abacbdc by cdab; abacdac by dbcb; abacdbc by cbad; abcadbd by dbac; abcbdab by dabc; abcdbac by dacb; abcdcbd by dbac; abcdcdc by dbab.

Sums (blocks of the partition: colourings with their entries; partitions not listed have none):

- nothing merged: -1·ababcac +1·ababcdb -2·ababcdc +1·abacabc -1·abacacb +1·abacbac -3·abacbdc +3·abacdbd +1·abacdcb +3·abcacdc -3·abcadbd +1·abcbcdb -2·abcbdab +3·abcbdad -3·abcdbac +2·abcdbad +3·abcdbdc -1·abcdcbd -3·abcdcdc
- {5,7}: -1·ababcac -2·ababcdc +3·abacdbd +3·abcacdc -3·abcadbd +3·abcbdad -3·abcdcdc
- {4,6}: -1·abacacb +1·abacdcb +3·abcdbdc -3·abcdcdc
- {4,7}: +1·ababcdb +1·abacabc +1·abacbac -3·abacbdc +1·abcbcdb -2·abcbdab +2·abcdbad -1·abcdcbd
- {3,5}: +1·abacabc -1·abacacb +3·abcacdc +1·abcbcdb -1·abcdcbd -3·abcdcdc
- {3,5,7}: +3·abcacdc -3·abcdcdc
- {3,6}: -1·ababcac +1·abacbac
- {3,7}: +3·abcacdc -3·abcdbac +3·abcdbdc -3·abcdcdc
- {3,7} {4,6}: +3·abcdbdc -3·abcdcdc
- {2,4}: -1·ababcac +1·ababcdb -2·ababcdc +1·abcbcdb -2·abcbdab +3·abcbdad
- {2,4} {5,7}: -1·ababcac -2·ababcdc +3·abcbdad
- {2,4,7}: +1·ababcdb +1·abcbcdb -2·abcbdab
- {2,5}: +1·abacbac -3·abacbdc -3·abcdbac +2·abcdbad +3·abcdbdc
- {2,6}: +1·abacabc +3·abacdbd -3·abcadbd -1·abcdcbd
- {2,6} {3,5}: +1·abacabc -1·abcdcbd
- {2,7}: +1·ababcdb -1·abacacb +1·abacdcb +1·abcbcdb -2·abcbdab
- {2,7} {4,6}: -1·abacacb +1·abacdcb
- {2,7} {3,5}: -1·abacacb +1·abcbcdb
- {1,3}: -1·ababcac +1·ababcdb -2·ababcdc +1·abacabc -1·abacacb +1·abacbac -3·abacbdc +3·abacdbd +1·abacdcb
- {1,3} {5,7}: -1·ababcac -2·ababcdc +3·abacdbd
- {1,3} {4,6}: -1·abacacb +1·abacdcb
- {1,3} {4,7}: +1·ababcdb +1·abacabc +1·abacbac -3·abacbdc
- {1,3,5}: +1·abacabc -1·abacacb
- {1,3,6}: -1·ababcac +1·abacbac
- {1,4}: +3·abcacdc -3·abcadbd
- {1,4} {5,7}: +3·abcacdc -3·abcadbd
- {1,5}: +1·abacabc -1·abacacb
- {1,6}: -1·ababcac +1·abacbac -2·abcbdab +3·abcbdad -3·abcdbac +2·abcdbad
- {1,6} {2,4}: -1·ababcac -2·abcbdab +3·abcbdad
- {1,6} {2,5}: +1·abacbac -3·abcdbac +2·abcdbad

The reducer allows 9 ring colourings. Of these, 6 extend into the configuration: ababacb, ababcab, abacadc, abacbdc, abacdac, abacdbc. The other 3 all have a positive entry: ababcdb, abacabc, abacbac.

## Configuration 5 (ring size 8): contract [(4, 11), (6, 12)]

109 non-zero entries, largest 48; 44 extension witnesses; 90 non-empty sums with 1372 terms.

Positive entries: 37·ababacab, 2·ababacac, ababacdc, 4·ababcabc, ababcabd, ababcacb, ababcacd, ababcadb, ababcadc, 7·ababcbac, 13·ababcbdb, ababcdac, ababcdad, 18·ababcdbc, 10·ababcdcb, 10·ababcdcd, 28·abacabab, 39·abacabac, 5·abacadbc, abacadbd, 17·abacadcd, 6·abacbabd, abacbacb, abacbadb, 48·abacbcbd, abacbcdb, 32·abacbdab, abacbdad, abacdabc, abacdabd, abacdacb, abacdadb, 42·abacdcbc, 2·abcabcab, abcabcac, 8·abcabcbc, 2·abcabdab, abcabdac, abcabdad, abcabdbd, abcabdcd, abcacbab, 8·abcacbcb, abcacdab, abcacdac, abcacdad, 2·abcacdbd, 3·abcadbab, abcadbac, 17·abcadbcd, 6·abcadcab, abcadcac, 6·abcbacad, 7·abcbadac, abcbadad, 3·abcbadcd, 7·abcbcabc, 12·abcbcacd, 2·abcbcadc, 10·abcbcdad, 8·abcbcdcd, abcbdacd, 2·abcbdadb, 6·abcbdadc, 41·abcbdbac, 8·abcbdcab, 10·abcbdcbc, 13·abcdbacd, 29·abcdbcac, 6·abcdcabc, 4·abcdcbad, 47·abcdcbcd, 47·abcdcdac, 7·abcdcdcb

Negative entries (each must extend into the configuration): 7·abababab, 46·ababacad, 4·ababacbd, 6·ababcbcb, 19·ababcdbd, 20·abacabdc, 11·abacadac, 42·abacadad, 21·abacbabc, 42·abacbcbc, 17·abacbdcb, 42·abacdbac, 2·abacdbcd, 48·abacdcbd, 8·abacdcdb, 22·abcacbac, 10·abcadbcb, 9·abcadbdc, 10·abcadcbc, 8·abcadcdc, 17·abcbcabd, 41·abcbcbac, 7·abcbcbcd, 37·abcbcdcb, 22·abcbdacb, 27·abcbdcac, 10·abcdabad, 3·abcdabcd, 4·abcdacac, 22·abcdbcab, 47·abcdbdac, 8·abcdcacb, 2·abcdcacd, 2·abcdcbab, 28·abcdcbcb

The reducer allows 62 ring colourings. Of these, 16 extend into the configuration: ababacad, abacadab, abacadad, abacbabc, abacbdab, abacbdbd, abcacbac, abcacbcb, abcacdcd, abcadbcb, abcadcbc, abcbcacb, abcbcacd, abcbcdac, abcbdabc, abcbdacb. The other 46 all have a positive entry: ababacac, ababacdc, ababcabc, ababcabd, ababcacb, ababcacd, ababcadb, ababcadc, ababcdac, ababcdad, ababcdcd, abacadbd, abacbabd, abacbacb, abacbadb, abacbdad, abacdabc, abacdabd, abacdacb, abacdadb, abcabcab, abcabcac, abcabcbc, abcabdab, abcabdac, abcabdad, abcabdbd, abcabdcd, abcacbab, abcacdab, abcacdac, abcacdad, abcacdbd, abcadbab, abcadbac, abcadcab, abcadcac, abcbadac, abcbadad, abcbadcd, abcbcabc, abcbcadc, abcbcdad, abcbcdcd, abcbdacd, abcbdadc.

## Configuration 5 (ring size 8): merge ring vertices 1~7 2~6 3~5

22 non-zero entries, largest 1; 22 extension witnesses; 65 non-empty sums with 274 terms.

Positive entries: ababcdbc, ababcdcb, abacacad, abacadcd, abacbcdb, abacdcbc, abcacbab, abcacdcb, abcbcdad, abcdcbac, abcdcbcd

Negative entries (each must extend into the configuration): ababcdbd, abacabdc, abacacac, abacbdcb, abacdcbd, abacdcdb, abcacbad, abcacdcd, abcbcdac, abcbcdcb, abcdcbab

Extensions (colours of vertices 9 to 13): abababab by bcdcd; abababac by bcdcd; ababcdbd by bcdac; abacabab by bcdcd; abacabac by bcdcd; abacabad by cdbdb; abacabdc by dcbcb; abacacac by cdbdb; abacbdcb by bcdad; abacdcbd by dcbac; abacdcdb by dcbac; abcacbac by cdbdb; abcacbad by cdbdb; abcacdcd by cdbab; abcbcbab by bdadc; abcbcbac by cdadb; abcbcbad by bdadc; abcbcdac by cdabd; abcbcdcb by cdabd; abcdcbab by bdadc; abcdcbac by cdadb; abcdcbad by bdadc.

Sums (blocks of the partition: colourings with their entries; partitions not listed have none):

- nothing merged: +1·ababcdbc -1·ababcdbd +1·ababcdcb -1·abacabdc -1·abacacac +1·abacacad +1·abacadcd +1·abacbcdb -1·abacbdcb +1·abacdcbc -1·abacdcbd -1·abacdcdb +1·abcacbab -1·abcacbad +1·abcacdcb -1·abcacdcd -1·abcbcdac +1·abcbcdad -1·abcbcdcb -1·abcdcbab +1·abcdcbac +1·abcdcbcd
- {6,8}: -1·ababcdbd -1·abacacac +1·abacadcd +1·abacdcbc +1·abcacbab -1·abcacdcd +1·abcbcdad -1·abcdcbab
- {5,7}: +1·ababcdcb -1·abacacac +1·abacacad -1·abacdcdb +1·abcacdcb -1·abcacdcd -1·abcbcdcb +1·abcdcbcd
- {5,8}: +1·ababcdbc +1·abacbcdb -1·abacbdcb -1·abacdcbd -1·abcbcdac +1·abcdcbac
- {4,6}: -1·abacacac +1·abacacad +1·abacbcdb +1·abacdcbc -1·abacdcbd -1·abacdcdb
- {4,6,8}: -1·abacacac +1·abacdcbc
- {4,7}: +1·ababcdbc -1·ababcdbd +1·abacadcd -1·abacbdcb +1·abcacbab -1·abcacbad
- {4,8}: +1·ababcdcb -1·abacabdc -1·abacacac +1·abacdcbc -1·abcbcdcb +1·abcdcbcd
- {4,8} {5,7}: +1·ababcdcb -1·abacacac -1·abcbcdcb +1·abcdcbcd
- {3,5}: -1·abacabdc -1·abacacac +1·abacacad +1·abacadcd +1·abcacbab -1·abcacbad +1·abcacdcb -1·abcacdcd -1·abcbcdac +1·abcbcdad -1·abcbcdcb -1·abcdcbab +1·abcdcbac +1·abcdcbcd
- {3,5} {6,8}: -1·abacacac +1·abacadcd +1·abcacbab -1·abcacdcd +1·abcbcdad -1·abcdcbab
- {3,5,7}: -1·abacacac +1·abacacad +1·abcacdcb -1·abcacdcd -1·abcbcdcb +1·abcdcbcd
- {3,5,8}: -1·abcbcdac +1·abcdcbac
- {3,7}: -1·abacacac +1·abacacad +1·abcacdcb -1·abcacdcd -1·abcbcdcb +1·abcdcbcd
- {3,7} {4,6}: -1·abacacac +1·abacacad
- {3,8}: -1·abcbcdac +1·abcdcbac
- {2,4}: +1·ababcdbc -1·ababcdbd +1·ababcdcb -1·abcbcdac +1·abcbcdad -1·abcbcdcb
- {2,4} {6,8}: -1·ababcdbd +1·abcbcdad
- {2,4} {5,7}: +1·ababcdcb -1·abcbcdcb
- {2,4} {5,8}: +1·ababcdbc -1·abcbcdac
- {2,4,7}: +1·ababcdbc -1·ababcdbd
- {2,4,8}: +1·ababcdcb -1·abcbcdcb
- {2,4,8} {5,7}: +1·ababcdcb -1·abcbcdcb
- {2,5}: +1·abacbcdb -1·abacbdcb
- {2,5,8}: +1·abacbcdb -1·abacbdcb
- {2,6}: -1·abacabdc +1·abcacbab -1·abcacbad -1·abcdcbab +1·abcdcbac +1·abcdcbcd
- {2,6} {3,5}: -1·abacabdc +1·abcacbab -1·abcacbad -1·abcdcbab +1·abcdcbac +1·abcdcbcd
- {2,6,8}: +1·abcacbab -1·abcdcbab
- {2,6,8} {3,5}: +1·abcacbab -1·abcdcbab
- {2,7}: +1·ababcdbc -1·ababcdbd +1·abacdcbc -1·abacdcbd
- {2,7} {4,6}: +1·abacdcbc -1·abacdcbd
- {2,8}: +1·ababcdcb +1·abacbcdb -1·abacbdcb -1·abacdcdb +1·abcacbab +1·abcacdcb -1·abcbcdcb -1·abcdcbab
- {2,8} {5,7}: +1·ababcdcb -1·abacdcdb +1·abcacdcb -1·abcbcdcb
- {2,8} {4,6}: +1·abacbcdb -1·abacdcdb
- {2,8} {4,7}: -1·abacbdcb +1·abcacbab
- {2,8} {3,5}: +1·abcacbab +1·abcacdcb -1·abcbcdcb -1·abcdcbab
- {2,8} {3,5,7}: +1·abcacdcb -1·abcbcdcb
- {2,8} {3,7}: +1·abcacdcb -1·abcbcdcb
- {1,3}: +1·ababcdbc -1·ababcdbd +1·ababcdcb -1·abacabdc -1·abacacac +1·abacacad +1·abacadcd +1·abacbcdb -1·abacbdcb +1·abacdcbc -1·abacdcbd -1·abacdcdb
- {1,3} {6,8}: -1·ababcdbd -1·abacacac +1·abacadcd +1·abacdcbc
- {1,3} {5,7}: +1·ababcdcb -1·abacacac +1·abacacad -1·abacdcdb
- {1,3} {5,8}: +1·ababcdbc +1·abacbcdb -1·abacbdcb -1·abacdcbd
- {1,3} {4,6}: -1·abacacac +1·abacacad +1·abacbcdb +1·abacdcbc -1·abacdcbd -1·abacdcdb
- {1,3} {4,6,8}: -1·abacacac +1·abacdcbc
- {1,3} {4,7}: +1·ababcdbc -1·ababcdbd +1·abacadcd -1·abacbdcb
- {1,3} {4,8}: +1·ababcdcb -1·abacabdc -1·abacacac +1·abacdcbc
- {1,3} {4,8} {5,7}: +1·ababcdcb -1·abacacac
- {1,3,5}: -1·abacabdc -1·abacacac +1·abacacad +1·abacadcd
- {1,3,5} {6,8}: -1·abacacac +1·abacadcd
- {1,3,5,7}: -1·abacacac +1·abacacad
- {1,3,7}: -1·abacacac +1·abacacad
- {1,3,7} {4,6}: -1·abacacac +1·abacacad
- {1,4}: +1·abcacbab -1·abcacbad +1·abcacdcb -1·abcacdcd
- {1,4} {6,8}: +1·abcacbab -1·abcacdcd
- {1,4} {5,7}: +1·abcacdcb -1·abcacdcd
- {1,4,7}: +1·abcacbab -1·abcacbad
- {1,5}: -1·abacabdc -1·abacacac +1·abacacad +1·abacadcd
- {1,5} {6,8}: -1·abacacac +1·abacadcd
- {1,5,7}: -1·abacacac +1·abacacad
- {1,7}: -1·abacacac +1·abacacad +1·abcacbab -1·abcacbad -1·abcbcdac +1·abcbcdad -1·abcdcbab +1·abcdcbac
- {1,7} {4,6}: -1·abacacac +1·abacacad
- {1,7} {3,5}: -1·abacacac +1·abacacad +1·abcacbab -1·abcacbad -1·abcbcdac +1·abcbcdad -1·abcdcbab +1·abcdcbac
- {1,7} {2,4}: -1·abcbcdac +1·abcbcdad
- {1,7} {2,6}: +1·abcacbab -1·abcacbad -1·abcdcbab +1·abcdcbac
- {1,7} {2,6} {3,5}: +1·abcacbab -1·abcacbad -1·abcdcbab +1·abcdcbac

The reducer allows 14 ring colourings. Of these, 13 extend into the configuration: abababab, abababac, abacabab, abacabac, abacabad, abcacbac, abcacbad, abcbcbab, abcbcbac, abcbcbad, abcdcbab, abcdcbac, abcdcbad. The other 1 all have a positive entry: abcacbab.

## Configuration 7 (ring size 9): merge ring vertices 1~3 4~6~8

206 non-zero entries, largest 10; 103 extension witnesses; 230 non-empty sums with 4473 terms.

Positive entries: ababababc, abababcab, 3·abababcbc, abababcbd, 2·abababcdc, ababacbcd, ababacdcb, ababcabac, 2·ababcbabc, ababcbabd, ababcbcad, ababcbcbc, ababcbcbd, 2·ababcbdac, ababcbdbc, ababcbdbd, ababcdacb, 3·ababcdcab, 3·abacabcad, abacacacb, abacacbcb, abacacdcb, 5·abacadadb, 2·abacadbcd, 4·abacadbdc, 5·abacadcdc, 2·abacbcacb, abacbcacd, abacbcbcb, 3·abacbcbcd, abacbcdad, 2·abacbcdcb, abacbcdcd, abacbdcab, abacdabab, abacdacab, 3·abacdcbab, abacdcbad, 2·abacdcbcd, 2·abacdcdac, abacdcdbc, abacdcdcb, abcabacab, abcabcdbc, abcabdbdb, 3·abcacabad, 4·abcacacad, abcacacdc, 2·abcacadcb, 2·abcacdbcd, 2·abcacdbdc, abcacdcbc, abcadabab, 2·abcadacac, abcadbcbc, abcadbdcd, abcadcabc, abcadcbac, 2·abcadcbcd, abcbabcbd, abcbacbcb, 2·abcbacdac, abcbacdbc, 2·abcbacdcb, 2·abcbacdcd, abcbadcdb, 3·abcbcacac, abcbcbdcd, abcbcdadc, abcbcdcab, 2·abcbcdcac, 2·abcbdacab, 2·abcbdacdb, 5·abcbdadab, abcbdbcac, abcbdbcad, abcbdbcbd, 2·abcbdbcdb, 4·abcbdbdcd, abcbdcacb, 4·abcbdcacd, abcbdcbac, 4·abcbdcbcd, 4·abcbdcdcb, abcdabdbd, abcdabdcd, 3·abcdacadc, abcdacbad, 2·abcdacbdb, abcdacdbd, 2·abcdadadb, 3·abcdadadc, 2·abcdadbac, 10·abcdadbdc, 2·abcdadcad, abcdadcbd, abcdadcdb, 7·abcdadcdc, abcdbadab, abcdbdbcd, abcdbdcab, 2·abcdcabab, 2·abcdcabac, 6·abcdcacad, abcdcacbd, 3·abcdcacdc, abcdcdacb, 3·abcdcdbad, abcdcdbcb, 6·abcdcdbdc, 3·abcdcdcbc, abcdcdcdc

Negative entries (each must extend into the configuration): 2·ababcbdad, 3·ababcdadb, 2·ababcdadc, ababcdbac, 5·ababcdbdc, 2·ababcdcad, 6·ababcdcdb, 7·abacacacd, abacacbac, 3·abacacbad, 8·abacacbcd, 2·abacacbdc, 9·abacacdcd, abacadbcb, abacadcbc, abacbcdab, abacbdacb, abacbdcac, 2·abacdabad, abacdacac, 2·abacdbcac, abacdbcad, abacdcacd, abacdcbcb, abacdcbdc, 4·abacdcdab, 2·abacdcdcd, abcacabac, abcacabcd, 4·abcacacac, abcacdbcb, 6·abcadabac, 2·abcadabcd, abcadcacd, abcadcbad, 3·abcadcbcb, 3·abcadcbdc, 2·abcadcdbc, 2·abcadcdcb, 3·abcbabcbc, 5·abcbabdbc, 2·abcbabdcb, abcbacacb, abcbadbdb, 2·abcbadcab, abcbadcad, abcbadcbd, 4·abcbadcdc, 4·abcbcacab, 2·abcbcadab, abcbcadac, 2·abcbcadcb, abcbcbacd, 3·abcbcbcac, abcbcbcad, 2·abcbcbcbc, abcbcbcdc, 3·abcbcbdbc, abcbcbdcb, abcbcdacb, abcbdacad, 3·abcbdadad, 3·abcbdbacd, abcbdbcdc, abcbdbdbd, abcbdcbad, 2·abcbdcdab, 2·abcdabcbd, 2·abcdabcdc, 7·abcdacacd, abcdacbac, abcdacbcb, 2·abcdacbdc, 2·abcdacdbc, 3·abcdacdcb, 2·abcdacdcd, 2·abcdadbdb, 3·abcdadcab, 2·abcdbacab, 2·abcdbdadb, 2·abcdbdbdb, 4·abcdbdbdc, abcdbdcad, abcdbdcbd, 2·abcdbdcdb, abcdbdcdc, 3·abcdcabad, 4·abcdcabdc, 4·abcdcacac, abcdcadad, 2·abcdcdbac, 2·abcdcdbdb, 4·abcdcdcbd, 3·abcdcdcdb

The reducer allows 27 ring colourings. Of these, 15 extend into the configuration: abacacacd, abacacbcb, abacacbcd, abacacdcb, abacacdcd, abacbcacb, abacbcacd, abacbcbcd, abacbcdcb, abacdcacb, abacdcacd, abacdcbcb, abacdcbcd, abacdcdcb, abacdcdcd. The other 12 all have a positive entry: ababababc, abababcbc, abababcbd, ababcbabc, ababcbabd, ababcbcbc, ababcbcbd, ababcbdbc, ababcbdbd, abacacacb, abacbcbcb, abacbcdcd.

## Configuration 8 (ring size 8): no reducer

231 non-zero entries, largest 48; 104 extension witnesses; 91 non-empty sums with 2818 terms.

Positive entries: abababab, abababcb, ababacbc, ababacbd, 24·ababacdc, 2·ababcabc, ababcabd, ababcacb, ababcacd, 12·ababcadb, ababcadc, ababcbab, 2·ababcbac, ababcbad, ababcbcb, ababcbcd, 36·ababcbdb, ababcbdc, ababcdac, ababcdbc, ababcdcb, ababcdcd, 29·abacabad, abacabcb, abacabdb, 27·abacabdc, 48·abacacad, abacacbc, 43·abacacdb, abacacdc, 33·abacadad, 19·abacadbd, abacadcb, abacadcd, abacbabc, abacbabd, abacbacb, abacbacd, abacbadb, abacbcab, abacbcac, 4·abacbcad, abacbcbc, abacbcdc, abacbdab, 21·abacbdbc, 2·abacbdcb, abacbdcd, abacdabd, abacdacb, abacdacd, abacdadb, 41·abacdadc, 33·abacdbac, abacdbcb, abacdbcd, 30·abacdbdb, abacdcab, abacdcac, 14·abacdcad, abacdcbc, abacdcbd, abacdcdb, abacdcdc, abcababd, 6·abcabacb, 9·abcabacd, abcabadb, abcabadc, abcabcab, 12·abcabcac, abcabcad, 5·abcabcdc, abcabdad, 39·abcabdbc, 11·abcacabc, abcacabd, abcacacb, abcacadb, 7·abcacadc, abcacbab, 21·abcacbcb, 48·abcacbcd, 3·abcacbdc, abcacdab, abcacdac, 14·abcacdad, 39·abcadabd, abcadacb, 3·abcadacd, abcadadb, 28·abcadbac, abcadbcb, 11·abcadbdb, abcadcab, 24·abcadcac, abcadcad, abcadcbc, abcadcbd, abcadcdb, 33·abcbabac, abcbabad, 11·abcbabcb, 2·abcbabcd, abcbabdb, abcbabdc, abcbacab, abcbacac, 10·abcbacad, 16·abcbacbc, abcbacbd, abcbacdb, abcbacdc, 12·abcbadab, 3·abcbadad, abcbadbd, abcbadcb, abcbadcd, abcbcabc, abcbcabd, abcbcacb, abcbcacd, abcbcadb, abcbcadc, abcbcbab, abcbcbac, abcbcbad, abcbcdab, abcbcdac, 3·abcbcdad, 2·abcbdabd, abcbdacb, abcbdacd, abcbdadb, abcbdadc, abcbdbad, abcbdbcb, abcbdbcd, 6·abcbdbdb, abcbdbdc, abcbdcab, abcbdcac, abcbdcad, abcbdcbc, abcbdcbd, abcbdcdb, abcbdcdc, 48·abcdabac, abcdabcb, 5·abcdabdb, abcdacab, abcdacbc, abcdacbd, abcdacdb, abcdacdc, 29·abcdadad, abcdadbd, abcdadcb, abcdadcd, abcdbabd, abcdbacb, abcdbacd, abcdbadb, abcdbadc, abcdbcab, abcdbcac, abcdbcad, abcdbcbc, 10·abcdbcbd, abcdbcdb, 21·abcdbcdc, 10·abcdbdab, abcdbdad, 6·abcdbdbc, abcdbdbd, abcdbdcb, abcdbdcd, abcdcabc, abcdcabd, abcdcacb, 10·abcdcadb, 7·abcdcadc, abcdcbab, abcdcbcb, 5·abcdcbdb, abcdcdab, 3·abcdcdac, 5·abcdcdad, abcdcdbc, abcdcdbd, abcdcdcb

Negative entries (each must extend into the configuration): 28·abababcd, 36·ababacac, 36·ababacdb, 18·abacabcd, 27·abacacab, 48·abacacac, 28·abacacbd, 12·abacadbc, 28·abacbadc, 35·abacbcbd, 48·abacbdbd, 40·abacdabc, 29·abacdbab, 32·abacdbad, 21·abacdbdc, 28·abcabcdb, 36·abcabdac, abcabdcb, 40·abcacacd, 16·abcacbad, 17·abcacbdb, 43·abcadadc, 34·abcadbab, 45·abcadbcd, 40·abcadcdc, 26·abcbabab, 17·abcbcbdb, 19·abcbcbdc, 19·abcbcdcd, 30·abcbdabc, 17·abcbdbab, 10·abcdabad, 47·abcdabdc, 48·abcdacac, 11·abcdacad, 44·abcdadab, 3·abcdadbc, 7·abcdcacd, 19·abcdcbac, 9·abcdcbcd

## Configuration 8 (ring size 8): contract [(1, 14), (7, 14), (9, 14)]

56 non-zero entries, largest 2; 52 extension witnesses; 90 non-empty sums with 712 terms.

Positive entries: abababab, ababcacd, ababcbdb, ababcdac, ababcdbd, 2·abacabdc, abacadad, abacbcad, abacbdab, abacdadc, abcabcbc, abcabcdc, abcabdbc, abcacbab, abcacbcd, abcacdac, abcacdbd, abcadabc, abcadbac, abcadcad, abcbadab, abcbcbcd, 2·abcdabac, abcdacab, abcdacbc, abcdadad, abcdbdab, abcdcadc, abcdcbab, abcdcbdc, abcdcdcd

Negative entries (each must extend into the configuration): ababcdab, abacabcd, 2·abacacac, abacacbd, 2·abacbdbd, 2·abacdabc, 2·abacdbad, abcabcdb, abcabdab, 2·abcabdac, abcacacd, abcacbad, 2·abcacbdb, 2·abcadcdc, abcbabab, abcbadac, abcbcbcb, abcbcbdc, abcbcdcd, abcbdabc, abcdabdc, abcdacac, abcdacad, abcdadab, 2·abcdcbac

The reducer allows 41 ring colourings. Of these, 35 extend into the configuration: abababac, ababacab, ababacac, ababacad, ababcdab, ababcdad, abacabab, abacabac, abacabad, abacacab, abacacac, abacacad, abacadab, abacadac, abacadad, abacbdac, abacbdad, abacdbab, abacdbac, abacdbad, abcacbac, abcacbad, abcadbab, abcadbac, abcadbad, abcdabab, abcdabac, abcdabad, abcdacac, abcdacad, abcdadab, abcdadac, abcdadad, abcdcbac, abcdcbad. The other 6 all have a positive entry: abababab, ababcdac, abacbdab, abcacbab, abcdacab, abcdcbab.

## Configuration 8 (ring size 8): merge ring vertices 1~3~5~7

28 non-zero entries, largest 1; 25 extension witnesses; 83 non-empty sums with 408 terms.

Positive entries: abababab, abacabad, abacadbd, abacbcdb, abacdadc, abacdbac, abcababc, abcabcac, abcadbad, abcadbdc, abcbcbcd, abcbcdad, abcdadad, abcdcdac

Negative entries (each must extend into the configuration): ababacac, abacacac, abacacbd, abacbadc, abacdbad, abacdbdc, abcabdbd, abcacbac, abcacbad, abcadadc, abcbcbcb, abcbdbac, abcdacac, abcdbdab

Extensions (colours of vertices 9 to 14): abababac by acdcdb; ababacab by acdcbd; ababacac by acdcbd; ababacad by acdcdb; abacabab by acdbcd; abacabac by acdbcb; abacabad by acdbcb; abacacab by adcbdc; abacacac by acdbdb; abacacad by acdbdb; abacacbd by adcbdc; abacadab by acdbcd; abacadac by acdbcb; abacadad by acdbcb; abacbadc by adcdcb; abacdbad by acdbcb; abacdbdc by acdbcb; abcabdbd by bdadac; abcacbac by acdbdb; abcacbad by acdbdb; abcadadc by acdbcb; abcbcbcb by bcadad; abcbdbac by bcdacd; abcdacac by acdbdb; abcdbdab by bcdacd.

Sums (blocks of the partition: colourings with their entries; partitions not listed have none):

- nothing merged: +1·abababab -1·ababacac +1·abacabad -1·abacacac -1·abacacbd +1·abacadbd -1·abacbadc +1·abacbcdb +1·abacdadc +1·abacdbac -1·abacdbad -1·abacdbdc +1·abcababc +1·abcabcac -1·abcabdbd -1·abcacbac -1·abcacbad -1·abcadadc +1·abcadbad +1·abcadbdc -1·abcbcbcb +1·abcbcbcd +1·abcbcdad -1·abcbdbac -1·abcdacac +1·abcdadad -1·abcdbdab +1·abcdcdac
- {6,8}: +1·abababab -1·ababacac -1·abacacac +1·abacadbd +1·abcabcac -1·abcabdbd -1·abcbcbcb +1·abcbcdad -1·abcdacac +1·abcdadad
- {5,7}: +1·abababab -1·ababacac +1·abacabad -1·abacacac +1·abacdadc -1·abacdbdc +1·abcababc -1·abcabdbd -1·abcadadc +1·abcadbdc -1·abcbcbcb +1·abcbcbcd -1·abcdacac +1·abcdadad
- {5,8}: +1·abacbcdb -1·abacdbad -1·abcacbac +1·abcadbad -1·abcdbdab +1·abcdcdac
- {4,6}: +1·abababab -1·abacacac -1·abacacbd +1·abacbcdb +1·abcababc -1·abcadadc -1·abcbcbcb +1·abcbcbcd -1·abcbdbac +1·abcdadad -1·abcdbdab +1·abcdcdac
- {4,6,8}: +1·abababab -1·abacacac -1·abcbcbcb +1·abcdadad
- {4,7}: +1·abcabcac -1·abcacbac -1·abcacbad +1·abcadbad
- {4,8}: +1·abababab -1·abacacac -1·abacbadc +1·abacdadc +1·abacdbac -1·abacdbdc -1·abcbcbcb +1·abcdadad
- {4,8} {5,7}: +1·abababab -1·abacacac +1·abacdadc -1·abacdbdc -1·abcbcbcb +1·abcdadad
- {3,5}: +1·abababab -1·ababacac +1·abacabad -1·abacacac -1·abacacbd +1·abacadbd -1·abcacbac -1·abcacbad -1·abcbcbcb +1·abcbcbcd +1·abcbcdad +1·abcdcdac
- {3,5} {6,8}: +1·abababab -1·ababacac -1·abacacac +1·abacadbd -1·abcbcbcb +1·abcbcdad
- {3,5,7}: +1·abababab -1·ababacac +1·abacabad -1·abacacac -1·abcbcbcb +1·abcbcbcd
- {3,5,8}: -1·abcacbac +1·abcdcdac
- {3,6}: -1·abacbadc +1·abacdadc +1·abcabcac -1·abcdacac
- {3,6,8}: +1·abcabcac -1·abcdacac
- {3,7}: +1·abababab -1·ababacac +1·abacabad -1·abacacac +1·abacdbac -1·abacdbad -1·abcbcbcb +1·abcbcbcd
- {3,7} {4,6}: +1·abababab -1·abacacac -1·abcbcbcb +1·abcbcbcd
- {3,8}: +1·abcababc +1·abcabcac -1·abcacbac -1·abcadadc +1·abcadbdc -1·abcbdbac -1·abcdacac +1·abcdcdac
- {3,8} {5,7}: +1·abcababc -1·abcadadc +1·abcadbdc -1·abcdacac
- {3,8} {4,6}: +1·abcababc -1·abcadadc -1·abcbdbac +1·abcdcdac
- {3,8} {4,7}: +1·abcabcac -1·abcacbac
- {2,4}: +1·abababab -1·ababacac -1·abcbcbcb +1·abcbcbcd +1·abcbcdad -1·abcbdbac
- {2,4} {6,8}: +1·abababab -1·ababacac -1·abcbcbcb +1·abcbcdad
- {2,4} {5,7}: +1·abababab -1·ababacac -1·abcbcbcb +1·abcbcbcd
- {2,4,6}: +1·abababab -1·abcbcbcb +1·abcbcbcd -1·abcbdbac
- {2,4,6,8}: +1·abababab -1·abcbcbcb
- {2,4,8}: +1·abababab -1·abcbcbcb
- {2,4,8} {5,7}: +1·abababab -1·abcbcbcb
- {2,5}: -1·abacbadc +1·abacbcdb +1·abcababc +1·abcabcac -1·abcabdbd -1·abcdbdab
- {2,5} {6,8}: +1·abcabcac -1·abcabdbd
- {2,5,7}: +1·abcababc -1·abcabdbd
- {2,5,8}: +1·abacbcdb -1·abcdbdab
- {2,6}: +1·abababab +1·abacabad +1·abacdbac -1·abacdbad -1·abacdbdc -1·abcacbac -1·abcacbad +1·abcadbad +1·abcadbdc -1·abcbcbcb +1·abcbcbcd -1·abcbdbac
- {2,6} {3,5}: +1·abababab +1·abacabad -1·abcacbac -1·abcacbad -1·abcbcbcb +1·abcbcbcd
- {2,6,8}: +1·abababab -1·abcbcbcb
- {2,6,8} {3,5}: +1·abababab -1·abcbcbcb
- {2,7}: -1·abacacbd +1·abacadbd +1·abcababc -1·abcabdbd
- {2,7} {4,6}: -1·abacacbd +1·abcababc
- {2,7} {3,5}: -1·abacacbd +1·abacadbd
- {2,8}: +1·abababab +1·abacbcdb -1·abcbcbcb -1·abcdbdab
- {2,8} {5,7}: +1·abababab -1·abcbcbcb
- {2,8} {4,6}: +1·abababab +1·abacbcdb -1·abcbcbcb -1·abcdbdab
- {2,8} {3,5}: +1·abababab -1·abcbcbcb
- {2,8} {3,5,7}: +1·abababab -1·abcbcbcb
- {2,8} {3,7}: +1·abababab -1·abcbcbcb
- {2,8} {3,7} {4,6}: +1·abababab -1·abcbcbcb
- {1,3}: +1·abababab -1·ababacac +1·abacabad -1·abacacac -1·abacacbd +1·abacadbd -1·abacbadc +1·abacbcdb +1·abacdadc +1·abacdbac -1·abacdbad -1·abacdbdc
- {1,3} {6,8}: +1·abababab -1·ababacac -1·abacacac +1·abacadbd
- {1,3} {5,7}: +1·abababab -1·ababacac +1·abacabad -1·abacacac +1·abacdadc -1·abacdbdc
- {1,3} {5,8}: +1·abacbcdb -1·abacdbad
- {1,3} {4,6}: +1·abababab -1·abacacac -1·abacacbd +1·abacbcdb
- {1,3} {4,6,8}: +1·abababab -1·abacacac
- {1,3} {4,8}: +1·abababab -1·abacacac -1·abacbadc +1·abacdadc +1·abacdbac -1·abacdbdc
- {1,3} {4,8} {5,7}: +1·abababab -1·abacacac +1·abacdadc -1·abacdbdc
- {1,3,5}: +1·abababab -1·ababacac +1·abacabad -1·abacacac -1·abacacbd +1·abacadbd
- {1,3,5} {6,8}: +1·abababab -1·ababacac -1·abacacac +1·abacadbd
- {1,3,5,7}: +1·abababab -1·ababacac +1·abacabad -1·abacacac
- {1,3,6}: -1·abacbadc +1·abacdadc
- {1,3,7}: +1·abababab -1·ababacac +1·abacabad -1·abacacac +1·abacdbac -1·abacdbad
- {1,3,7} {4,6}: +1·abababab -1·abacacac
- {1,4}: +1·abcababc +1·abcabcac -1·abcabdbd -1·abcacbac -1·abcacbad -1·abcadadc +1·abcadbad +1·abcadbdc
- {1,4} {6,8}: +1·abcabcac -1·abcabdbd
- {1,4} {5,7}: +1·abcababc -1·abcabdbd -1·abcadadc +1·abcadbdc
- {1,4} {5,8}: -1·abcacbac +1·abcadbad
- {1,4,6}: +1·abcababc -1·abcadadc
- {1,4,7}: +1·abcabcac -1·abcacbac -1·abcacbad +1·abcadbad
- {1,5}: +1·abababab -1·ababacac +1·abacabad -1·abacacac -1·abacacbd +1·abacadbd -1·abcdacac +1·abcdadad
- {1,5} {6,8}: +1·abababab -1·ababacac -1·abacacac +1·abacadbd -1·abcdacac +1·abcdadad
- {1,5} {2,4}: +1·abababab -1·ababacac
- {1,5} {2,4} {6,8}: +1·abababab -1·ababacac
- {1,5,7}: +1·abababab -1·ababacac +1·abacabad -1·abacacac -1·abcdacac +1·abcdadad
- {1,5,7} {2,4}: +1·abababab -1·ababacac
- {1,6}: -1·abacbadc +1·abacdadc +1·abcababc -1·abcadadc
- {1,6} {2,5}: -1·abacbadc +1·abcababc
- {1,7}: +1·abababab -1·ababacac +1·abacabad -1·abacacac +1·abacdbac -1·abacdbad +1·abcabcac -1·abcacbac -1·abcacbad +1·abcadbad +1·abcbcdad -1·abcbdbac -1·abcdacac +1·abcdadad -1·abcdbdab +1·abcdcdac
- {1,7} {4,6}: +1·abababab -1·abacacac -1·abcbdbac +1·abcdadad -1·abcdbdab +1·abcdcdac
- {1,7} {3,5}: +1·abababab -1·ababacac +1·abacabad -1·abacacac -1·abcacbac -1·abcacbad +1·abcbcdad +1·abcdcdac
- {1,7} {3,6}: +1·abcabcac -1·abcdacac
- {1,7} {2,4}: +1·abababab -1·ababacac +1·abcbcdad -1·abcbdbac
- {1,7} {2,4,6}: +1·abababab -1·abcbdbac
- {1,7} {2,5}: +1·abcabcac -1·abcdbdab
- {1,7} {2,6}: +1·abababab +1·abacabad +1·abacdbac -1·abacdbad -1·abcacbac -1·abcacbad +1·abcadbad -1·abcbdbac
- {1,7} {2,6} {3,5}: +1·abababab +1·abacabad -1·abcacbac -1·abcacbad

The reducer allows 14 ring colourings. Of these, 13 extend into the configuration: abababac, ababacab, ababacac, ababacad, abacabab, abacabac, abacabad, abacacab, abacacac, abacacad, abacadab, abacadac, abacadad. The other 1 all have a positive entry: abababab.

## Configuration 12 (ring size 9): contract [(10, 12), (10, 14)]

234 non-zero entries, largest 11; 181 extension witnesses; 231 non-empty sums with 5000 terms.

Positive entries: abababcac, 4·abababcdb, ababacadb, 2·ababacdad, 3·ababcabad, 11·ababcacad, 6·ababcadad, ababcbacd, ababcbcac, ababcbcdb, 3·ababcbdab, 2·ababcbdad, ababcdadc, ababcdbad, ababcdbdc, ababcdcbc, 2·abacabcac, abacacbac, abacacbcd, 5·abacadabc, 3·abacadbab, 3·abacadbdc, abacbabac, 3·abacbabcd, abacbcacd, abacbcbac, abacbcbad, abacbcbcd, 6·abacbcdcd, 2·abacbdbdb, 6·abacdabac, 3·abacdabcd, 3·abacdadac, abacdbacd, abacdbcac, abacdbcad, 4·abacdbdab, 8·abacdcacd, 3·abacdcbad, 3·abacdcdcb, 3·abcabacab, 2·abcabdbac, 8·abcabdbcb, abcacabab, 5·abcacabcd, 7·abcacadad, 2·abcacbacd, 11·abcacbdbc, 3·abcacdadc, 9·abcacdbac, abcacdbad, 3·abcacdcad, 4·abcadabac, 8·abcadabad, 2·abcadabcb, 6·abcadacab, 3·abcadadac, 3·abcadadad, 3·abcadadbc, 3·abcadbcac, 6·abcadcacb, 7·abcbababc, 4·abcbabcbc, 4·abcbabcdc, 3·abcbabdac, 8·abcbabdbc, 6·abcbabdcb, 2·abcbacbdb, 2·abcbacbdc, 2·abcbacdbd, abcbadbcb, 3·abcbadcbc, 11·abcbcabac, 4·abcbcadab, 2·abcbcadbc, abcbcbabc, abcbcbacd, abcbcbcac, abcbcbcad, 5·abcbcbcdc, 3·abcbcdabc, 4·abcbcdbab, 2·abcbdacad, abcbdadab, 2·abcbdadcb, 2·abcbdbacd, 5·abcbdbcad, 8·abcbdbcbc, 5·abcbdbcdb, 4·abcbdbdbc, abcbdcacd, abcbdcbac, abcbdcbad, 3·abcbdcbcd, abcbdcdbd, 11·abcbdcdcb, 2·abcdabadb, abcdabadc, abcdabcbd, 4·abcdabcdb, 5·abcdabdbc, abcdabdcd, 10·abcdacbac, abcdacbcb, abcdacbdb, abcdacdbc, abcdacdbd, abcdacdcb, 2·abcdadbad, 6·abcdadbcd, abcdadbdb, 3·abcdadbdc, 4·abcdbacab, 3·abcdbacbd, 3·abcdbdcbd, 3·abcdcabac, 4·abcdcabad, 6·abcdcacac, 2·abcdcadac, abcdcdbcb, abcdcdbdb, abcdcdcbc, abcdcdcbd, abcdcdcdb, abcdcdcdc

Negative entries (each must extend into the configuration): 4·abababacd, 2·abababcbc, 2·ababacdab, 6·ababacdbd, ababcabdc, 3·ababcacdb, 4·ababcadab, 2·ababcbabc, 2·ababcbadc, 6·ababcbcab, ababcbcad, 6·ababcbcbd, 8·ababcbdbd, 2·ababcdabc, ababcdbab, ababcdbac, 2·abacacacd, 2·abacacbad, 5·abacadbad, 4·abacbdbab, 4·abacdabab, 6·abacdabad, abacdabdc, 2·abacdacac, 4·abacdacad, 10·abacdadab, abacdadbc, 6·abacdbabc, abacdbdac, abacdbdbc, 4·abacdcbac, 3·abcababcd, 5·abcabadac, 3·abcabadcb, abcabdacb, 3·abcabdcbc, 6·abcacabac, 7·abcacabad, 11·abcacacac, 4·abcacadab, 6·abcacdabc, 7·abcacdbab, abcacdbdc, 4·abcadabdc, 2·abcadacac, 6·abcadbcad, abcadbcbc, 8·abcadbdbc, 4·abcadcacd, 4·abcadcbac, abcadcbad, 6·abcadcbcd, 2·abcbabcac, abcbabcad, 7·abcbabcdb, abcbabdab, abcbacbcd, 4·abcbacdbc, abcbacdcb, 6·abcbacdcd, 4·abcbadacb, 3·abcbadbdb, 4·abcbadbdc, 2·abcbadcdb, 3·abcbcabab, 7·abcbcadac, 3·abcbcbcbc, 4·abcbcbcbd, 2·abcbcbcdb, 5·abcbcbdac, 3·abcbcbdbc, 2·abcbcbdcb, 4·abcbcbdcd, 5·abcbcdbac, 10·abcbdabac, abcbdabad, 3·abcbdacab, 3·abcbdacac, 7·abcbdadac, 4·abcbdbabd, abcbdbcdc, abcbdbdac, abcbdbdcb, 6·abcbdbdcd, 4·abcdabcab, 5·abcdabcdc, abcdabdbd, 6·abcdabdcb, 3·abcdacacd, 7·abcdacbad, 6·abcdacbdc, 2·abcdacdcd, 3·abcdadadc, 5·abcdadcbd, 3·abcdadcdb, 2·abcdadcdc, abcdbabad, 2·abcdbacad, 4·abcdbdbcd, 6·abcdbdbdb, abcdbdbdc, 3·abcdbdcbc, 3·abcdbdcdb, 3·abcdcabcd, 4·abcdcabdc, 4·abcdcdadc, abcdcdbac, abcdcdbad, 3·abcdcdbdc

The reducer allows 158 ring colourings. Of these, 129 extend into the configuration: abababacd, abababcac, abababcad, ababcabac, ababcabad, ababcabdc, ababcadac, ababcadad, ababcbadc, ababcbcad, ababcbdac, ababcbdad, ababcdbac, abacacacd, abacacbac, abacacbad, abacacbcd, abacdabac, abacdabad, abacdabcd, abacdacac, abacdacad, abacdcacd, abacdcbac, abacdcbad, abacdcbcd, abcababac, abcababad, abcababcd, abcabacac, abcabacad, abcacabac, abcacabad, abcacabcd, abcacacac, abcacacad, abcadabac, abcadabad, abcadabcd, abcadacac, abcadacad, abcadbacd, abcadbcac, abcadbcad, abcadcacd, abcadcbac, abcadcbad, abcadcbcd, abcbabacd, abcbabcac, abcbabcad, abcbabcbc, abcbabcbd, abcbabcdb, abcbabcdc, abcbabdbc, abcbabdbd, abcbabdcb, abcbabdcd, abcbacbcb, abcbacbcd, abcbacbdb, abcbacbdc, abcbacdbc, abcbacdbd, abcbacdcb, abcbacdcd, abcbadbcb, abcbadbcd, abcbadbdb, abcbadbdc, abcbadcbc, abcbadcbd, abcbadcdb, abcbadcdc, abcbcbcbc, abcbcbcbd, abcbcbcdb, abcbcbcdc, abcbcbdbc, abcbcbdbd, abcbcbdcb, abcbcbdcd, abcbdabac, abcbdabad, abcbdabcd, abcbdacac, abcbdacad, abcbdbacd, abcbdbcac, abcbdbcad, abcbdbcbc, abcbdbcbd, abcbdbcdb, abcbdbcdc, abcbdbdbc, abcbdbdbd, abcbdbdcb, abcbdbdcd, abcdabcbc, abcdabcbd, abcdabcdb, abcdabcdc, abcdabdbc, abcdabdbd, abcdabdcb, abcdabdcd, abcdacbcd, abcdacbdc, abcdacdcd, abcdadbcb, abcdadbcd, abcdadbdb, abcdadbdc, abcdadcbc, abcdadcbd, abcdadcdb, abcdadcdc, abcdbdbcb, abcdbdbcd, abcdbdbdb, abcdbdbdc, abcdbdcbc, abcdbdcbd, abcdbdcdb, abcdbdcdc, abcdcdbcd, abcdcdbdc, abcdcdcdc. The other 29 all have a positive entry: ababcbacd, ababcbcac, ababcdadc, ababcdbad, ababcdbdc, abacbcacd, abacbcbac, abacbcbad, abacbcbcd, abacdbacd, abacdbcac, abacdbcad, abcbcbacd, abcbcbcac, abcbcbcad, abcbdcacd, abcbdcbac, abcbdcbad, abcbdcbcd, abcdacbcb, abcdacbdb, abcdacdbc, abcdacdbd, abcdacdcb, abcdcdbcb, abcdcdbdb, abcdcdcbc, abcdcdcbd, abcdcdcdb.

## Configuration 12 (ring size 9): merge ring vertices 3~9 4~6~8

39 non-zero entries, largest 2; 42 extension witnesses; 165 non-empty sums with 868 terms.

Positive entries: ababcabac, 2·ababcbabd, ababcbcad, abacadabc, abacadbac, abacbabcd, abacbcdab, abacbcdbd, abcacabac, abcadabcd, abcbadabc, abcbcbcdc, abcbdbcac, abcbdbdbc, abcdadcdc, abcdbabad, abcdbdadc, abcdbdcdb, abcdcbabd

Negative entries (each must extend into the configuration): abababacd, ababcabad, ababcbcbd, ababcbdad, abacacbad, abacbdabc, abacbdbac, abacdabcd, abacdcacd, abcabacab, abcabadcb, abcbcbcbc, abcbcdabc, abcbdbabc, abcbdbdac, abcdababd, abcdadcbc, abcdbdbdc, abcdbdcdc, abcdcabad

Extensions (colours of vertices 10 to 15): abababacd by acdcdb; ababcabad by adcdcb; ababcbcbd by bdcadc; ababcbdad by adcdcb; abacacbad by acdbdb; abacbdabc by bcdacd; abacbdbac by bcdacd; abacdabcd by acdbdb; abacdcacd by acdbdb; abcababac by acdcdb; abcabacab by acdcbd; abcabacac by acdcbd; abcabadac by acdcbd; abcabadcb by acdcbd; abcacabac by acdbcb; abcacacac by acdbdb; abcacadac by acdbcb; abcadabac by acdbcb; abcadacac by acdbdb; abcadadac by acdbcb; abcbababc by bcadcd; abcbabcbc by bcacad; abcbabdbc by bcacad; abcbcbabc by bcadcd; abcbcbcbc by bcadad; abcbcbdbc by bcadad; abcbcdabc by bcdacd; abcbdbabc by bcdacd; abcbdbcbc by bcacad; abcbdbdac by bcdacd; abcbdbdbc by bcacad; abcdababd by bdacdc; abcdadadc by dcabcb; abcdadbdc by cdabab; abcdadcbc by bcacad; abcdadcdc by cdabab; abcdbdbdc by dcacab; abcdbdcdc by dcacab; abcdcabad by cdabdb; abcdcdadc by dcabcb; abcdcdbdc by cdabab; abcdcdcdc by cdabab.

Sums (blocks of the partition: colourings with their entries; partitions not listed have none):

- nothing merged: -1·abababacd +1·ababcabac -1·ababcabad +2·ababcbabd +1·ababcbcad -1·ababcbcbd -1·ababcbdad -1·abacacbad +1·abacadabc +1·abacadbac +1·abacbabcd +1·abacbcdab +1·abacbcdbd -1·abacbdabc -1·abacbdbac -1·abacdabcd -1·abacdcacd -1·abcabacab -1·abcabadcb +1·abcacabac +1·abcadabcd +1·abcbadabc -1·abcbcbcbc +1·abcbcbcdc -1·abcbcdabc -1·abcbdbabc +1·abcbdbcac -1·abcbdbdac +1·abcbdbdbc -1·abcdababd -1·abcdadcbc +1·abcdadcdc +1·abcdbabad +1·abcdbdadc -1·abcdbdbdc +1·abcdbdcdb -1·abcdbdcdc -1·abcdcabad +1·abcdcbabd
- {7,9}: -1·ababcbdad +1·abacbcdbd -1·abcbcbcbc +1·abcbcbcdc +1·abcbdbcac -1·abcdadcbc +1·abcdadcdc -1·abcdbdcdc
- {6,8}: +1·ababcabac -1·ababcabad +2·ababcbabd -1·ababcbcbd -1·abacdcacd -1·abcabacab +1·abcacabac -1·abcbcbcbc -1·abcbdbabc +1·abcbdbdbc -1·abcdababd +1·abcdadcdc +1·abcdbabad +1·abcdbdadc -1·abcdbdbdc +1·abcdbdcdb -1·abcdbdcdc -1·abcdcabad +1·abcdcbabd
- {5,7}: -1·abababacd +1·ababcbcad -1·ababcbcbd +1·abacadabc +1·abacbabcd -1·abacbdbac +1·abcbadabc -1·abcbcbcbc +1·abcbcbcdc -1·abcbdbdac +1·abcbdbdbc -1·abcdababd +1·abcdbabad -1·abcdbdbdc
- {5,7,9}: -1·abcbcbcbc +1·abcbcbcdc
- {5,8}: -1·abacacbad +1·abacadbac +1·abacbcdbd -1·abacbdabc
- {5,9}: +1·ababcabac +1·abacbcdab -1·abacdabcd -1·abacdcacd -1·abcabacab -1·abcabadcb +1·abcacabac +1·abcadabcd -1·abcbcbcbc +1·abcbcbcdc -1·abcbcdabc +1·abcdbdcdb
- {5,9} {6,8}: +1·ababcabac -1·abacdcacd -1·abcabacab +1·abcacabac -1·abcbcbcbc +1·abcdbdcdb
- {4,6}: -1·abababacd +2·ababcbabd +1·ababcbcad -1·ababcbcbd -1·ababcbdad -1·abacacbad +1·abacbcdab +1·abacbcdbd -1·abacdcacd -1·abcabacab -1·abcabadcb +1·abcacabac +1·abcadabcd -1·abcbcbcbc +1·abcbcbcdc -1·abcbdbabc +1·abcbdbcac -1·abcbdbdac +1·abcbdbdbc -1·abcdadcbc +1·abcdadcdc +1·abcdbdadc -1·abcdbdbdc +1·abcdbdcdb -1·abcdbdcdc
- {4,6} {7,9}: -1·ababcbdad +1·abacbcdbd -1·abcbcbcbc +1·abcbcbcdc +1·abcbdbcac -1·abcdadcbc +1·abcdadcdc -1·abcdbdcdc
- {4,6,8}: +2·ababcbabd -1·ababcbcbd -1·abacdcacd -1·abcabacab +1·abcacabac -1·abcbcbcbc -1·abcbdbabc +1·abcbdbdbc +1·abcdadcdc +1·abcdbdadc -1·abcdbdbdc +1·abcdbdcdb -1·abcdbdcdc
- {4,7}: +1·ababcabac -1·ababcabad
- {4,8}: +2·ababcbabd -1·ababcbcbd +1·abacbabcd -1·abacdabcd -1·abacdcacd -1·abcabacab +1·abcacabac +1·abcbadabc -1·abcbcbcbc -1·abcbcdabc -1·abcbdbabc +1·abcbdbdbc +1·abcdadcdc +1·abcdbdadc -1·abcdbdbdc +1·abcdbdcdb -1·abcdbdcdc
- {4,8} {5,7}: -1·ababcbcbd +1·abacbabcd +1·abcbadabc -1·abcbcbcbc +1·abcbdbdbc -1·abcdbdbdc
- {4,9}: +1·abacadabc +1·abacadbac -1·abacbdabc -1·abacbdbac -1·abcdababd +1·abcdbabad -1·abcdcabad +1·abcdcbabd
- {4,9} {6,8}: -1·abcdababd +1·abcdbabad -1·abcdcabad +1·abcdcbabd
- {4,9} {5,7}: +1·abacadabc -1·abacbdbac -1·abcdababd +1·abcdbabad
- {4,9} {5,8}: +1·abacadbac -1·abacbdabc
- {3,5}: -1·abababacd -1·abacacbad +1·abacadabc +1·abacadbac +1·abcacabac -1·abcbcbcbc +1·abcbcbcdc -1·abcbcdabc -1·abcdcabad +1·abcdcbabd
- {3,5} {7,9}: -1·abcbcbcbc +1·abcbcbcdc
- {3,5} {6,8}: +1·abcacabac -1·abcbcbcbc -1·abcdcabad +1·abcdcbabd
- {3,5,7}: -1·abababacd +1·abacadabc -1·abcbcbcbc +1·abcbcbcdc
- {3,5,7,9}: -1·abcbcbcbc +1·abcbcbcdc
- {3,5,8}: -1·abacacbad +1·abacadbac
- {3,5,9}: +1·abcacabac -1·abcbcbcbc +1·abcbcbcdc -1·abcbcdabc
- {3,5,9} {6,8}: +1·abcacabac -1·abcbcbcbc
- {3,6}: +1·ababcabac -1·ababcabad +1·abacbabcd -1·abacdabcd
- {3,6,8}: +1·ababcabac -1·ababcabad
- {3,7}: -1·abababacd +2·ababcbabd +1·abacadabc -1·abacbdabc -1·abacdcacd -1·abcabacab -1·abcbcbcbc +1·abcbcbcdc +1·abcbdbcac -1·abcdadcbc +1·abcdadcdc +1·abcdbdcdb -1·abcdbdcdc
- {3,7} {4,6}: -1·abababacd +2·ababcbabd -1·abacdcacd -1·abcabacab -1·abcbcbcbc +1·abcbcbcdc +1·abcbdbcac -1·abcdadcbc +1·abcdadcdc +1·abcdbdcdb -1·abcdbdcdc
- {3,7,9}: -1·abcbcbcbc +1·abcbcbcdc +1·abcbdbcac -1·abcdadcbc +1·abcdadcdc -1·abcdbdcdc
- {3,7,9} {4,6}: -1·abcbcbcbc +1·abcbcbcdc +1·abcbdbcac -1·abcdadcbc +1·abcdadcdc -1·abcdbdcdc
- {3,8}: +1·ababcabac -1·ababcabad +1·ababcbcad -1·ababcbdad -1·abacacbad +1·abacadbac +1·abacbcdab -1·abacbdbac -1·abcabadcb +1·abcadabcd
- {3,8} {5,7}: +1·ababcbcad -1·abacbdbac
- {3,8} {4,6}: +1·ababcbcad -1·ababcbdad -1·abacacbad +1·abacbcdab -1·abcabadcb +1·abcadabcd
- {3,8} {4,7}: +1·ababcabac -1·ababcabad
- {3,9}: +1·abcacabac +1·abcbadabc -1·abcbcbcbc +1·abcbcbcdc -1·abcbcdabc -1·abcbdbabc +1·abcbdbcac -1·abcbdbdac +1·abcbdbdbc -1·abcdadcbc +1·abcdadcdc +1·abcdbdadc -1·abcdbdbdc -1·abcdbdcdc
- {3,9} {6,8}: +1·abcacabac -1·abcbcbcbc -1·abcbdbabc +1·abcbdbdbc +1·abcdadcdc +1·abcdbdadc -1·abcdbdbdc -1·abcdbdcdc
- {3,9} {5,7}: +1·abcbadabc -1·abcbcbcbc +1·abcbcbcdc -1·abcbdbdac +1·abcbdbdbc -1·abcdbdbdc
- {3,9} {4,6}: +1·abcacabac -1·abcbcbcbc +1·abcbcbcdc -1·abcbdbabc +1·abcbdbcac -1·abcbdbdac +1·abcbdbdbc -1·abcdadcbc +1·abcdadcdc +1·abcdbdadc -1·abcdbdbdc -1·abcdbdcdc
- {3,9} {4,6,8}: +1·abcacabac -1·abcbcbcbc -1·abcbdbabc +1·abcbdbdbc +1·abcdadcdc +1·abcdbdadc -1·abcdbdbdc -1·abcdbdcdc
- {3,9} {4,8}: +1·abcacabac +1·abcbadabc -1·abcbcbcbc -1·abcbcdabc -1·abcbdbabc +1·abcbdbdbc +1·abcdadcdc +1·abcdbdadc -1·abcdbdbdc -1·abcdbdcdc
- {3,9} {4,8} {5,7}: +1·abcbadabc -1·abcbcbcbc +1·abcbdbdbc -1·abcdbdbdc
- {2,4}: -1·abababacd +1·ababcabac -1·ababcabad +2·ababcbabd +1·ababcbcad -1·ababcbcbd -1·ababcbdad +1·abcbadabc -1·abcbcbcbc +1·abcbcbcdc -1·abcbcdabc -1·abcbdbabc +1·abcbdbcac -1·abcbdbdac +1·abcbdbdbc
- {2,4} {7,9}: -1·ababcbdad -1·abcbcbcbc +1·abcbcbcdc +1·abcbdbcac
- {2,4} {6,8}: +1·ababcabac -1·ababcabad +2·ababcbabd -1·ababcbcbd -1·abcbcbcbc -1·abcbdbabc +1·abcbdbdbc
- {2,4} {5,7}: -1·abababacd +1·ababcbcad -1·ababcbcbd +1·abcbadabc -1·abcbcbcbc +1·abcbcbcdc -1·abcbdbdac +1·abcbdbdbc
- {2,4} {5,7,9}: -1·abcbcbcbc +1·abcbcbcdc
- {2,4} {5,9}: +1·ababcabac -1·abcbcbcbc +1·abcbcbcdc -1·abcbcdabc
- {2,4} {5,9} {6,8}: +1·ababcabac -1·abcbcbcbc
- {2,4,6}: -1·abababacd +2·ababcbabd +1·ababcbcad -1·ababcbcbd -1·ababcbdad -1·abcbcbcbc +1·abcbcbcdc -1·abcbdbabc +1·abcbdbcac -1·abcbdbdac +1·abcbdbdbc
- {2,4,6} {7,9}: -1·ababcbdad -1·abcbcbcbc +1·abcbcbcdc +1·abcbdbcac
- {2,4,6,8}: +2·ababcbabd -1·ababcbcbd -1·abcbcbcbc -1·abcbdbabc +1·abcbdbdbc
- {2,4,7}: +1·ababcabac -1·ababcabad
- {2,4,8}: +2·ababcbabd -1·ababcbcbd +1·abcbadabc -1·abcbcbcbc -1·abcbcdabc -1·abcbdbabc +1·abcbdbdbc
- {2,4,8} {5,7}: -1·ababcbcbd +1·abcbadabc -1·abcbcbcbc +1·abcbdbdbc
- {2,5}: +1·abacbabcd +1·abacbcdab +1·abacbcdbd -1·abacbdabc -1·abacbdbac -1·abcabacab -1·abcabadcb +1·abcdbabad +1·abcdbdadc -1·abcdbdbdc +1·abcdbdcdb -1·abcdbdcdc
- {2,5} {7,9}: +1·abacbcdbd -1·abcdbdcdc
- {2,5} {6,8}: -1·abcabacab +1·abcdbabad +1·abcdbdadc -1·abcdbdbdc +1·abcdbdcdb -1·abcdbdcdc
- {2,5,7}: +1·abacbabcd -1·abacbdbac +1·abcdbabad -1·abcdbdbdc
- {2,5,8}: +1·abacbcdbd -1·abacbdabc
- {2,5,9}: +1·abacbcdab -1·abcabacab -1·abcabadcb +1·abcdbdcdb
- {2,5,9} {6,8}: -1·abcabacab +1·abcdbdcdb
- {2,6}: -1·abababacd +2·ababcbabd +1·ababcbcad -1·ababcbcbd -1·ababcbdad -1·abcbcbcbc +1·abcbcbcdc -1·abcbdbabc +1·abcbdbcac -1·abcbdbdac +1·abcbdbdbc -1·abcdababd +1·abcdcbabd
- {2,6} {7,9}: -1·ababcbdad -1·abcbcbcbc +1·abcbcbcdc +1·abcbdbcac
- {2,6} {3,5}: -1·abababacd -1·abcbcbcbc +1·abcbcbcdc +1·abcdcbabd
- {2,6} {3,5} {7,9}: -1·abcbcbcbc +1·abcbcbcdc
- {2,6,8}: +2·ababcbabd -1·ababcbcbd -1·abcbcbcbc -1·abcbdbabc +1·abcbdbdbc -1·abcdababd +1·abcdcbabd
- {2,6,8} {3,5}: -1·abcbcbcbc +1·abcdcbabd
- {2,7}: +1·ababcabac -1·ababcabad -1·abacacbad +1·abacadbac +1·abacbabcd -1·abacbdbac -1·abacdabcd +1·abcacabac +1·abcadabcd +1·abcdbabad -1·abcdbdbdc -1·abcdcabad
- {2,7} {4,6}: -1·abacacbad +1·abcacabac +1·abcadabcd -1·abcdbdbdc
- {2,7} {3,5}: -1·abacacbad +1·abacadbac +1·abcacabac -1·abcdcabad
- {2,7} {3,6}: +1·ababcabac -1·ababcabad +1·abacbabcd -1·abacdabcd
- {2,8}: +2·ababcbabd -1·ababcbcbd +1·abacadabc +1·abacbcdbd -1·abacbdabc +1·abcbadabc -1·abcbcbcbc -1·abcbcdabc -1·abcbdbabc +1·abcbdbdbc -1·abcdababd -1·abcdadcbc +1·abcdcbabd
- {2,8} {5,7}: -1·ababcbcbd +1·abacadabc +1·abcbadabc -1·abcbcbcbc +1·abcbdbdbc -1·abcdababd
- {2,8} {4,6}: +2·ababcbabd -1·ababcbcbd +1·abacbcdbd -1·abcbcbcbc -1·abcbdbabc +1·abcbdbdbc -1·abcdadcbc
- {2,8} {3,5}: +1·abacadabc -1·abcbcbcbc -1·abcbcdabc +1·abcdcbabd
- {2,8} {3,5,7}: +1·abacadabc -1·abcbcbcbc
- {2,8} {3,7}: +2·ababcbabd +1·abacadabc -1·abacbdabc -1·abcbcbcbc -1·abcdadcbc
- {2,8} {3,7} {4,6}: +2·ababcbabd -1·abcbcbcbc -1·abcdadcbc
- {2,9}: +1·abacbcdab -1·abcabacab -1·abcabadcb +1·abcdbdcdb
- {2,9} {6,8}: -1·abcabacab +1·abcdbdcdb
- {2,9} {4,6}: +1·abacbcdab -1·abcabacab -1·abcabadcb +1·abcdbdcdb
- {2,9} {4,6,8}: -1·abcabacab +1·abcdbdcdb
- {2,9} {4,8}: -1·abcabacab +1·abcdbdcdb
- {2,9} {3,7}: -1·abcabacab +1·abcdbdcdb
- {2,9} {3,7} {4,6}: -1·abcabacab +1·abcdbdcdb
- {2,9} {3,8}: +1·abacbcdab -1·abcabadcb
- {2,9} {3,8} {4,6}: +1·abacbcdab -1·abcabadcb
- {1,3}: -1·abababacd +1·ababcabac -1·ababcabad +2·ababcbabd +1·ababcbcad -1·ababcbcbd -1·ababcbdad -1·abacacbad +1·abacadabc +1·abacadbac +1·abacbabcd +1·abacbcdab +1·abacbcdbd -1·abacbdabc -1·abacbdbac -1·abacdabcd -1·abacdcacd
- {1,3} {7,9}: -1·ababcbdad +1·abacbcdbd
- {1,3} {6,8}: +1·ababcabac -1·ababcabad +2·ababcbabd -1·ababcbcbd -1·abacdcacd
- {1,3} {5,7}: -1·abababacd +1·ababcbcad -1·ababcbcbd +1·abacadabc +1·abacbabcd -1·abacbdbac
- {1,3} {5,8}: -1·abacacbad +1·abacadbac +1·abacbcdbd -1·abacbdabc
- {1,3} {5,9}: +1·ababcabac +1·abacbcdab -1·abacdabcd -1·abacdcacd
- {1,3} {5,9} {6,8}: +1·ababcabac -1·abacdcacd
- {1,3} {4,6}: -1·abababacd +2·ababcbabd +1·ababcbcad -1·ababcbcbd -1·ababcbdad -1·abacacbad +1·abacbcdab +1·abacbcdbd -1·abacdcacd
- {1,3} {4,6} {7,9}: -1·ababcbdad +1·abacbcdbd
- {1,3} {4,6,8}: +2·ababcbabd -1·ababcbcbd -1·abacdcacd
- {1,3} {4,7}: +1·ababcabac -1·ababcabad
- {1,3} {4,8}: +2·ababcbabd -1·ababcbcbd +1·abacbabcd -1·abacdabcd -1·abacdcacd
- {1,3} {4,8} {5,7}: -1·ababcbcbd +1·abacbabcd
- {1,3} {4,9}: +1·abacadabc +1·abacadbac -1·abacbdabc -1·abacbdbac
- {1,3} {4,9} {5,7}: +1·abacadabc -1·abacbdbac
- {1,3} {4,9} {5,8}: +1·abacadbac -1·abacbdabc
- {1,3,5}: -1·abababacd -1·abacacbad +1·abacadabc +1·abacadbac
- {1,3,5,7}: -1·abababacd +1·abacadabc
- {1,3,5,8}: -1·abacacbad +1·abacadbac
- {1,3,6}: +1·ababcabac -1·ababcabad +1·abacbabcd -1·abacdabcd
- {1,3,6,8}: +1·ababcabac -1·ababcabad
- {1,3,7}: -1·abababacd +2·ababcbabd +1·abacadabc -1·abacbdabc -1·abacdcacd
- {1,3,7} {4,6}: -1·abababacd +2·ababcbabd -1·abacdcacd
- {1,3,8}: +1·ababcabac -1·ababcabad +1·ababcbcad -1·ababcbdad -1·abacacbad +1·abacadbac +1·abacbcdab -1·abacbdbac
- {1,3,8} {5,7}: +1·ababcbcad -1·abacbdbac
- {1,3,8} {4,6}: +1·ababcbcad -1·ababcbdad -1·abacacbad +1·abacbcdab
- {1,3,8} {4,7}: +1·ababcabac -1·ababcabad
- {1,4}: -1·abcabacab -1·abcabadcb +1·abcacabac +1·abcadabcd
- {1,4} {6,8}: -1·abcabacab +1·abcacabac
- {1,4} {5,9}: -1·abcabacab -1·abcabadcb +1·abcacabac +1·abcadabcd
- {1,4} {5,9} {6,8}: -1·abcabacab +1·abcacabac
- {1,4,6}: -1·abcabacab -1·abcabadcb +1·abcacabac +1·abcadabcd
- {1,4,6,8}: -1·abcabacab +1·abcacabac
- {1,4,8}: -1·abcabacab +1·abcacabac
- {1,5}: -1·abababacd -1·abacacbad +1·abacadabc +1·abacadbac +1·abcbadabc -1·abcdababd -1·abcdadcbc +1·abcdadcdc
- {1,5} {7,9}: -1·abcdadcbc +1·abcdadcdc
- {1,5} {6,8}: -1·abcdababd +1·abcdadcdc
- {1,5} {2,4}: -1·abababacd +1·abcbadabc
- {1,5,7}: -1·abababacd +1·abacadabc +1·abcbadabc -1·abcdababd
- {1,5,7} {2,4}: -1·abababacd +1·abcbadabc
- {1,5,8}: -1·abacacbad +1·abacadbac
- {1,6}: +1·ababcabac -1·ababcabad +1·abacbabcd -1·abacdabcd -1·abcabacab -1·abcabadcb +1·abcacabac +1·abcadabcd +1·abcdbabad -1·abcdcabad
- {1,6} {3,5}: +1·abcacabac -1·abcdcabad
- {1,6} {2,4}: +1·ababcabac -1·ababcabad
- {1,6} {2,5}: +1·abacbabcd -1·abcabacab -1·abcabadcb +1·abcdbabad
- {1,6,8}: +1·ababcabac -1·ababcabad -1·abcabacab +1·abcacabac +1·abcdbabad -1·abcdcabad
- {1,6,8} {3,5}: +1·abcacabac -1·abcdcabad
- {1,6,8} {2,4}: +1·ababcabac -1·ababcabad
- {1,6,8} {2,5}: -1·abcabacab +1·abcdbabad
- {1,7}: -1·abababacd +2·ababcbabd +1·abacadabc -1·abacbdabc -1·abacdcacd +1·abcbadabc -1·abcbcdabc -1·abcbdbabc -1·abcdababd +1·abcdbdadc +1·abcdcbabd
- {1,7} {4,6}: -1·abababacd +2·ababcbabd -1·abacdcacd -1·abcbdbabc +1·abcdbdadc
- {1,7} {3,5}: -1·abababacd +1·abacadabc -1·abcbcdabc +1·abcdcbabd
- {1,7} {2,4}: -1·abababacd +2·ababcbabd +1·abcbadabc -1·abcbcdabc -1·abcbdbabc
- {1,7} {2,4,6}: -1·abababacd +2·ababcbabd -1·abcbdbabc
- {1,7} {2,5}: -1·abacbdabc +1·abcdbdadc
- {1,7} {2,6}: -1·abababacd +2·ababcbabd -1·abcbdbabc -1·abcdababd +1·abcdcbabd
- {1,7} {2,6} {3,5}: -1·abababacd +1·abcdcbabd
- {1,8}: +1·ababcabac -1·ababcabad +1·ababcbcad -1·ababcbdad -1·abacacbad +1·abacadbac +1·abacbcdab -1·abacbdbac -1·abcabacab +1·abcacabac +1·abcbdbcac -1·abcbdbdac +1·abcdbabad -1·abcdcabad
- {1,8} {5,7}: +1·ababcbcad -1·abacbdbac -1·abcbdbdac +1·abcdbabad
- {1,8} {4,6}: +1·ababcbcad -1·ababcbdad -1·abacacbad +1·abacbcdab -1·abcabacab +1·abcacabac +1·abcbdbcac -1·abcbdbdac
- {1,8} {4,7}: +1·ababcabac -1·ababcabad
- {1,8} {3,5}: -1·abacacbad +1·abacadbac +1·abcacabac -1·abcdcabad
- {1,8} {3,6}: +1·ababcabac -1·ababcabad
- {1,8} {3,7}: -1·abcabacab +1·abcbdbcac
- {1,8} {3,7} {4,6}: -1·abcabacab +1·abcbdbcac
- {1,8} {2,4}: +1·ababcabac -1·ababcabad +1·ababcbcad -1·ababcbdad +1·abcbdbcac -1·abcbdbdac
- {1,8} {2,4} {5,7}: +1·ababcbcad -1·abcbdbdac
- {1,8} {2,4,6}: +1·ababcbcad -1·ababcbdad +1·abcbdbcac -1·abcbdbdac
- {1,8} {2,4,7}: +1·ababcabac -1·ababcabad
- {1,8} {2,5}: +1·abacbcdab -1·abacbdbac -1·abcabacab +1·abcdbabad
- {1,8} {2,5,7}: -1·abacbdbac +1·abcdbabad
- {1,8} {2,6}: +1·ababcbcad -1·ababcbdad +1·abcbdbcac -1·abcbdbdac
- {1,8} {2,7}: +1·ababcabac -1·ababcabad -1·abacacbad +1·abacadbac -1·abacbdbac +1·abcacabac +1·abcdbabad -1·abcdcabad
- {1,8} {2,7} {4,6}: -1·abacacbad +1·abcacabac
- {1,8} {2,7} {3,5}: -1·abacacbad +1·abacadbac +1·abcacabac -1·abcdcabad
- {1,8} {2,7} {3,6}: +1·ababcabac -1·ababcabad

The reducer allows 27 ring colourings. Of these, 26 extend into the configuration: abcababac, abcabacac, abcabadac, abcacabac, abcacacac, abcacadac, abcadabac, abcadacac, abcadadac, abcbababc, abcbabcbc, abcbabdbc, abcbcbabc, abcbcbcbc, abcbcbdbc, abcbdbabc, abcbdbcbc, abcbdbdbc, abcdadadc, abcdadbdc, abcdadcdc, abcdbdbdc, abcdbdcdc, abcdcdadc, abcdcdbdc, abcdcdcdc. The other 1 all have a positive entry: abcdbdadc.

## Configuration 19 (ring size 10): merge ring vertices 1~3~5 6~10 7~9

66 non-zero entries, largest 3; 60 extension witnesses; 362 non-empty sums with 3032 terms.

Positive entries: 2·ababacabac, 2·ababacdbdc, 2·ababacdcdc, 2·ababcdabad, 2·ababcdcdcd, 2·abacabacdc, abacabadab, abacabadcd, abacabcbad, abacabcbcb, 2·abacabdbac, abacacbcbc, abacacdcdc, abacadabad, abacadabcb, 2·abacadacad, 2·abacadacbc, 2·abacadbdad, abacadcdab, abacadcdcd, 2·abacbcacad, 2·abacbcadbd, 2·abacbcbdac, 2·abacdbacac, 2·abacdcdbdc, 2·abcabdbdbc, abcacababc, abcacabcdc, 2·abcadbdbac, 2·abcdabadab, 2·abcdabcbcb, 2·abcdabcdcb, 2·abcdcbadab, 2·abcdcbcbcb

Negative entries (each must extend into the configuration): 3·abacababab, abacababcd, 2·abacababdc, abacabcdad, abacabcdcb, 2·abacabdcac, 2·abacabdcdb, 2·abacacacac, 2·abacacadbc, 2·abacacbdad, 2·abacacdbdc, abacadadad, abacadadcb, 2·abacadbdbd, abacadcbab, abacadcbcd, 2·abacbcbcbd, 2·abacbdacac, 2·abacbdacbd, 2·abacdbabab, 2·abacdbacab, 2·abacdbdcac, 2·abacdbdcdb, 2·abcabdbdac, abcacabadc, abcacadcdc, 2·abcadbdbdc, 2·abcbadabad, 2·abcbadcbcd, 2·abcbadcdcd, 2·abcbcdabad, 2·abcbcdcdcd

The reducer allows 41 ring colourings. Of these, 36 extend into the configuration: ababababab, abababacab, abababcacb, abababcbcb, abababcdcb, ababacabac, ababacacac, ababacadac, ababacbabc, ababacbcbc, ababacbdbc, ababacdadc, ababacdbdc, abacababab, abacabacab, abacabadab, abacabcacb, abacabcdcb, abacabdadb, abacabdbdb, abacabdcdb, abacacabac, abacacacac, abacacadac, abacacbabc, abacacbdbc, abacacdadc, abacacdbdc, abacadabad, abacadacad, abacadadad, abacadbabd, abacadbcbd, abacadbdbd, abacadcacd, abacadcbcd. The other 5 all have a positive entry: ababacdcdc, abacabcbcb, abacacbcbc, abacacdcdc, abacadcdcd.

## Configuration 24 (ring size 8): contract [(1, 9), (6, 11), (10, 11)]

80 non-zero entries, largest 12; 40 extension witnesses; 80 non-empty sums with 930 terms.

Positive entries: 2·ababacac, 2·ababcbcd, 7·ababcdac, 3·ababcdcd, 10·abacabdc, 5·abacacac, 5·abacadcd, 4·abacbcac, 3·abacdbac, abacdbad, 12·abacdbcd, 6·abacdcab, abcabcab, 7·abcabdab, 3·abcabdac, abcabdad, abcabdbc, abcabdcb, abcacbab, abcacbad, abcacbcd, abcacdac, abcacdbc, abcacdcb, abcadbab, 3·abcadbdb, abcbabcd, abcbadab, abcbadac, abcbadad, abcbadbc, abcbadcb, abcbadcd, abcbcdab, abcbcdac, 4·abcbcdbc, 8·abcbcdbd, abcbcdcb, 3·abcbdcdb, abcdabab, abcdabac, abcdabad, 8·abcdadbd, 2·abcdbdcb, 5·abcdcbab, abcdcbcd, 10·abcdcdad

Negative entries (each must extend into the configuration): 5·ababacad, 4·ababacbc, 2·ababcdab, 9·ababcdbc, 5·ababcdcb, 6·abacabdb, 2·abacacdc, 2·abacadab, 2·abacadbc, abacadcb, 8·abacbcab, 4·abacbdac, 3·abacbdcb, 7·abacdcac, abcacbac, 2·abcacbdc, 6·abcacdad, 8·abcadbad, 3·abcadbdc, abcadcab, 3·abcadcdb, 7·abcbcdad, 4·abcbcdcd, 3·abcbdbcd, 3·abcdabcd, 5·abcdabdb, 4·abcdabdc, 6·abcdadad, 4·abcdbdad, abcdbdbd, 6·abcdcbad, 4·abcdcbdc, 7·abcdcdbd

The reducer allows 40 ring colourings. Of these, 17 extend into the configuration: abcacbac, abcacbad, abcacbdc, abcacdab, abcacdac, abcacdad, abcadbac, abcadbad, abcadbcd, abcadbdc, abcbcdac, abcbcdad, abcdabcd, abcdabdc, abcdcbac, abcdcbad, abcdcbdc. The other 23 all have a positive entry: abcabdab, abcabdac, abcabdad, abcabdbc, abcabdcb, abcacbab, abcacbcd, abcacdbc, abcacdcb, abcadbab, abcbadab, abcbadac, abcbadad, abcbadbc, abcbadcb, abcbcdab, abcbcdbc, abcbcdcb, abcdabab, abcdabac, abcdabad, abcdcbab, abcdcbcd.

## Configuration 24 (ring size 8): merge ring vertices 1~4~7

47 non-zero entries, largest 5; 27 extension witnesses; 76 non-empty sums with 545 terms.

Positive entries: 2·ababcbac, 2·abacabcd, abacadad, abacadcd, 4·abacdbcd, 4·abacdcab, 3·abacdcad, 2·abcabcab, abcabcac, abcabcad, 2·abcabdab, abcabdac, abcabdad, abcacbab, 2·abcacbad, abcadbab, abcadcac, 2·abcbcdbc, 2·abcbcdbd, 2·abcbdadc, 2·abcbdcdb, 3·abcdacad, 4·abcdadbd, abcdcadb, abcdcbdb, 5·abcdcdad

Negative entries (each must extend into the configuration): 2·ababcbad, 4·ababcdbc, 2·abacabcb, abacacad, abacadcb, 4·abacbcab, 2·abacbcad, abacdbad, 5·abcacdad, 4·abcadcab, 4·abcadcad, 2·abcbdadb, 2·abcbdcdc, abcdabdb, 3·abcdabdc, 3·abcdadad, 2·abcdbdad, abcdcadc, 3·abcdcbad, abcdcbdc, 4·abcdcdbd

Extensions (colours of vertices 9 to 13): ababcbad by cdadb; ababcdbc by cdbad; abacabcb by cbdad; abacacad by cdbdb; abacadcb by cdbad; abacbcab by cdabd; abacbcad by cdadb; abacdbad by cbadb; abcacbac by dbacb; abcacbad by dbacb; abcacdab by dbabc; abcacdac by dbacb; abcacdad by dbabc; abcadbac by dbacb; abcadbad by dbacb; abcadcab by dbabc; abcadcad by dbabc; abcbdadb by dacbc; abcbdcdc by dabab; abcdabdb by dbcac; abcdabdc by dbcab; abcdadad by dbcbc; abcdbdad by dacbc; abcdcadc by dabcb; abcdcbad by dbacb; abcdcbdc by dbacb; abcdcdbd by dabac.

Sums (blocks of the partition: colourings with their entries; partitions not listed have none):

- nothing merged: +2·ababcbac -2·ababcbad -4·ababcdbc -2·abacabcb +2·abacabcd -1·abacacad +1·abacadad -1·abacadcb +1·abacadcd -4·abacbcab -2·abacbcad -1·abacdbad +4·abacdbcd +4·abacdcab +3·abacdcad +2·abcabcab +1·abcabcac +1·abcabcad +2·abcabdab +1·abcabdac +1·abcabdad +1·abcacbab +2·abcacbad -5·abcacdad +1·abcadbab -4·abcadcab +1·abcadcac -4·abcadcad +2·abcbcdbc +2·abcbcdbd -2·abcbdadb +2·abcbdadc +2·abcbdcdb -2·abcbdcdc -1·abcdabdb -3·abcdabdc +3·abcdacad -3·abcdadad +4·abcdadbd -2·abcdbdad +1·abcdcadb -1·abcdcadc -3·abcdcbad +1·abcdcbdb -1·abcdcbdc +5·abcdcdad -4·abcdcdbd
- {6,8}: -2·abacabcb +1·abacadad +1·abacadcd +1·abcabcac +1·abcabdad +1·abcacbab -5·abcacdad +1·abcadbab +1·abcadcac +2·abcbcdbd -2·abcbdcdc -1·abcdabdb -3·abcdadad +4·abcdadbd -2·abcdbdad +1·abcdcbdb +5·abcdcdad -4·abcdcdbd
- {5,7}: -1·abacacad +1·abacadad -2·abcbdadb +2·abcbdadc +2·abcbdcdb -2·abcbdcdc +3·abcdacad -3·abcdadad
- {5,8}: +2·ababcbac -4·ababcdbc -4·abacbcab -1·abacdbad +4·abacdbcd +3·abacdcad +2·abcabcab +2·abcabdab -4·abcadcad +2·abcbcdbc -1·abcdcadc -1·abcdcbdc
- {4,6}: +2·ababcbac -2·ababcbad -1·abacacad -4·abacbcab -2·abacbcad +4·abacdcab +3·abacdcad -3·abcdadad +4·abcdadbd -2·abcdbdad +5·abcdcdad -4·abcdcdbd
- {4,6,8}: -3·abcdadad +4·abcdadbd -2·abcdbdad +5·abcdcdad -4·abcdcdbd
- {4,7}: -4·ababcdbc -2·abacabcb +2·abacabcd -1·abacadcb +1·abacadcd +4·abacdbcd +2·abcabcab +1·abcabcac +1·abcabcad +2·abcabdab +1·abcabdac +1·abcabdad +1·abcacbab +2·abcacbad -5·abcacdad +1·abcadbab -4·abcadcab +1·abcadcac -4·abcadcad +2·abcbcdbc +2·abcbcdbd -1·abcdabdb -3·abcdabdc +1·abcdcadb -1·abcdcadc +1·abcdcbdb -1·abcdcbdc
- {4,8}: -2·abcbdadb +2·abcbdcdb +3·abcdacad -3·abcdadad +4·abcdadbd -2·abcdbdad -3·abcdcbad +5·abcdcdad -4·abcdcdbd
- {4,8} {5,7}: -2·abcbdadb +2·abcbdcdb +3·abcdacad -3·abcdadad
- {3,5}: -2·abacabcb +2·abacabcd -1·abacacad +1·abacadad -1·abacadcb +1·abacadcd +1·abcacbab +2·abcacbad -5·abcacdad +2·abcbcdbc +2·abcbcdbd +1·abcdcadb -1·abcdcadc -3·abcdcbad +1·abcdcbdb -1·abcdcbdc +5·abcdcdad -4·abcdcdbd
- {3,5} {6,8}: -2·abacabcb +1·abacadad +1·abacadcd +1·abcacbab -5·abcacdad +2·abcbcdbd +1·abcdcbdb +5·abcdcdad -4·abcdcdbd
- {3,5,7}: -1·abacacad +1·abacadad
- {3,5,8}: +2·abcbcdbc -1·abcdcadc -1·abcdcbdc
- {3,6}: +2·abcabcab +1·abcabcac +1·abcabcad -4·abcadcab +1·abcadcac -4·abcadcad +2·abcbdcdb -2·abcbdcdc +3·abcdacad
- {3,6,8}: +1·abcabcac +1·abcadcac -2·abcbdcdc
- {3,7}: +2·ababcbac -2·ababcbad -1·abacacad +1·abacadad -4·abacbcab -2·abacbcad -1·abacdbad +4·abacdcab +3·abacdcad
- {3,7} {4,6}: +2·ababcbac -2·ababcbad -1·abacacad -4·abacbcab -2·abacbcad +4·abacdcab +3·abacdcad
- {3,8}: +1·abcabcac +1·abcabdac +1·abcadcac +2·abcbcdbc +2·abcbdadc -2·abcbdcdc -3·abcdabdc -1·abcdcadc -1·abcdcbdc
- {3,8} {5,7}: +2·abcbdadc -2·abcbdcdc
- {3,8} {4,7}: +1·abcabcac +1·abcabdac +1·abcadcac +2·abcbcdbc -3·abcdabdc -1·abcdcadc -1·abcdcbdc
- {2,4}: +2·ababcbac -2·ababcbad -4·ababcdbc +2·abcbcdbc +2·abcbcdbd -2·abcbdadb +2·abcbdadc +2·abcbdcdb -2·abcbdcdc
- {2,4} {6,8}: +2·abcbcdbd -2·abcbdcdc
- {2,4} {5,7}: -2·abcbdadb +2·abcbdadc +2·abcbdcdb -2·abcbdcdc
- {2,4} {5,8}: +2·ababcbac -4·ababcdbc +2·abcbcdbc
- {2,4,6}: +2·ababcbac -2·ababcbad
- {2,4,7}: -4·ababcdbc +2·abcbcdbc +2·abcbcdbd
- {2,4,8}: -2·abcbdadb +2·abcbdcdb
- {2,4,8} {5,7}: -2·abcbdadb +2·abcbdcdb
- {2,5}: -4·abacbcab -2·abacbcad +2·abcabcab +1·abcabcac +1·abcabcad +2·abcabdab +1·abcabdac +1·abcabdad -2·abcdbdad
- {2,5} {6,8}: +1·abcabcac +1·abcabdad -2·abcdbdad
- {2,5,8}: -4·abacbcab +2·abcabcab +2·abcabdab
- {2,6}: +2·ababcbac -2·ababcbad -2·abacabcb +2·abacabcd -1·abacdbad +4·abacdbcd +1·abcacbab +2·abcacbad +1·abcadbab -1·abcdabdb -3·abcdabdc -3·abcdcbad +1·abcdcbdb -1·abcdcbdc
- {2,6} {3,5}: -2·abacabcb +2·abacabcd +1·abcacbab +2·abcacbad -3·abcdcbad +1·abcdcbdb -1·abcdcbdc
- {2,6,8}: -2·abacabcb +1·abcacbab +1·abcadbab -1·abcdabdb +1·abcdcbdb
- {2,6,8} {3,5}: -2·abacabcb +1·abcacbab +1·abcdcbdb
- {2,7}: -4·ababcdbc +2·abcbcdbc +2·abcbcdbd +4·abcdadbd -4·abcdcdbd
- {2,7} {4,6}: +4·abcdadbd -4·abcdcdbd
- {2,7} {3,5}: +2·abcbcdbc +2·abcbcdbd -4·abcdcdbd
- {2,8}: -2·abacabcb -1·abacadcb -4·abacbcab +4·abacdcab +2·abcabcab +2·abcabdab +1·abcacbab +1·abcadbab -4·abcadcab -2·abcbdadb +2·abcbdcdb -1·abcdabdb +1·abcdcadb +1·abcdcbdb
- {2,8} {5,7}: -2·abcbdadb +2·abcbdcdb
- {2,8} {4,6}: -4·abacbcab +4·abacdcab
- {2,8} {4,7}: -2·abacabcb -1·abacadcb +2·abcabcab +2·abcabdab +1·abcacbab +1·abcadbab -4·abcadcab -1·abcdabdb +1·abcdcadb +1·abcdcbdb
- {2,8} {3,5}: -2·abacabcb -1·abacadcb +1·abcacbab +1·abcdcadb +1·abcdcbdb
- {2,8} {3,6}: +2·abcabcab -4·abcadcab +2·abcbdcdb
- {2,8} {3,7}: -4·abacbcab +4·abacdcab
- {2,8} {3,7} {4,6}: -4·abacbcab +4·abacdcab
- {1,3}: +2·ababcbac -2·ababcbad -4·ababcdbc -2·abacabcb +2·abacabcd -1·abacacad +1·abacadad -1·abacadcb +1·abacadcd -4·abacbcab -2·abacbcad -1·abacdbad +4·abacdbcd +4·abacdcab +3·abacdcad
- {1,3} {6,8}: -2·abacabcb +1·abacadad +1·abacadcd
- {1,3} {5,7}: -1·abacacad +1·abacadad
- {1,3} {5,8}: +2·ababcbac -4·ababcdbc -4·abacbcab -1·abacdbad +4·abacdbcd +3·abacdcad
- {1,3} {4,6}: +2·ababcbac -2·ababcbad -1·abacacad -4·abacbcab -2·abacbcad +4·abacdcab +3·abacdcad
- {1,3} {4,7}: -4·ababcdbc -2·abacabcb +2·abacabcd -1·abacadcb +1·abacadcd +4·abacdbcd
- {1,3,5}: -2·abacabcb +2·abacabcd -1·abacacad +1·abacadad -1·abacadcb +1·abacadcd
- {1,3,5} {6,8}: -2·abacabcb +1·abacadad +1·abacadcd
- {1,3,5,7}: -1·abacacad +1·abacadad
- {1,3,7}: +2·ababcbac -2·ababcbad -1·abacacad +1·abacadad -4·abacbcab -2·abacbcad -1·abacdbad +4·abacdcab +3·abacdcad
- {1,3,7} {4,6}: +2·ababcbac -2·ababcbad -1·abacacad -4·abacbcab -2·abacbcad +4·abacdcab +3·abacdcad
- {1,4}: +2·abcabcab +1·abcabcac +1·abcabcad +2·abcabdab +1·abcabdac +1·abcabdad +1·abcacbab +2·abcacbad -5·abcacdad +1·abcadbab -4·abcadcab +1·abcadcac -4·abcadcad
- {1,4} {6,8}: +1·abcabcac +1·abcabdad +1·abcacbab -5·abcacdad +1·abcadbab +1·abcadcac
- {1,4} {5,8}: +2·abcabcab +2·abcabdab -4·abcadcad
- {1,4,7}: +2·abcabcab +1·abcabcac +1·abcabcad +2·abcabdab +1·abcabdac +1·abcabdad +1·abcacbab +2·abcacbad -5·abcacdad +1·abcadbab -4·abcadcab +1·abcadcac -4·abcadcad
- {1,5}: -2·abacabcb +2·abacabcd -1·abacacad +1·abacadad -1·abacadcb +1·abacadcd -1·abcdabdb -3·abcdabdc +3·abcdacad -3·abcdadad +4·abcdadbd
- {1,5} {6,8}: -2·abacabcb +1·abacadad +1·abacadcd -1·abcdabdb -3·abcdadad +4·abcdadbd
- {1,5,7}: -1·abacacad +1·abacadad +3·abcdacad -3·abcdadad
- {1,6}: -2·abcbdadb +2·abcbdadc +1·abcdcadb -1·abcdcadc
- {1,6} {3,5}: +1·abcdcadb -1·abcdcadc
- {1,6} {2,4}: -2·abcbdadb +2·abcbdadc
- {1,7}: +2·ababcbac -2·ababcbad -1·abacacad +1·abacadad -4·abacbcab -2·abacbcad -1·abacdbad +4·abacdcab +3·abacdcad +2·abcabcab +1·abcabcac +1·abcabcad +2·abcabdab +1·abcabdac +1·abcabdad +1·abcacbab +2·abcacbad -5·abcacdad +1·abcadbab -4·abcadcab +1·abcadcac -4·abcadcad +3·abcdacad -3·abcdadad -2·abcdbdad -3·abcdcbad +5·abcdcdad
- {1,7} {4,6}: +2·ababcbac -2·ababcbad -1·abacacad -4·abacbcab -2·abacbcad +4·abacdcab +3·abacdcad -3·abcdadad -2·abcdbdad +5·abcdcdad
- {1,7} {3,5}: -1·abacacad +1·abacadad +1·abcacbab +2·abcacbad -5·abcacdad -3·abcdcbad +5·abcdcdad
- {1,7} {3,6}: +2·abcabcab +1·abcabcac +1·abcabcad -4·abcadcab +1·abcadcac -4·abcadcad +3·abcdacad
- {1,7} {2,4}: +2·ababcbac -2·ababcbad
- {1,7} {2,4,6}: +2·ababcbac -2·ababcbad
- {1,7} {2,5}: -4·abacbcab -2·abacbcad +2·abcabcab +1·abcabcac +1·abcabcad +2·abcabdab +1·abcabdac +1·abcabdad -2·abcdbdad
- {1,7} {2,6}: +2·ababcbac -2·ababcbad -1·abacdbad +1·abcacbab +2·abcacbad +1·abcadbab -3·abcdcbad
- {1,7} {2,6} {3,5}: +1·abcacbab +2·abcacbad -3·abcdcbad

The reducer allows 18 ring colourings. Of these, 9 extend into the configuration: abcacbac, abcacbad, abcacdab, abcacdac, abcacdad, abcadbac, abcadbad, abcadcab, abcadcad. The other 9 all have a positive entry: abcabcab, abcabcac, abcabcad, abcabdab, abcabdac, abcabdad, abcacbab, abcadbab, abcadcac.

## Configuration 26 (ring size 9): merge ring vertices 1~3~8 4~6

200 non-zero entries, largest 11; 99 extension witnesses; 225 non-empty sums with 4291 terms.

Positive entries: abababcab, abababcac, abababcad, 8·ababacbcd, 2·ababacbdb, 2·ababacbdc, 9·ababacdcd, 2·ababcabac, 5·ababcacac, 4·ababcadab, ababcbcab, ababcbdab, ababcbdac, ababcbdad, ababcbdcd, ababcdbdc, ababcdcac, 5·ababcdcdb, 6·abacabcab, 2·abacabcbd, 8·abacabcdc, 3·abacabdbd, 4·abacabdcd, 2·abacacacd, abacacbab, 5·abacacbac, 5·abacacbcd, 6·abacacdad, 9·abacacdcb, abacadacd, 4·abacadbcd, 9·abacadbdc, abacadcbc, 6·abacadcdc, 2·abacbacac, abacbcbab, abacbcbcd, abacbcdad, abacbcdcb, abacdacad, abacdbacd, abacdbadc, 2·abacdbcad, abacdbdac, 4·abacdbdad, 2·abacdbdcd, 4·abacdcadb, abacdcbab, 3·abacdcbcd, 5·abacdcdab, 6·abacdcdad, abcababdb, abcabacad, 2·abcabacdb, abcabcbdc, 2·abcabdadb, 3·abcabdbdb, 2·abcacacac, 2·abcacbabd, 3·abcacbdac, abcacdadb, 2·abcacdbab, 6·abcacdcab, abcadacab, 3·abcadbcdb, 2·abcadbcdc, 2·abcadbdbd, abcbcabac, 4·abcbcadab, 3·abcbcadac, 2·abcbcadbc, 3·abcbcdabd, 3·abcbcdacb, 2·abcbcdbab, 7·abcbcdbac, 8·abcbcdbdb, 5·abcbdabac, 3·abcbdacdb, 2·abcbdadac, 5·abcbdadad, abcbdbcdc, abcbdbdbd, abcbdbdcd, abcdabdbd, abcdadacd, 2·abcdadbdb, abcdadcbd, 3·abcdadcdb, abcdbacab, abcdbacad, abcdbdbcd, 4·abcdbdcab, 6·abcdcabab, 2·abcdcabac, abcdcabdb, 3·abcdcacdb, abcdcacdc, 8·abcdcadab, 2·abcdcadac, 2·abcdcbabc, abcdcbdab, abcdcdabd, 2·abcdcdadc, 5·abcdcdbad, 3·abcdcdbdb, 3·abcdcdbdc, 3·abcdcdcdb

Negative entries (each must extend into the configuration): 2·ababacbac, ababacbad, 9·ababacbcb, ababacdbc, 3·ababacdbd, 8·ababacdcb, 2·ababcabad, ababcacad, 6·ababcbcac, ababcbcad, ababcdacb, 3·ababcdbcb, 6·ababcdcab, ababcdcbc, 3·ababcdcdc, 4·abacabcbc, 7·abacabcdb, 5·abacabdbc, abacabdcb, 3·abacacacb, 5·abacacbad, 4·abacacbcb, 3·abacacbdc, 11·abacacdab, abacacdac, 2·abacacdbc, 9·abacacdcd, 4·abacadbcb, 8·abacadbdb, abacadcad, abacadcbd, 3·abacadcdb, abacbcbad, abacbcdac, 2·abacbdacb, 3·abacbdcab, 3·abacdacab, abacdadab, 7·abacdadad, abacdbcac, abacdbcbd, 2·abacdbcdc, 2·abacdbdbd, 3·abacdcacb, 6·abacdcbad, abacdcdac, 2·abacdcdcb, abcacbadc, 4·abcacbdad, 2·abcacdadc, 3·abcacdbad, 4·abcacdbdc, abcacdcad, 4·abcacdcdb, 3·abcadacdb, abcadadab, 3·abcadadad, 2·abcadbadc, abcadbdac, 2·abcadbdad, 3·abcadbdcd, 11·abcbcabad, 5·abcbcabdc, 10·abcbcadad, 5·abcbcdadc, abcbcdbad, 3·abcbcdbdc, 3·abcbcdcdc, 4·abcbdacab, 3·abcbdacad, abcbdbcbd, 3·abcbdbcdb, abcbdcbdc, 2·abcdabcdb, abcdadadb, 2·abcdadbdc, 3·abcdadcdc, 3·abcdbacdb, 2·abcdbadab, 3·abcdbadad, 5·abcdbdbdb, 2·abcdbdbdc, abcdbdcad, 7·abcdcabad, 2·abcdcabdc, 3·abcdcbadc, abcdcbdac, 8·abcdcbdad, 3·abcdcdadb, abcdcdbac, 3·abcdcdbcd, 5·abcdcdcab, 2·abcdcdcad

The reducer allows 27 ring colourings. Of these, 15 extend into the configuration: ababcbcac, ababcbcad, abacacbac, abacacbad, abacacdab, abacacdac, abacbcbac, abacbcbad, abacbcdab, abacbcdac, abacdcbac, abacdcbad, abacdcdab, abacdcdac, abacdcdad. The other 12 all have a positive entry: abababcab, abababcac, abababcad, ababcbcab, ababcbdab, ababcbdac, ababcbdad, abacacbab, abacacdad, abacbcbab, abacbcdad, abacdcbab.

## Configuration 27 (ring size 9): contract [(3, 10), (10, 14)]

313 non-zero entries, largest 12; 136 extension witnesses; 230 non-empty sums with 6526 terms.

Positive entries: 8·abababcdc, 3·ababacacb, 3·ababacadb, 9·ababacbad, 7·ababacbcd, 6·ababacdac, 2·ababcabdc, 6·ababcadac, ababcbcac, 5·ababcbcad, 3·ababcbdcd, 2·ababcdabd, 2·ababcdbab, 7·ababcdbac, 5·ababcdbdc, 5·ababcdcbd, 9·abacababd, 4·abacabadc, 12·abacabcad, 5·abacabcbc, 12·abacabdac, 10·abacacacb, 5·abacacbab, 9·abacacbcd, 12·abacacdac, 12·abacacdcb, 12·abacadadc, 12·abacadbac, 12·abacadbdb, 10·abacadcbc, 3·abacadcbd, abacbabac, 3·abacbabad, abacbcbab, abacbcbad, 6·abacbcbcd, 6·abacbcbdb, abacbcdac, 4·abacbcdbc, 2·abacbdbcb, 11·abacdbabc, 4·abacdbabd, 3·abacdbacb, abacdbcab, 9·abacdbcad, 7·abacdbcdc, abacdbdac, 2·abacdbdcb, 12·abacdbdcd, 6·abacdcabc, 4·abacdcbab, 4·abacdcbcd, 7·abacdcbdb, abcabcabd, abcabcadb, abcabcbab, abcabcbad, abcabcbcb, abcabcbdb, abcabcdab, abcabcdad, abcabcdbd, abcabdbac, abcabdbdb, abcabdcbd, abcabdcdb, abcacabab, abcacabad, abcacacab, abcacacad, 3·abcacacbd, abcacacdb, abcacadab, abcacadad, abcacbabd, abcacbcab, abcacbcbc, abcacbcbd, abcacbcdb, abcacbdbd, 4·abcacbdcd, 8·abcacdacb, abcacdadb, 4·abcacdbcb, 2·abcacdbcd, 5·abcacdbdc, abcacdcab, abcacdcad, abcadabad, 2·abcadacab, 5·abcadbacd, 8·abcadbcac, 10·abcadbcad, 2·abcadbcbd, abcadbcdb, 4·abcadbcdc, 2·abcadbdad, 2·abcadbdbd, 4·abcadcabd, abcadcadb, abcadcdab, abcadcdad, abcbacabd, abcbacadb, abcbacbab, abcbacbad, abcbacbdb, abcbacdab, abcbacdad, abcbacdbd, abcbadadb, abcbadcab, abcbadcad, abcbadcdb, abcbcabab, abcbcacab, abcbcacbd, abcbcacdb, 4·abcbcadab, abcbcadad, abcbcbabd, abcbcbcab, 7·abcbcbcad, abcbcbcbd, abcbcbcdb, abcbcbdac, abcbcbdbd, 7·abcbcdacb, 7·abcbcdadb, abcbcdadc, abcbcdbcd, abcbcdbdb, abcbcdcab, 8·abcbcdcac, abcbcdcbd, abcbdabac, 4·abcbdacac, 12·abcbdacad, 4·abcbdacdb, abcbdadab, 3·abcbdadad, 3·abcbdbabd, 2·abcbdbacd, 3·abcbdbcad, 2·abcbdbdad, 3·abcbdcbab, 2·abcbdcbad, 4·abcbdcbcd, abcbdcbdb, abcbdcdbd, 6·abcbdcdcb, 10·abcdababd, 2·abcdabcad, 7·abcdabdac, abcdacabd, abcdacadb, abcdacbab, abcdacbad, abcdacbdb, abcdacdab, abcdacdad, abcdacdbc, abcdacdbd, 8·abcdadbac, 12·abcdadbdb, 5·abcdadcbd, abcdadcdb, 9·abcdbacab, abcdbcabd, abcdbcadb, abcdbcbab, abcdbcbad, abcdbcbdb, abcdbcdab, abcdbcdad, abcdbcdbd, 5·abcdbdadb, 3·abcdbdadc, 2·abcdbdbac, 4·abcdbdbdc, 7·abcdbdcad, 3·abcdbdcbd, 2·abcdcabab, abcdcacab, 2·abcdcacad, abcdcacbd, abcdcacdb, 4·abcdcadab, abcdcadad, abcdcbabd, abcdcbcab, abcdcbcbd, abcdcbcdb, 3·abcdcbdac, abcdcbdbd, 12·abcdcdbdc, 12·abcdcdcad, 4·abcdcdcdc

Negative entries (each must extend into the configuration): 9·ababacabd, ababacbac, 6·ababacbdc, 8·ababacdab, 12·ababacdad, 12·ababacdcb, ababcabac, 2·ababcabad, 5·ababcbadc, 8·ababcbcdc, 11·ababcbdac, 3·ababcbdad, 2·ababcdacb, 2·ababcdadc, 3·ababcdbad, 5·ababcdbcb, 3·ababcdcab, 2·ababcdcac, ababcdcbc, abacabacd, 4·abacabcab, 11·abacabcac, 12·abacabcbd, 2·abacabdab, 3·abacabdad, 12·abacabdbc, 11·abacacacd, 2·abacacbac, 4·abacacbad, 8·abacacbcb, 10·abacacdab, abacacdcd, 12·abacadacb, 8·abacadadb, 3·abacadbad, 8·abacadbdc, 5·abacadcac, 3·abacadcad, 7·abacadcdb, 3·abacbcbcb, 12·abacbcbdc, 6·abacbcdcb, 4·abacbcdcd, 12·abacbdabc, 5·abacbdbab, 7·abacdacab, 2·abacdacbd, 3·abacdbacd, 2·abacdbadc, 3·abacdbcac, 7·abacdbcbd, 3·abacdbdad, 8·abacdcbcb, 9·abacdcdbc, 9·abcacbacd, 12·abcacbcad, 10·abcacdbdb, 2·abcacdcbd, 2·abcadabab, 7·abcadacad, 4·abcadacbd, 7·abcadbabd, 6·abcadbadc, 5·abcadbcab, abcadcbab, 12·abcadcbad, 12·abcadcbdb, 10·abcadcdbd, 2·abcbcabac, 2·abcbcabad, 8·abcbcabcd, 4·abcbcacac, 12·abcbcacad, 5·abcbcdbad, 3·abcbcdbdc, 8·abcbcdcdb, 5·abcbdabab, 5·abcbdabad, abcbdacab, abcbdbadc, 2·abcbdbcab, 4·abcbdbcac, 6·abcbdbcbd, 2·abcbdcabd, 11·abcbdcacd, abcbdcbac, 9·abcbdcdab, 7·abcdabacd, 7·abcdabadc, 12·abcdabcac, 12·abcdabcbd, 8·abcdabdad, abcdadadb, 12·abcdadbdc, 7·abcdadcad, 4·abcdbabad, 9·abcdbacad, 4·abcdbdbad, 7·abcdbdbdb, 12·abcdbdcab, abcdbdcdb, 3·abcdcacac, 6·abcdcbacd, 4·abcdcbcac, 2·abcdcbcad, 2·abcdcbcdc, abcdcbdcd, abcdcdadb, 11·abcdcdadc, 6·abcdcdbac, 6·abcdcdbad, 2·abcdcdbcd, 8·abcdcdbdb, 2·abcdcdcab, 8·abcdcdcbd

The reducer allows 132 ring colourings. Of these, 42 extend into the configuration: abcacbcad, abcacdbdb, abcacdcbd, abcacdcdb, abcadbcbd, abcadcabd, abcadcbab, abcadcbad, abcadcbdb, abcadcdbd, abcbcabad, abcbcacad, abcbcdadb, abcbcdcab, abcbcdcad, abcbcdcdb, abcbdacab, abcbdacad, abcbdcabd, abcbdcadb, abcbdcbab, abcbdcbad, abcbdcdab, abcbdcdad, abcdababd, abcdabcab, abcdabcad, abcdabcbd, abcdbabab, abcdbabad, abcdbacab, abcdbacad, abcdbacbd, abcdcabad, abcdcacad, abcdcbcad, abcdcdadb, abcdcdbdb, abcdcdcab, abcdcdcad, abcdcdcbd, abcdcdcdb. The other 90 all have a positive entry: abcabcabd, abcabcadb, abcabcbab, abcabcbad, abcabcbdb, abcabcdab, abcabcdad, abcabcdbd, abcabdbdb, abcabdcbd, abcabdcdb, abcacabab, abcacabad, abcacacab, abcacacad, abcacacbd, abcacacdb, abcacadab, abcacadad, abcacbabd, abcacbcab, abcacbcbd, abcacbcdb, abcacbdbd, abcacdadb, abcacdcab, abcacdcad, abcadbcdb, abcadbdbd, abcadcadb, abcadcdab, abcadcdad, abcbacabd, abcbacadb, abcbacbab, abcbacbad, abcbacbdb, abcbacdab, abcbacdad, abcbacdbd, abcbadadb, abcbadcab, abcbadcad, abcbadcdb, abcbcabab, abcbcacab, abcbcacbd, abcbcacdb, abcbcadab, abcbcadad, abcbcbabd, abcbcbcab, abcbcbcad, abcbcbcbd, abcbcbcdb, abcbcbdbd, abcbcdbdb, abcbcdcbd, abcbdacdb, abcbdadab, abcbdadad, abcbdcbdb, abcbdcdbd, abcdacabd, abcdacadb, abcdacbab, abcdacbad, abcdacbdb, abcdacdab, abcdacdad, abcdacdbd, abcdbcabd, abcdbcadb, abcdbcbab, abcdbcbad, abcdbcbdb, abcdbcdab, abcdbcdad, abcdbcdbd, abcdcabab, abcdcacab, abcdcacbd, abcdcacdb, abcdcadab, abcdcadad, abcdcbabd, abcdcbcab, abcdcbcbd, abcdcbcdb, abcdcbdbd.

## Configuration 27 (ring size 9): merge ring vertices 1~3~6~8

114 non-zero entries, largest 8; 52 extension witnesses; 208 non-empty sums with 2756 terms.

Positive entries: 4·ababacbad, 4·ababacdab, 8·ababacdcd, ababcabab, ababcacab, ababcacac, ababcacad, ababcadab, 2·ababcdbab, 3·ababcdbac, ababcdbdb, abacabadc, abacabcbc, abacabdac, abacabdad, abacacdac, abacadadc, 4·abacadbac, 8·abacadbdb, 3·abacadcab, abacbabab, abacbabac, abacbabad, abacbacab, abacbacac, abacbacad, abacbadab, abacbadac, abacbadad, abacbcbdb, abacbcdbc, abacbcdcb, 3·abacdabac, 2·abacdacac, abacdadab, abacdadac, abacdadad, abacdbabc, 3·abacdbcac, 2·abacdbcad, abacdcbcd, abacdcdcd, abcabdbac, abcacdbcb, abcacdcbd, abcacdcdc, abcadacab, abcadcbad, abcbcdadb, abcbcdbac, abcbdabad, abcbdabcb, 2·abcbdacab, abcbdacac, 2·abcbdacad, 2·abcbdadab, 2·abcbdadad, abcbdbcad, abcdbcbab, abcdbdbad, abcdbdbdb, 2·abcdcacab, abcdcdbdc

Negative entries (each must extend into the configuration): 4·ababacbab, 4·ababacdad, 8·ababacdcb, 2·ababcabac, 4·ababcabad, ababcadac, 5·ababcadad, ababcbdac, ababcdbdc, 2·ababcdcab, 2·ababcdcac, abacababd, abacabcac, abacacdbc, abacadadb, 4·abacadbab, 8·abacadbdc, 5·abacadcac, abacbcbdc, abacbcdcd, abacbdbab, abacbdcbc, 3·abacdabab, 4·abacdacab, 3·abacdacad, abacdbabd, 2·abacdbdac, 2·abacdbdad, abacdcbcb, abacdcdcb, abcacbcad, abcacbcdc, abcacdbcd, abcacdcdb, abcadabad, abcadbcac, abcbcabac, abcbcacad, abcbcdadc, abcbdabab, abcbdabcd, abcbdcdab, abcbdcdad, 3·abcdbabab, 2·abcdbabad, 2·abcdbacab, 2·abcdbacad, abcdbdbdc, abcdbdcab, abcdbdcad, abcdcdbdb

The reducer allows 27 ring colourings. Of these, 8 extend into the configuration: ababcabac, ababcabad, ababcadac, ababcadad, abacdabab, abacdabad, abacdacab, abacdacad. The other 19 all have a positive entry: ababcabab, ababcacab, ababcacac, ababcacad, ababcadab, abacbabab, abacbabac, abacbabad, abacbacab, abacbacac, abacbacad, abacbadab, abacbadac, abacbadad, abacdabac, abacdacac, abacdadab, abacdadac, abacdadad.

## Configuration 38 (ring size 9): contract [(1, 11), (11, 15)]

226 non-zero entries, largest 5; 157 extension witnesses; 231 non-empty sums with 4854 terms.

Positive entries: ababacabc, ababacbdb, ababacbdc, ababacdac, ababacdbd, ababacdcb, ababcabab, 2·ababcadac, ababcadcb, ababcbacd, ababcbcac, ababcbcbd, 2·ababcbcdb, ababcbcdc, ababcbdbd, ababcdadc, ababcdbad, ababcdcab, abacabdbd, abacabdcd, 2·abacacbab, abacacbdc, abacacdad, abacacdbc, abacacdcb, abacadadc, abacadbac, 2·abacadbdc, abacbabad, 2·abacbabdc, abacbacab, abacbacbd, 2·abacbadac, abacbcdcb, abacdabab, abacdabad, abacdacab, abacdadac, abacdbdac, abacdcadb, abacdcbab, 2·abacdcdad, 2·abcababab, 2·abcabcdcd, abcabdadb, abcabdbcb, abcabdcad, abcabdcbc, abcacabab, abcacabdc, abcacacab, 3·abcacadac, abcacbcbd, abcacdadb, 3·abcacdbac, abcacdbdc, 2·abcadabab, abcadabac, 2·abcadacad, abcadadab, 2·abcadadbd, abcadbcbc, abcadbcdb, abcadbcdc, abcadbdbc, abcadbdcb, abcadcacb, 2·abcadcdab, abcadcdad, abcbababd, abcbabcab, 3·abcbabcbd, 3·abcbabcdc, 3·abcbabdad, 3·abcbabdbd, 2·abcbabdcb, abcbabdcd, abcbacbcb, abcbacdcb, abcbadacb, 3·abcbadbcd, 4·abcbadbdc, 3·abcbadcdc, abcbcbcdb, 2·abcbcbdac, 4·abcbcbdbd, abcbcdbad, 2·abcbcdbdb, 2·abcbdabad, 2·abcbdacab, 4·abcbdacad, abcbdacdb, 2·abcbdadbd, abcbdbadc, abcbdbcad, abcbdbcbc, 2·abcbdbdac, 3·abcbdcdbd, abcbdcdcb, abcdabcac, abcdabdbc, 2·abcdacabd, abcdacbcd, abcdacbdc, abcdacdbc, abcdacdcd, abcdadcbc, abcdadcdb, abcdbcbcb, abcdbcdbc, abcdbdbcd, 5·abcdbdbdc, 2·abcdbdcdc, 2·abcdcabab, abcdcacab, 3·abcdcacbd, abcdcadac, abcdcdbcd, abcdcdbdc, abcdcdcbc, abcdcdcdc

Negative entries (each must extend into the configuration): abababcad, 2·abababcbc, abababcdb, abababcdc, 2·ababacbcb, ababacbcd, 3·ababacdbc, ababacdcd, ababcacab, 2·ababcadab, 2·ababcbadc, 2·ababcbcbc, 2·ababcbdab, 2·ababcbdad, ababcbdcb, 2·ababcbdcd, 2·ababcdbac, 2·abacacbad, 2·abacadabc, abacadbab, abacadbad, abacbdadc, abacbdbac, abacbdbdc, abacdabac, abacdabdc, 2·abacdacad, 3·abacdadab, 2·abacdadad, 3·abacdadbc, 2·abcababad, abcabacdb, abcabadad, abcabdbcd, abcabdbdb, 2·abcabdbdc, abcabdcbd, 2·abcabdcdb, 2·abcabdcdc, abcacabac, 2·abcacacad, abcacadab, 3·abcacadad, abcacdbab, abcacdbad, abcadabdc, abcadacdb, 3·abcadadad, 2·abcadbcad, 2·abcadbdbd, 3·abcadcabd, abcadcbab, 2·abcadcbad, abcbabadc, 2·abcbabcac, 2·abcbabdbc, abcbacbcd, 2·abcbacbdb, abcbacbdc, 2·abcbacdbc, 5·abcbacdcd, 2·abcbadadb, abcbadbcb, 2·abcbadcab, 2·abcbadcbd, abcbadcdb, 4·abcbcabdc, abcbcadac, 2·abcbcbcbc, abcbcbdad, 2·abcbcbdbc, abcbcdadc, 3·abcbdabac, 2·abcbdacac, abcbdadab, abcbdadad, abcbdbcac, abcbdbcdc, abcbdbdad, 4·abcbdbdbc, 2·abcbdbdcb, abcbdbdcd, 2·abcdabcbd, 2·abcdabcdc, abcdabdbd, 2·abcdabdcb, abcdacbcb, 2·abcdacdcb, abcdadabc, abcdadbab, abcdadbcd, abcdadbdc, 2·abcdadcdc, 2·abcdbabcd, abcdbacac, 2·abcdbacad, 3·abcdbdbdb, abcdbdcbc, abcdbdcbd, abcdcadab, 3·abcdcdbac, abcdcdbcb, 3·abcdcdbdb, 2·abcdcdcbd, 3·abcdcdcdb

The reducer allows 116 ring colourings. Of these, 100 extend into the configuration: abababcbc, abababcbd, abababcdb, abababcdc, ababacbcb, ababacbcd, ababacbdc, ababacdbc, ababacdcb, ababacdcd, ababcbcbc, ababcbcdc, ababcbdbc, ababcbdcb, ababcbdcd, abcabdbcd, abcabdbdb, abcabdbdc, abcabdcbd, abcabdcdb, abcabdcdc, abcadbcbd, abcadbcdb, abcadbcdc, abcadbdbd, abcadbdcd, abcbabcbc, abcbabcbd, abcbabcdb, abcbabcdc, abcbabdbc, abcbabdbd, abcbabdcb, abcbabdcd, abcbacbcb, abcbacbcd, abcbacbdb, abcbacbdc, abcbacdbc, abcbacdbd, abcbacdcb, abcbacdcd, abcbadbcb, abcbadbcd, abcbadbdb, abcbadbdc, abcbadcbc, abcbadcbd, abcbadcdb, abcbadcdc, abcbcbcbc, abcbcbcbd, abcbcbcdb, abcbcbcdc, abcbcbdbc, abcbcbdbd, abcbcbdcb, abcbcbdcd, abcbdbcbc, abcbdbcbd, abcbdbcdb, abcbdbcdc, abcbdbdbc, abcbdbdbd, abcbdbdcb, abcbdbdcd, abcdabcbc, abcdabcbd, abcdabcdb, abcdabcdc, abcdabdbc, abcdabdbd, abcdabdcb, abcdabdcd, abcdacbcb, abcdacbdb, abcdacdbc, abcdacdbd, abcdacdcb, abcdadbcb, abcdadbcd, abcdadbdb, abcdadbdc, abcdadcbc, abcdadcbd, abcdadcdb, abcdadcdc, abcdbdbcb, abcdbdbcd, abcdbdbdb, abcdbdbdc, abcdbdcbc, abcdbdcbd, abcdbdcdb, abcdbdcdc, abcdcdbcb, abcdcdbdb, abcdcdcbc, abcdcdcbd, abcdcdcdb. The other 16 all have a positive entry: ababacbdb, ababacdbd, ababcbcbd, ababcbcdb, ababcbdbd, abcabdbcb, abcabdcbc, abcadbcbc, abcadbdbc, abcadbdcb, abcdacbcd, abcdacbdc, abcdacdcd, abcdcdbcd, abcdcdbdc, abcdcdcdc.

## Configuration 38 (ring size 9): merge ring vertices 2~4~6 7~9

31 non-zero entries, largest 2; 36 extension witnesses; 150 non-empty sums with 858 terms.

Positive entries: abababcac, abababcbd, ababcadac, ababcbcad, ababcbdbd, abacbacab, abacbdcad, 2·abcacadac, abcadacab, abcadadac, abcbcbcac, abcbcbcbd, 2·abcbdbcac, 2·abcbdbcbd, abcdbabac

Negative entries (each must extend into the configuration): abababcad, abababcbc, ababcbdad, ababcbdbc, abacbdbad, abacdacab, abacdacad, abcabacab, abcabacad, abcacacad, abcadacad, abcbcadac, abcbcbcbc, abcbcbdac, 2·abcbdbcbc, 2·abcbdbdac

Extensions (colours of vertices 10 to 16): abababcad by abcdcdc; abababcbc by bcdcdad; abababcdc by bcdcdab; ababcbcac by bcdcadb; ababcbcbc by bcdcdad; ababcbcdc by bcdcdab; ababcbdad by bdcdacb; ababcbdbc by abdcdcd; ababcbdcd by bcdcdab; abacbdbad by bdcdacb; abacdacab by abcdbdc; abacdacad by abcdbdc; abcabacab by abcdcdc; abcabacad by abcdcdc; abcacacad by abcdbdc; abcadacad by abcdbdc; abcbabcac by bcdacdb; abcbabcbc by bcdacad; abcbabcdc by bcdacab; abcbabdad by bdcadcb; abcbabdbd by bdcacac; abcbabdcd by bcdacab; abcbcadac by bdcadcb; abcbcbcbc by bcdadad; abcbcbcdc by bcdadab; abcbcbdac by bdcadcb; abcbcbdad by bdcadcb; abcbcbdbd by bdcadac; abcbcbdcd by bcdadab; abcbdbcac by bcdacdb; abcbdbcbc by bcdacad; abcbdbcdc by bcdacab; abcbdbdac by bdcdacb; abcbdbdad by bdcdacb; abcbdbdbd by bdcacac; abcbdbdcd by bcdacab.

Sums (blocks of the partition: colourings with their entries; partitions not listed have none):

- nothing merged: +1·abababcac -1·abababcad -1·abababcbc +1·abababcbd +1·ababcadac +1·ababcbcad -1·ababcbdad -1·ababcbdbc +1·ababcbdbd +1·abacbacab -1·abacbdbad +1·abacbdcad -1·abacdacab -1·abacdacad -1·abcabacab -1·abcabacad -1·abcacacad +2·abcacadac +1·abcadacab -1·abcadacad +1·abcadadac -1·abcbcadac +1·abcbcbcac -1·abcbcbcbc +1·abcbcbcbd -1·abcbcbdac +2·abcbdbcac -2·abcbdbcbc +2·abcbdbcbd -2·abcbdbdac +1·abcdbabac
- {7,9}: +1·abababcac -1·abababcbc -1·ababcbdad +1·ababcbdbd +1·abcbcbcac -1·abcbcbcbc +2·abcbdbcac -2·abcbdbcbc
- {6,8}: -1·abababcbc +1·abababcbd +1·ababcadac -1·ababcbdbc +1·ababcbdbd +1·abacbacab -1·abacdacab -1·abacdacad -1·abcabacab -1·abcabacad -1·abcacacad +2·abcacadac +1·abcadacab -1·abcadacad +1·abcadadac -1·abcbcadac -1·abcbcbcbc +1·abcbcbcbd -2·abcbdbcbc +2·abcbdbcbd +1·abcdbabac
- {6,9}: -1·abacbdbad +1·abacbdcad
- {5,7}: +1·ababcbcad -1·abacbdbad -1·abcacacad +1·abcadadac +1·abcbcbcac -1·abcbcbcbc +1·abcbcbcbd -2·abcbdbdac +1·abcdbabac
- {5,7,9}: +1·abcbcbcac -1·abcbcbcbc
- {5,8}: +1·abababcac -1·abababcad
- {5,9}: +1·ababcadac -1·ababcbdbc +1·abacbacab -1·abacdacad -1·abcabacab +2·abcacadac -1·abcadacad -1·abcbcadac +1·abcbcbcac -1·abcbcbcbc -1·abcbcbdac +2·abcbdbcbd
- {5,9} {6,8}: +1·ababcadac -1·ababcbdbc +1·abacbacab -1·abacdacad -1·abcabacab +2·abcacadac -1·abcadacad -1·abcbcadac -1·abcbcbcbc +2·abcbdbcbd
- {4,6}: +1·abababcac -1·abababcad -1·abababcbc +1·abababcbd +1·ababcbcad -1·ababcbdad -1·ababcbdbc +1·ababcbdbd -1·abcabacab -1·abcabacad -1·abcacacad +2·abcacadac +1·abcadacab -1·abcadacad +1·abcadadac +1·abcbcbcac -1·abcbcbcbc +1·abcbcbcbd -1·abcbcbdac +2·abcbdbcac -2·abcbdbcbc +2·abcbdbcbd -2·abcbdbdac
- {4,6} {7,9}: +1·abababcac -1·abababcbc -1·ababcbdad +1·ababcbdbd +1·abcbcbcac -1·abcbcbcbc +2·abcbdbcac -2·abcbdbcbc
- {4,6,8}: -1·abababcbc +1·abababcbd -1·ababcbdbc +1·ababcbdbd -1·abcabacab -1·abcabacad -1·abcacacad +2·abcacadac +1·abcadacab -1·abcadacad +1·abcadadac -1·abcbcbcbc +1·abcbcbcbd -2·abcbdbcbc +2·abcbdbcbd
- {4,7}: +1·abacbacab +1·abacbdcad -1·abacdacab -1·abacdacad
- {4,8}: -1·abababcbc +1·abababcbd -1·ababcbdbc +1·ababcbdbd -1·abcabacab -1·abcabacad -1·abcacacad +2·abcacadac +1·abcadacab -1·abcadacad +1·abcadadac -1·abcbcbcbc +1·abcbcbcbd -2·abcbdbcbc +2·abcbdbcbd
- {4,8} {5,7}: -1·abcacacad +1·abcadadac -1·abcbcbcbc +1·abcbcbcbd
- {3,5}: +1·abababcac -1·abababcad -1·abababcbc +1·abababcbd -1·abcacacad +2·abcacadac -1·abcbcadac +1·abcbcbcac -1·abcbcbcbc +1·abcbcbcbd -1·abcbcbdac
- {3,5} {7,9}: +1·abababcac -1·abababcbc +1·abcbcbcac -1·abcbcbcbc
- {3,5} {6,8}: -1·abababcbc +1·abababcbd -1·abcacacad +2·abcacadac -1·abcbcadac -1·abcbcbcbc +1·abcbcbcbd
- {3,5,7}: -1·abcacacad +1·abcbcbcac -1·abcbcbcbc +1·abcbcbcbd
- {3,5,7,9}: +1·abcbcbcac -1·abcbcbcbc
- {3,5,8}: +1·abababcac -1·abababcad
- {3,5,9}: +2·abcacadac -1·abcbcadac +1·abcbcbcac -1·abcbcbcbc -1·abcbcbdac
- {3,5,9} {6,8}: +2·abcacadac -1·abcbcadac -1·abcbcbcbc
- {3,6}: +1·ababcadac +1·abacbacab -1·abacdacab -1·abacdacad
- {3,6,8}: +1·ababcadac +1·abacbacab -1·abacdacab -1·abacdacad
- {3,7}: -1·abcabacab -1·abcabacad -1·abcacacad +1·abcadacab -1·abcadacad +1·abcbcbcac -1·abcbcbcbc +1·abcbcbcbd +2·abcbdbcac -2·abcbdbcbc +2·abcbdbcbd
- {3,7} {4,6}: -1·abcabacab -1·abcabacad -1·abcacacad +1·abcadacab -1·abcadacad +1·abcbcbcac -1·abcbcbcbc +1·abcbcbcbd +2·abcbdbcac -2·abcbdbcbc +2·abcbdbcbd
- {3,7,9}: +1·abcbcbcac -1·abcbcbcbc +2·abcbdbcac -2·abcbdbcbc
- {3,7,9} {4,6}: +1·abcbcbcac -1·abcbcbcbc +2·abcbdbcac -2·abcbdbcbc
- {3,8}: +1·abababcac -1·abababcad +1·ababcadac +1·ababcbcad -1·ababcbdad +1·abacbacab -1·abacbdbad +1·abacbdcad -1·abacdacab -1·abacdacad
- {3,8} {5,7}: +1·ababcbcad -1·abacbdbad
- {3,8} {4,6}: +1·abababcac -1·abababcad +1·ababcbcad -1·ababcbdad
- {3,8} {4,7}: +1·abacbacab +1·abacbdcad -1·abacdacab -1·abacdacad
- {3,9}: +2·abcacadac +1·abcadadac -1·abcbcadac +1·abcbcbcac -1·abcbcbcbc -1·abcbcbdac +2·abcbdbcac -2·abcbdbcbc -2·abcbdbdac +1·abcdbabac
- {3,9} {6,8}: +2·abcacadac +1·abcadadac -1·abcbcadac -1·abcbcbcbc -2·abcbdbcbc +1·abcdbabac
- {3,9} {5,7}: +1·abcadadac +1·abcbcbcac -1·abcbcbcbc -2·abcbdbdac +1·abcdbabac
- {3,9} {4,6}: +2·abcacadac +1·abcadadac +1·abcbcbcac -1·abcbcbcbc -1·abcbcbdac +2·abcbdbcac -2·abcbdbcbc -2·abcbdbdac
- {3,9} {4,6,8}: +2·abcacadac +1·abcadadac -1·abcbcbcbc -2·abcbdbcbc
- {3,9} {4,8}: +2·abcacadac +1·abcadadac -1·abcbcbcbc -2·abcbdbcbc
- {3,9} {4,8} {5,7}: +1·abcadadac -1·abcbcbcbc
- {2,4}: +1·abababcac -1·abababcad -1·abababcbc +1·abababcbd +1·ababcadac +1·ababcbcad -1·ababcbdad -1·ababcbdbc +1·ababcbdbd -1·abcbcadac +1·abcbcbcac -1·abcbcbcbc +1·abcbcbcbd -1·abcbcbdac +2·abcbdbcac -2·abcbdbcbc +2·abcbdbcbd -2·abcbdbdac
- {2,4} {7,9}: +1·abababcac -1·abababcbc -1·ababcbdad +1·ababcbdbd +1·abcbcbcac -1·abcbcbcbc +2·abcbdbcac -2·abcbdbcbc
- {2,4} {6,8}: -1·abababcbc +1·abababcbd +1·ababcadac -1·ababcbdbc +1·ababcbdbd -1·abcbcadac -1·abcbcbcbc +1·abcbcbcbd -2·abcbdbcbc +2·abcbdbcbd
- {2,4} {5,7}: +1·ababcbcad +1·abcbcbcac -1·abcbcbcbc +1·abcbcbcbd -2·abcbdbdac
- {2,4} {5,7,9}: +1·abcbcbcac -1·abcbcbcbc
- {2,4} {5,8}: +1·abababcac -1·abababcad
- {2,4} {5,9}: +1·ababcadac -1·ababcbdbc -1·abcbcadac +1·abcbcbcac -1·abcbcbcbc -1·abcbcbdac +2·abcbdbcbd
- {2,4} {5,9} {6,8}: +1·ababcadac -1·ababcbdbc -1·abcbcadac -1·abcbcbcbc +2·abcbdbcbd
- {2,4,6}: +1·abababcac -1·abababcad -1·abababcbc +1·abababcbd +1·ababcbcad -1·ababcbdad -1·ababcbdbc +1·ababcbdbd +1·abcbcbcac -1·abcbcbcbc +1·abcbcbcbd -1·abcbcbdac +2·abcbdbcac -2·abcbdbcbc +2·abcbdbcbd -2·abcbdbdac
- {2,4,6} {7,9}: +1·abababcac -1·abababcbc -1·ababcbdad +1·ababcbdbd +1·abcbcbcac -1·abcbcbcbc +2·abcbdbcac -2·abcbdbcbc
- {2,4,6,8}: -1·abababcbc +1·abababcbd -1·ababcbdbc +1·ababcbdbd -1·abcbcbcbc +1·abcbcbcbd -2·abcbdbcbc +2·abcbdbcbd
- {2,4,8}: -1·abababcbc +1·abababcbd -1·ababcbdbc +1·ababcbdbd -1·abcbcbcbc +1·abcbcbcbd -2·abcbdbcbc +2·abcbdbcbd
- {2,4,8} {5,7}: -1·abcbcbcbc +1·abcbcbcbd
- {2,5}: +1·abacbacab -1·abacbdbad +1·abacbdcad -1·abcabacab -1·abcabacad +1·abcdbabac
- {2,5} {6,8}: +1·abacbacab -1·abcabacab -1·abcabacad +1·abcdbabac
- {2,5} {6,9}: -1·abacbdbad +1·abacbdcad
- {2,5,7}: -1·abacbdbad +1·abcdbabac
- {2,5,9}: +1·abacbacab -1·abcabacab
- {2,5,9} {6,8}: +1·abacbacab -1·abcabacab
- {2,6}: +1·abababcac -1·abababcad -1·abababcbc +1·abababcbd +1·ababcbcad -1·ababcbdad -1·ababcbdbc +1·ababcbdbd +1·abcbcbcac -1·abcbcbcbc +1·abcbcbcbd -1·abcbcbdac +2·abcbdbcac -2·abcbdbcbc +2·abcbdbcbd -2·abcbdbdac
- {2,6} {7,9}: +1·abababcac -1·abababcbc -1·ababcbdad +1·ababcbdbd +1·abcbcbcac -1·abcbcbcbc +2·abcbdbcac -2·abcbdbcbc
- {2,6} {3,5}: +1·abababcac -1·abababcad -1·abababcbc +1·abababcbd +1·abcbcbcac -1·abcbcbcbc +1·abcbcbcbd -1·abcbcbdac
- {2,6} {3,5} {7,9}: +1·abababcac -1·abababcbc +1·abcbcbcac -1·abcbcbcbc
- {2,6,8}: -1·abababcbc +1·abababcbd -1·ababcbdbc +1·ababcbdbd -1·abcbcbcbc +1·abcbcbcbd -2·abcbdbcbc +2·abcbdbcbd
- {2,6,8} {3,5}: -1·abababcbc +1·abababcbd -1·abcbcbcbc +1·abcbcbcbd
- {2,7}: -1·abacbdbad +1·abcdbabac
- {2,8}: -1·abababcbc +1·abababcbd -1·ababcbdbc +1·ababcbdbd -1·abcbcbcbc +1·abcbcbcbd -2·abcbdbcbc +2·abcbdbcbd
- {2,8} {5,7}: -1·abcbcbcbc +1·abcbcbcbd
- {2,8} {4,6}: -1·abababcbc +1·abababcbd -1·ababcbdbc +1·ababcbdbd -1·abcbcbcbc +1·abcbcbcbd -2·abcbdbcbc +2·abcbdbcbd
- {2,8} {3,5}: -1·abababcbc +1·abababcbd -1·abcbcbcbc +1·abcbcbcbd
- {2,8} {3,5,7}: -1·abcbcbcbc +1·abcbcbcbd
- {2,8} {3,7}: -1·abcbcbcbc +1·abcbcbcbd -2·abcbdbcbc +2·abcbdbcbd
- {2,8} {3,7} {4,6}: -1·abcbcbcbc +1·abcbcbcbd -2·abcbdbcbc +2·abcbdbcbd
- {2,9}: +1·abacbacab -1·abacdacab -1·abcabacab +1·abcadacab
- {2,9} {6,8}: +1·abacbacab -1·abacdacab -1·abcabacab +1·abcadacab
- {2,9} {4,6}: -1·abcabacab +1·abcadacab
- {2,9} {4,6,8}: -1·abcabacab +1·abcadacab
- {2,9} {4,7}: +1·abacbacab -1·abacdacab
- {2,9} {4,8}: -1·abcabacab +1·abcadacab
- {2,9} {3,6}: +1·abacbacab -1·abacdacab
- {2,9} {3,6,8}: +1·abacbacab -1·abacdacab
- {2,9} {3,7}: -1·abcabacab +1·abcadacab
- {2,9} {3,7} {4,6}: -1·abcabacab +1·abcadacab
- {2,9} {3,8}: +1·abacbacab -1·abacdacab
- {2,9} {3,8} {4,7}: +1·abacbacab -1·abacdacab
- {1,3}: +1·abababcac -1·abababcad -1·abababcbc +1·abababcbd +1·ababcadac +1·ababcbcad -1·ababcbdad -1·ababcbdbc +1·ababcbdbd +1·abacbacab -1·abacbdbad +1·abacbdcad -1·abacdacab -1·abacdacad
- {1,3} {7,9}: +1·abababcac -1·abababcbc -1·ababcbdad +1·ababcbdbd
- {1,3} {6,8}: -1·abababcbc +1·abababcbd +1·ababcadac -1·ababcbdbc +1·ababcbdbd +1·abacbacab -1·abacdacab -1·abacdacad
- {1,3} {6,9}: -1·abacbdbad +1·abacbdcad
- {1,3} {5,7}: +1·ababcbcad -1·abacbdbad
- {1,3} {5,8}: +1·abababcac -1·abababcad
- {1,3} {5,9}: +1·ababcadac -1·ababcbdbc +1·abacbacab -1·abacdacad
- {1,3} {5,9} {6,8}: +1·ababcadac -1·ababcbdbc +1·abacbacab -1·abacdacad
- {1,3} {4,6}: +1·abababcac -1·abababcad -1·abababcbc +1·abababcbd +1·ababcbcad -1·ababcbdad -1·ababcbdbc +1·ababcbdbd
- {1,3} {4,6} {7,9}: +1·abababcac -1·abababcbc -1·ababcbdad +1·ababcbdbd
- {1,3} {4,6,8}: -1·abababcbc +1·abababcbd -1·ababcbdbc +1·ababcbdbd
- {1,3} {4,7}: +1·abacbacab +1·abacbdcad -1·abacdacab -1·abacdacad
- {1,3} {4,8}: -1·abababcbc +1·abababcbd -1·ababcbdbc +1·ababcbdbd
- {1,3,5}: +1·abababcac -1·abababcad -1·abababcbc +1·abababcbd
- {1,3,5} {7,9}: +1·abababcac -1·abababcbc
- {1,3,5} {6,8}: -1·abababcbc +1·abababcbd
- {1,3,5,8}: +1·abababcac -1·abababcad
- {1,3,6}: +1·ababcadac +1·abacbacab -1·abacdacab -1·abacdacad
- {1,3,6,8}: +1·ababcadac +1·abacbacab -1·abacdacab -1·abacdacad
- {1,3,8}: +1·abababcac -1·abababcad +1·ababcadac +1·ababcbcad -1·ababcbdad +1·abacbacab -1·abacbdbad +1·abacbdcad -1·abacdacab -1·abacdacad
- {1,3,8} {5,7}: +1·ababcbcad -1·abacbdbad
- {1,3,8} {4,6}: +1·abababcac -1·abababcad +1·ababcbcad -1·ababcbdad
- {1,3,8} {4,7}: +1·abacbacab +1·abacbdcad -1·abacdacab -1·abacdacad
- {1,4}: -1·abcabacab -1·abcabacad -1·abcacacad +2·abcacadac +1·abcadacab -1·abcadacad +1·abcadadac
- {1,4} {6,8}: -1·abcabacab -1·abcabacad -1·abcacacad +2·abcacadac +1·abcadacab -1·abcadacad +1·abcadadac
- {1,4} {5,7}: -1·abcacacad +1·abcadadac
- {1,4} {5,9}: -1·abcabacab +2·abcacadac -1·abcadacad
- {1,4} {5,9} {6,8}: -1·abcabacab +2·abcacadac -1·abcadacad
- {1,4,6}: -1·abcabacab -1·abcabacad -1·abcacacad +2·abcacadac +1·abcadacab -1·abcadacad +1·abcadadac
- {1,4,6,8}: -1·abcabacab -1·abcabacad -1·abcacacad +2·abcacadac +1·abcadacab -1·abcadacad +1·abcadadac
- {1,4,8}: -1·abcabacab -1·abcabacad -1·abcacacad +2·abcacadac +1·abcadacab -1·abcadacad +1·abcadadac
- {1,4,8} {5,7}: -1·abcacacad +1·abcadadac
- {1,5}: +1·abababcac -1·abababcad -1·abababcbc +1·abababcbd
- {1,5} {7,9}: +1·abababcac -1·abababcbc
- {1,5} {6,8}: -1·abababcbc +1·abababcbd
- {1,5} {2,4}: +1·abababcac -1·abababcad -1·abababcbc +1·abababcbd
- {1,5} {2,4} {7,9}: +1·abababcac -1·abababcbc
- {1,5} {2,4} {6,8}: -1·abababcbc +1·abababcbd
- {1,5,8}: +1·abababcac -1·abababcad
- {1,5,8} {2,4}: +1·abababcac -1·abababcad
- {1,6}: +1·ababcadac +1·abacbacab -1·abacdacab -1·abacdacad -1·abcabacab -1·abcabacad -1·abcacacad +2·abcacadac +1·abcadacab -1·abcadacad +1·abcadadac -1·abcbcadac +1·abcdbabac
- {1,6} {3,5}: -1·abcacacad +2·abcacadac -1·abcbcadac
- {1,6} {2,4}: +1·ababcadac -1·abcbcadac
- {1,6} {2,5}: +1·abacbacab -1·abcabacab -1·abcabacad +1·abcdbabac
- {1,6,8}: +1·ababcadac +1·abacbacab -1·abacdacab -1·abacdacad -1·abcabacab -1·abcabacad -1·abcacacad +2·abcacadac +1·abcadacab -1·abcadacad +1·abcadadac -1·abcbcadac +1·abcdbabac
- {1,6,8} {3,5}: -1·abcacacad +2·abcacadac -1·abcbcadac
- {1,6,8} {2,4}: +1·ababcadac -1·abcbcadac
- {1,6,8} {2,5}: +1·abacbacab -1·abcabacab -1·abcabacad +1·abcdbabac
- {1,8}: +1·abababcac -1·abababcad +1·ababcadac +1·ababcbcad -1·ababcbdad +1·abacbacab -1·abacbdbad +1·abacbdcad -1·abacdacab -1·abacdacad -1·abcabacab -1·abcabacad -1·abcacacad +2·abcacadac +1·abcadacab -1·abcadacad +1·abcadadac -1·abcbcadac +1·abcbcbcac -1·abcbcbdac +2·abcbdbcac -2·abcbdbdac +1·abcdbabac
- {1,8} {5,7}: +1·ababcbcad -1·abacbdbad -1·abcacacad +1·abcadadac +1·abcbcbcac -2·abcbdbdac +1·abcdbabac
- {1,8} {4,6}: +1·abababcac -1·abababcad +1·ababcbcad -1·ababcbdad -1·abcabacab -1·abcabacad -1·abcacacad +2·abcacadac +1·abcadacab -1·abcadacad +1·abcadadac +1·abcbcbcac -1·abcbcbdac +2·abcbdbcac -2·abcbdbdac
- {1,8} {4,7}: +1·abacbacab +1·abacbdcad -1·abacdacab -1·abacdacad
- {1,8} {3,5}: +1·abababcac -1·abababcad -1·abcacacad +2·abcacadac -1·abcbcadac +1·abcbcbcac -1·abcbcbdac
- {1,8} {3,5,7}: -1·abcacacad +1·abcbcbcac
- {1,8} {3,6}: +1·ababcadac +1·abacbacab -1·abacdacab -1·abacdacad
- {1,8} {3,7}: -1·abcabacab -1·abcabacad -1·abcacacad +1·abcadacab -1·abcadacad +1·abcbcbcac +2·abcbdbcac
- {1,8} {3,7} {4,6}: -1·abcabacab -1·abcabacad -1·abcacacad +1·abcadacab -1·abcadacad +1·abcbcbcac +2·abcbdbcac
- {1,8} {2,4}: +1·abababcac -1·abababcad +1·ababcadac +1·ababcbcad -1·ababcbdad -1·abcbcadac +1·abcbcbcac -1·abcbcbdac +2·abcbdbcac -2·abcbdbdac
- {1,8} {2,4} {5,7}: +1·ababcbcad +1·abcbcbcac -2·abcbdbdac
- {1,8} {2,4,6}: +1·abababcac -1·abababcad +1·ababcbcad -1·ababcbdad +1·abcbcbcac -1·abcbcbdac +2·abcbdbcac -2·abcbdbdac
- {1,8} {2,5}: +1·abacbacab -1·abacbdbad +1·abacbdcad -1·abcabacab -1·abcabacad +1·abcdbabac
- {1,8} {2,5,7}: -1·abacbdbad +1·abcdbabac
- {1,8} {2,6}: +1·abababcac -1·abababcad +1·ababcbcad -1·ababcbdad +1·abcbcbcac -1·abcbcbdac +2·abcbdbcac -2·abcbdbdac
- {1,8} {2,6} {3,5}: +1·abababcac -1·abababcad +1·abcbcbcac -1·abcbcbdac
- {1,8} {2,7}: -1·abacbdbad +1·abcdbabac

The reducer allows 27 ring colourings. Of these, 24 extend into the configuration: abababcbc, abababcdc, ababcbcac, ababcbcbc, ababcbcdc, ababcbdad, ababcbdcd, abcbabcac, abcbabcbc, abcbabcdc, abcbabdad, abcbabdbd, abcbabdcd, abcbcbcbc, abcbcbcdc, abcbcbdad, abcbcbdbd, abcbcbdcd, abcbdbcac, abcbdbcbc, abcbdbcdc, abcbdbdad, abcbdbdbd, abcbdbdcd. The other 3 all have a positive entry: abababcac, ababcbdbd, abcbcbcac.

## Configuration 77 (ring size 10): merge ring vertices 1~3~5 6~10 7~9

12 non-zero entries, largest 1; 44 extension witnesses; 176 non-empty sums with 620 terms.

Positive entries: abacabadab, abacacdadc, abacdbdadc, abacdcadab, abcbabacab, abcbadcacd

Negative entries (each must extend into the configuration): abababacab, ababacdadc, abacdbadac, abacdcdadb, abcdabcacb, abcdadacad

Extensions (colours of vertices 11 to 18): ababababab by acdcdbcd; abababacab by abcdcdbc; abababcacb by abdcdcbd; abababcbcb by abdcdcad; abababcdcb by abdcdcad; ababacabac by acdcbdcb; ababacacac by abdcdcbd; ababacadac by abdcdcbd; ababacbabc by acdcdbcd; ababacbcbc by abdcdcad; ababacbdbc by abdcdcad; ababacdadc by acdcbdcb; ababacdbdc by acdcbdab; ababacdcdc by acdcbdab; abacababab by acdbdbcd; abacabacab by abcbcdbc; abacabadab by abcbcdbc; abacabcacb by abcbdcbd; abacabcbcb by abcbdcad; abacabcdcb by abcbdcad; abacabdadb by abcbcdbc; abacabdbdb by abcbcdac; abacabdcdb by abcbcdac; abacacabac by acdbdbcd; abacacacac by abcbdcbd; abacacadac by abcbdcbd; abacacbabc by acdbdbcd; abacacbcbc by abcbdcad; abacacbdbc by abcbdcad; abacacdbdc by adcdbcab; abacacdcdc by adcdbcab; abacadabad by adcbcbdc; abacadacad by abcbcdbc; abacadadad by abcbcdbc; abacadbabd by adcbcbdc; abacadbcbd by abcbcdac; abacadbdbd by abcbcdac; abacadcacd by adcdbcdb; abacadcbcd by adcdbcab; abacadcdcd by adcdbcab; abacdbadac by dbcbcabd; abacdcdadb by cbdbadbc; abcdabcacb by abdbdcbd; abcdadacad by abdbcdbc.

Sums (blocks of the partition: colourings with their entries; partitions not listed have none):

- nothing merged: -1·abababacab -1·ababacdadc +1·abacabadab +1·abacacdadc -1·abacdbadac +1·abacdbdadc +1·abacdcadab -1·abacdcdadb +1·abcbabacab +1·abcbadcacd -1·abcdabcacb -1·abcdadacad
- {7,9}: -1·abababacab -1·ababacdadc +1·abacabadab +1·abacacdadc -1·abacdbadac +1·abacdbdadc +1·abacdcadab -1·abacdcdadb +1·abcbabacab +1·abcbadcacd -1·abcdabcacb -1·abcdadacad
- {6,10}: -1·abababacab -1·ababacdadc +1·abacabadab +1·abacacdadc +1·abcbabacab +1·abcbadcacd -1·abcdabcacb -1·abcdadacad
- {6,10} {7,9}: -1·abababacab -1·ababacdadc +1·abacabadab +1·abacacdadc +1·abcbabacab +1·abcbadcacd -1·abcdabcacb -1·abcdadacad
- {5,7}: -1·abababacab +1·abacabadab +1·abacdbdadc -1·abacdcdadb +1·abcbabacab -1·abcdadacad
- {5,7,9}: -1·abababacab +1·abacabadab +1·abacdbdadc -1·abacdcdadb +1·abcbabacab -1·abcdadacad
- {5,8}: -1·ababacdadc +1·abacacdadc -1·abacdbadac +1·abacdcadab +1·abcbadcacd -1·abcdabcacb
- {5,9}: -1·abababacab +1·abacabadab +1·abacdbdadc -1·abacdcdadb +1·abcbabacab -1·abcdadacad
- {4,6}: -1·abababacab +1·abacacdadc +1·abacdcadab -1·abacdcdadb +1·abcbabacab -1·abcdadacad
- {4,6} {7,9}: -1·abababacab +1·abacacdadc +1·abacdcadab -1·abacdcdadb +1·abcbabacab -1·abcdadacad
- {4,6,10}: -1·abababacab +1·abacacdadc +1·abcbabacab -1·abcdadacad
- {4,6,10} {7,9}: -1·abababacab +1·abacacdadc +1·abcbabacab -1·abcdadacad
- {4,10}: -1·abababacab +1·abacacdadc -1·abacdbadac +1·abacdbdadc +1·abcbabacab -1·abcdadacad
- {4,10} {7,9}: -1·abababacab +1·abacacdadc -1·abacdbadac +1·abacdbdadc +1·abcbabacab -1·abcdadacad
- {4,10} {5,7}: -1·abababacab +1·abacdbdadc +1·abcbabacab -1·abcdadacad
- {4,10} {5,7,9}: -1·abababacab +1·abacdbdadc +1·abcbabacab -1·abcdadacad
- {4,10} {5,8}: +1·abacacdadc -1·abacdbadac
- {4,10} {5,9}: -1·abababacab +1·abacdbdadc +1·abcbabacab -1·abcdadacad
- {3,5}: -1·abababacab -1·ababacdadc +1·abacabadab +1·abacacdadc
- {3,5} {7,9}: -1·abababacab -1·ababacdadc +1·abacabadab +1·abacacdadc
- {3,5} {6,10}: -1·abababacab -1·ababacdadc +1·abacabadab +1·abacacdadc
- {3,5} {6,10} {7,9}: -1·abababacab -1·ababacdadc +1·abacabadab +1·abacacdadc
- {3,5,7}: -1·abababacab +1·abacabadab
- {3,5,7,9}: -1·abababacab +1·abacabadab
- {3,5,8}: -1·ababacdadc +1·abacacdadc
- {3,5,9}: -1·abababacab +1·abacabadab
- {3,7}: -1·abababacab +1·abacabadab -1·abacdbadac +1·abacdcadab +1·abcbadcacd -1·abcdabcacb
- {3,7} {4,6}: -1·abababacab +1·abacdcadab
- {3,7,9}: -1·abababacab +1·abacabadab -1·abacdbadac +1·abacdcadab +1·abcbadcacd -1·abcdabcacb
- {3,7,9} {4,6}: -1·abababacab +1·abacdcadab
- {3,8}: -1·ababacdadc +1·abacacdadc +1·abacdbdadc -1·abacdcdadb +1·abcbabacab -1·abcdadacad
- {3,8} {5,7}: +1·abacdbdadc -1·abacdcdadb +1·abcbabacab -1·abcdadacad
- {3,8} {4,6}: +1·abacacdadc -1·abacdcdadb +1·abcbabacab -1·abcdadacad
- {3,9}: -1·abababacab +1·abacabadab -1·abacdbadac +1·abacdcadab +1·abcbadcacd -1·abcdabcacb
- {3,9} {5,7}: -1·abababacab +1·abacabadab
- {3,9} {5,8}: -1·abacdbadac +1·abacdcadab +1·abcbadcacd -1·abcdabcacb
- {3,9} {4,6}: -1·abababacab +1·abacdcadab
- {2,4}: -1·abababacab -1·ababacdadc +1·abcbabacab +1·abcbadcacd
- {2,4} {7,9}: -1·abababacab -1·ababacdadc +1·abcbabacab +1·abcbadcacd
- {2,4} {6,10}: -1·abababacab -1·ababacdadc +1·abcbabacab +1·abcbadcacd
- {2,4} {6,10} {7,9}: -1·abababacab -1·ababacdadc +1·abcbabacab +1·abcbadcacd
- {2,4} {5,7}: -1·abababacab +1·abcbabacab
- {2,4} {5,7,9}: -1·abababacab +1·abcbabacab
- {2,4} {5,8}: -1·ababacdadc +1·abcbadcacd
- {2,4} {5,9}: -1·abababacab +1·abcbabacab
- {2,4,6}: -1·abababacab +1·abcbabacab
- {2,4,6} {7,9}: -1·abababacab +1·abcbabacab
- {2,4,6,10}: -1·abababacab +1·abcbabacab
- {2,4,6,10} {7,9}: -1·abababacab +1·abcbabacab
- {2,4,10}: -1·abababacab +1·abcbabacab
- {2,4,10} {7,9}: -1·abababacab +1·abcbabacab
- {2,4,10} {5,7}: -1·abababacab +1·abcbabacab
- {2,4,10} {5,7,9}: -1·abababacab +1·abcbabacab
- {2,4,10} {5,9}: -1·abababacab +1·abcbabacab
- {2,6}: -1·abababacab +1·abacabadab -1·abacdbadac +1·abacdbdadc +1·abcbabacab -1·abcdabcacb
- {2,6} {7,9}: -1·abababacab +1·abacabadab -1·abacdbadac +1·abacdbdadc +1·abcbabacab -1·abcdabcacb
- {2,6} {3,5}: -1·abababacab +1·abacabadab
- {2,6} {3,5} {7,9}: -1·abababacab +1·abacabadab
- {2,6,10}: -1·abababacab +1·abacabadab +1·abcbabacab -1·abcdabcacb
- {2,6,10} {7,9}: -1·abababacab +1·abacabadab +1·abcbabacab -1·abcdabcacb
- {2,6,10} {3,5}: -1·abababacab +1·abacabadab
- {2,6,10} {3,5} {7,9}: -1·abababacab +1·abacabadab
- {2,10}: -1·abababacab +1·abacabadab +1·abacdcadab -1·abacdcdadb +1·abcbabacab -1·abcdabcacb
- {2,10} {7,9}: -1·abababacab +1·abacabadab +1·abacdcadab -1·abacdcdadb +1·abcbabacab -1·abcdabcacb
- {2,10} {5,7}: -1·abababacab +1·abacabadab -1·abacdcdadb +1·abcbabacab
- {2,10} {5,7,9}: -1·abababacab +1·abacabadab -1·abacdcdadb +1·abcbabacab
- {2,10} {5,8}: +1·abacdcadab -1·abcdabcacb
- {2,10} {5,9}: -1·abababacab +1·abacabadab -1·abacdcdadb +1·abcbabacab
- {2,10} {4,6}: -1·abababacab +1·abacdcadab -1·abacdcdadb +1·abcbabacab
- {2,10} {4,6} {7,9}: -1·abababacab +1·abacdcadab -1·abacdcdadb +1·abcbabacab
- {2,10} {3,5}: -1·abababacab +1·abacabadab
- {2,10} {3,5} {7,9}: -1·abababacab +1·abacabadab
- {2,10} {3,5,7}: -1·abababacab +1·abacabadab
- {2,10} {3,5,7,9}: -1·abababacab +1·abacabadab
- {2,10} {3,5,9}: -1·abababacab +1·abacabadab
- {2,10} {3,7}: -1·abababacab +1·abacabadab +1·abacdcadab -1·abcdabcacb
- {2,10} {3,7} {4,6}: -1·abababacab +1·abacdcadab
- {2,10} {3,7,9}: -1·abababacab +1·abacabadab +1·abacdcadab -1·abcdabcacb
- {2,10} {3,7,9} {4,6}: -1·abababacab +1·abacdcadab
- {2,10} {3,8}: -1·abacdcdadb +1·abcbabacab
- {2,10} {3,8} {5,7}: -1·abacdcdadb +1·abcbabacab
- {2,10} {3,8} {4,6}: -1·abacdcdadb +1·abcbabacab
- {2,10} {3,9}: -1·abababacab +1·abacabadab +1·abacdcadab -1·abcdabcacb
- {2,10} {3,9} {5,7}: -1·abababacab +1·abacabadab
- {2,10} {3,9} {5,8}: +1·abacdcadab -1·abcdabcacb
- {2,10} {3,9} {4,6}: -1·abababacab +1·abacdcadab
- {1,3}: -1·abababacab -1·ababacdadc +1·abacabadab +1·abacacdadc -1·abacdbadac +1·abacdbdadc +1·abacdcadab -1·abacdcdadb
- {1,3} {7,9}: -1·abababacab -1·ababacdadc +1·abacabadab +1·abacacdadc -1·abacdbadac +1·abacdbdadc +1·abacdcadab -1·abacdcdadb
- {1,3} {6,10}: -1·abababacab -1·ababacdadc +1·abacabadab +1·abacacdadc
- {1,3} {6,10} {7,9}: -1·abababacab -1·ababacdadc +1·abacabadab +1·abacacdadc
- {1,3} {5,7}: -1·abababacab +1·abacabadab +1·abacdbdadc -1·abacdcdadb
- {1,3} {5,7,9}: -1·abababacab +1·abacabadab +1·abacdbdadc -1·abacdcdadb
- {1,3} {5,8}: -1·ababacdadc +1·abacacdadc -1·abacdbadac +1·abacdcadab
- {1,3} {5,9}: -1·abababacab +1·abacabadab +1·abacdbdadc -1·abacdcdadb
- {1,3} {4,6}: -1·abababacab +1·abacacdadc +1·abacdcadab -1·abacdcdadb
- {1,3} {4,6} {7,9}: -1·abababacab +1·abacacdadc +1·abacdcadab -1·abacdcdadb
- {1,3} {4,6,10}: -1·abababacab +1·abacacdadc
- {1,3} {4,6,10} {7,9}: -1·abababacab +1·abacacdadc
- {1,3} {4,10}: -1·abababacab +1·abacacdadc -1·abacdbadac +1·abacdbdadc
- {1,3} {4,10} {7,9}: -1·abababacab +1·abacacdadc -1·abacdbadac +1·abacdbdadc
- {1,3} {4,10} {5,7}: -1·abababacab +1·abacdbdadc
- {1,3} {4,10} {5,7,9}: -1·abababacab +1·abacdbdadc
- {1,3} {4,10} {5,8}: +1·abacacdadc -1·abacdbadac
- {1,3} {4,10} {5,9}: -1·abababacab +1·abacdbdadc
- {1,3,5}: -1·abababacab -1·ababacdadc +1·abacabadab +1·abacacdadc
- {1,3,5} {7,9}: -1·abababacab -1·ababacdadc +1·abacabadab +1·abacacdadc
- {1,3,5} {6,10}: -1·abababacab -1·ababacdadc +1·abacabadab +1·abacacdadc
- {1,3,5} {6,10} {7,9}: -1·abababacab -1·ababacdadc +1·abacabadab +1·abacacdadc
- {1,3,5,7}: -1·abababacab +1·abacabadab
- {1,3,5,7,9}: -1·abababacab +1·abacabadab
- {1,3,5,8}: -1·ababacdadc +1·abacacdadc
- {1,3,5,9}: -1·abababacab +1·abacabadab
- {1,3,7}: -1·abababacab +1·abacabadab -1·abacdbadac +1·abacdcadab
- {1,3,7} {4,6}: -1·abababacab +1·abacdcadab
- {1,3,7,9}: -1·abababacab +1·abacabadab -1·abacdbadac +1·abacdcadab
- {1,3,7,9} {4,6}: -1·abababacab +1·abacdcadab
- {1,3,8}: -1·ababacdadc +1·abacacdadc +1·abacdbdadc -1·abacdcdadb
- {1,3,8} {5,7}: +1·abacdbdadc -1·abacdcdadb
- {1,3,8} {4,6}: +1·abacacdadc -1·abacdcdadb
- {1,3,9}: -1·abababacab +1·abacabadab -1·abacdbadac +1·abacdcadab
- {1,3,9} {5,7}: -1·abababacab +1·abacabadab
- {1,3,9} {5,8}: -1·abacdbadac +1·abacdcadab
- {1,3,9} {4,6}: -1·abababacab +1·abacdcadab
- {1,5}: -1·abababacab -1·ababacdadc +1·abacabadab +1·abacacdadc +1·abcbabacab +1·abcbadcacd -1·abcdabcacb -1·abcdadacad
- {1,5} {7,9}: -1·abababacab -1·ababacdadc +1·abacabadab +1·abacacdadc +1·abcbabacab +1·abcbadcacd -1·abcdabcacb -1·abcdadacad
- {1,5} {6,10}: -1·abababacab -1·ababacdadc +1·abacabadab +1·abacacdadc +1·abcbabacab +1·abcbadcacd -1·abcdabcacb -1·abcdadacad
- {1,5} {6,10} {7,9}: -1·abababacab -1·ababacdadc +1·abacabadab +1·abacacdadc +1·abcbabacab +1·abcbadcacd -1·abcdabcacb -1·abcdadacad
- {1,5} {2,4}: -1·abababacab -1·ababacdadc +1·abcbabacab +1·abcbadcacd
- {1,5} {2,4} {7,9}: -1·abababacab -1·ababacdadc +1·abcbabacab +1·abcbadcacd
- {1,5} {2,4} {6,10}: -1·abababacab -1·ababacdadc +1·abcbabacab +1·abcbadcacd
- {1,5} {2,4} {6,10} {7,9}: -1·abababacab -1·ababacdadc +1·abcbabacab +1·abcbadcacd
- {1,5,7}: -1·abababacab +1·abacabadab +1·abcbabacab -1·abcdadacad
- {1,5,7} {2,4}: -1·abababacab +1·abcbabacab
- {1,5,7,9}: -1·abababacab +1·abacabadab +1·abcbabacab -1·abcdadacad
- {1,5,7,9} {2,4}: -1·abababacab +1·abcbabacab
- {1,5,8}: -1·ababacdadc +1·abacacdadc +1·abcbadcacd -1·abcdabcacb
- {1,5,8} {2,4}: -1·ababacdadc +1·abcbadcacd
- {1,5,9}: -1·abababacab +1·abacabadab +1·abcbabacab -1·abcdadacad
- {1,5,9} {2,4}: -1·abababacab +1·abcbabacab
- {1,7}: -1·abababacab +1·abacabadab -1·abacdbadac +1·abacdcadab +1·abcbabacab -1·abcdadacad
- {1,7} {4,6}: -1·abababacab +1·abacdcadab +1·abcbabacab -1·abcdadacad
- {1,7} {3,5}: -1·abababacab +1·abacabadab
- {1,7} {2,4}: -1·abababacab +1·abcbabacab
- {1,7} {2,4,6}: -1·abababacab +1·abcbabacab
- {1,7} {2,6}: -1·abababacab +1·abacabadab -1·abacdbadac +1·abcbabacab
- {1,7} {2,6} {3,5}: -1·abababacab +1·abacabadab
- {1,7,9}: -1·abababacab +1·abacabadab -1·abacdbadac +1·abacdcadab +1·abcbabacab -1·abcdadacad
- {1,7,9} {4,6}: -1·abababacab +1·abacdcadab +1·abcbabacab -1·abcdadacad
- {1,7,9} {3,5}: -1·abababacab +1·abacabadab
- {1,7,9} {2,4}: -1·abababacab +1·abcbabacab
- {1,7,9} {2,4,6}: -1·abababacab +1·abcbabacab
- {1,7,9} {2,6}: -1·abababacab +1·abacabadab -1·abacdbadac +1·abcbabacab
- {1,7,9} {2,6} {3,5}: -1·abababacab +1·abacabadab
- {1,8}: -1·ababacdadc +1·abacacdadc +1·abacdbdadc -1·abacdcdadb +1·abcbadcacd -1·abcdabcacb
- {1,8} {5,7}: +1·abacdbdadc -1·abacdcdadb
- {1,8} {4,6}: +1·abacacdadc -1·abacdcdadb
- {1,8} {3,5}: -1·ababacdadc +1·abacacdadc
- {1,8} {3,7}: +1·abcbadcacd -1·abcdabcacb
- {1,8} {2,4}: -1·ababacdadc +1·abcbadcacd
- {1,8} {2,6}: +1·abacdbdadc -1·abcdabcacb
- {1,9}: -1·abababacab +1·abacabadab -1·abacdbadac +1·abacdcadab +1·abcbabacab -1·abcdadacad
- {1,9} {5,7}: -1·abababacab +1·abacabadab +1·abcbabacab -1·abcdadacad
- {1,9} {5,8}: -1·abacdbadac +1·abacdcadab
- {1,9} {4,6}: -1·abababacab +1·abacdcadab +1·abcbabacab -1·abcdadacad
- {1,9} {3,5}: -1·abababacab +1·abacabadab
- {1,9} {3,5,7}: -1·abababacab +1·abacabadab
- {1,9} {3,7}: -1·abababacab +1·abacabadab -1·abacdbadac +1·abacdcadab
- {1,9} {3,7} {4,6}: -1·abababacab +1·abacdcadab
- {1,9} {3,8}: +1·abcbabacab -1·abcdadacad
- {1,9} {3,8} {5,7}: +1·abcbabacab -1·abcdadacad
- {1,9} {3,8} {4,6}: +1·abcbabacab -1·abcdadacad
- {1,9} {2,4}: -1·abababacab +1·abcbabacab
- {1,9} {2,4} {5,7}: -1·abababacab +1·abcbabacab
- {1,9} {2,4,6}: -1·abababacab +1·abcbabacab
- {1,9} {2,6}: -1·abababacab +1·abacabadab -1·abacdbadac +1·abcbabacab
- {1,9} {2,6} {3,5}: -1·abababacab +1·abacabadab

The reducer allows 41 ring colourings. Of these, 40 extend into the configuration: ababababab, abababacab, abababcacb, abababcbcb, abababcdcb, ababacabac, ababacacac, ababacadac, ababacbabc, ababacbcbc, ababacbdbc, ababacdadc, ababacdbdc, ababacdcdc, abacababab, abacabacab, abacabadab, abacabcacb, abacabcbcb, abacabcdcb, abacabdadb, abacabdbdb, abacabdcdb, abacacabac, abacacacac, abacacadac, abacacbabc, abacacbcbc, abacacbdbc, abacacdbdc, abacacdcdc, abacadabad, abacadacad, abacadadad, abacadbabd, abacadbcbd, abacadbdbd, abacadcacd, abacadcbcd, abacadcdcd. The other 1 all have a positive entry: abacacdadc.

## Configuration 82 (ring size 11): merge ring vertices 2~4~6~8 9~11

58 non-zero entries, largest 1; 96 extension witnesses; 662 non-empty sums with 6042 terms.

Positive entries: abababcacad, abababcbcbc, abababcbdac, ababcacacad, ababcadacad, ababcbcbdad, ababcbcbdbc, ababcbdbdad, ababcbdbdbc, abcacabadac, abcacacacad, abcadabadac, abcadadacad, abcbcacadac, abcbcbabcac, abcbcbabcbd, abcbcbcacad, abcbcbcbcbc, abcbcbcbdac, abcbcbdadac, abcbcbdbcad, abcbcbdbdbd, abcbdacacad, abcbdbabcac, abcbdbabcbd, abcbdbcbcbc, abcbdbcbdac, abcbdbdbcbc, abcbdbdbdac

Negative entries (each must extend into the configuration): abababcadac, abababcbcac, abababcbcbd, ababcacadac, ababcadadac, ababcbcbcad, ababcbcbdbd, ababcbdbcad, ababcbdbdbd, abcacabacad, abcacacadac, abcadabacad, abcadadadac, abcbcacacad, abcbcbabcbc, abcbcbabdac, abcbcbcadac, abcbcbcbcac, abcbcbcbcbd, abcbcbdacad, abcbcbdbdad, abcbcbdbdbc, abcbdacadac, abcbdbabcbc, abcbdbabdac, abcbdbcbcac, abcbdbcbcbd, abcbdbdbcac, abcbdbdbcbd

The reducer allows 81 ring colourings. Of these, 76 extend into the configuration: ababababcac, ababababcbc, ababababcdc, abababcbcac, abababcbcdc, abababcbdad, abababcbdbd, abababcbdcd, ababcbabcac, ababcbabcbc, ababcbabcdc, ababcbabdad, ababcbabdbd, ababcbabdcd, ababcbcbcac, ababcbcbcbc, ababcbcbcdc, ababcbcbdad, ababcbcbdbd, ababcbcbdcd, ababcbdbcac, ababcbdbcbc, ababcbdbcdc, ababcbdbdbd, ababcbdbdcd, abcbababcac, abcbababcbc, abcbababcdc, abcbababdad, abcbababdbd, abcbababdcd, abcbabcbcac, abcbabcbcbc, abcbabcbcdc, abcbabcbdad, abcbabcbdbd, abcbabcbdcd, abcbabdbcac, abcbabdbcbc, abcbabdbcdc, abcbabdbdad, abcbabdbdbd, abcbabdbdcd, abcbcbabcac, abcbcbabcbc, abcbcbabcdc, abcbcbabdad, abcbcbabdbd, abcbcbabdcd, abcbcbcbcac, abcbcbcbcdc, abcbcbcbdad, abcbcbcbdbd, abcbcbcbdcd, abcbcbdbcac, abcbcbdbcbc, abcbcbdbcdc, abcbcbdbdad, abcbcbdbdbd, abcbcbdbdcd, abcbdbabcbc, abcbdbabcdc, abcbdbabdad, abcbdbabdbd, abcbdbabdcd, abcbdbcbcac, abcbdbcbcbc, abcbdbcbcdc, abcbdbcbdad, abcbdbcbdbd, abcbdbcbdcd, abcbdbdbcac, abcbdbdbcdc, abcbdbdbdad, abcbdbdbdbd, abcbdbdbdcd. The other 5 all have a positive entry: abababcbcbc, ababcbdbdad, abcbcbcbcbc, abcbdbabcac, abcbdbdbcbc.

## Configuration 105 (ring size 11): merge ring vertices 1~3~5~7 9~11

78 non-zero entries, largest 1; 110 extension witnesses; 908 non-empty sums with 6492 terms.

Positive entries: abababacbab, abababacdcb, abababcabcd, ababacabdbd, ababacadbdc, ababacadcac, ababacbacbc, ababacdacdb, ababcacbdcd, abacabadbab, abacabadcdb, abacacabdcd, abacacacbab, abacacacdcb, abacacadabd, abacacbcabd, abacacbdbac, abacacdacdb, abacadabcdc, abacadacabc, abacadacbad, abacbabacdc, abacbabcabd, abacbabcbac, abacbcdacdc, abacbdbdabc, abacbdbdbac, abacdadacbc, abacdadcadb, abacdadcdac, abacdbdabdc, abacdcbacbc, abcacacabcd, abcacacdbcb, abcbcacbcad, abcbcacdacd, abcbcbcabcd, abcdacabcad, abcdcacdbcb

Negative entries (each must extend into the configuration): abababacbad, abababacbcb, abababcadcb, ababacabcac, ababacabcbd, ababacadcdc, ababacbadbd, ababacdabdc, ababcbcabcd, abacabacbad, abacabadbdb, abacabdacdb, abacacacbcb, abacacadabc, abacacadbab, abacacadbcd, abacadacbab, abacadacbdc, abacadadabc, abacadbcabd, abacadbdbac, abacbabcadc, abacbabdbac, abacbadacdc, abacbcbacbc, abacbcbcabd, abacbcbcbad, abacdabacbc, abacdadbcdc, abacdadbdac, abacdadcabc, abacdcdacdc, abcacacadcb, abcacacbdcd, abcbcacbdcd, abcbcacdacb, abcbcacdcad, abcdacadcab, abcdcdcadcb

The reducer allows 81 ring colourings. Of these, 78 extend into the configuration: ababababcac, ababababcbc, ababababcdc, abababacbcb, abababacbdb, abababacdad, abababacdbd, abababacdcd, ababacabcac, ababacabcbc, ababacabcdc, ababacabdad, ababacabdbd, ababacabdcd, ababacacbab, ababacacbcb, ababacacbdb, ababacacdad, ababacacdbd, ababacacdcd, ababacadbab, ababacadbcb, ababacadbdb, ababacadcbc, ababacadcdc, abacababcac, abacababcbc, abacababcdc, abacababdad, abacababdbd, abacababdcd, abacabacbab, abacabacbcb, abacabacbdb, abacabacdad, abacabacdbd, abacabacdcd, abacabadbab, abacabadbcb, abacabadbdb, abacabadcac, abacabadcbc, abacabadcdc, abacacabcac, abacacabcbc, abacacabcdc, abacacabdad, abacacabdbd, abacacabdcd, abacacacbcb, abacacacbdb, abacacacdad, abacacacdbd, abacacacdcd, abacacadbab, abacacadbcb, abacacadbdb, abacacadcac, abacacadcbc, abacacadcdc, abacadabcac, abacadabcbc, abacadabcdc, abacadabdad, abacadabdbd, abacadabdcd, abacadacbab, abacadacbcb, abacadacbdb, abacadacdad, abacadacdbd, abacadacdcd, abacadadbab, abacadadbcb, abacadadbdb, abacadadcac, abacadadcbc, abacadadcdc. The other 3 all have a positive entry: abababacbab, ababacadcac, abacacacbab.

## Configuration 324 (ring size 9): contract [(3, 11), (5, 11)]

254 non-zero entries, largest 12; 161 extension witnesses; 230 non-empty sums with 5239 terms.

Positive entries: abababcab, 4·abababcac, abababcad, abababcdb, ababacacd, 2·ababacbac, 11·ababacbcd, 2·ababacdad, ababacdbc, ababacdcd, 3·ababcabab, 11·ababcabcd, 5·ababcdacb, 6·ababcdbac, ababcdbcd, 12·ababcdcac, 5·ababcdcad, 3·ababcdcbd, ababcdcdb, 12·abacabcab, 7·abacabcdc, 2·abacabdac, 3·abacacabc, 6·abacacacb, 12·abacacbcd, 9·abacacbdb, 2·abacacdab, 12·abacacdac, abacacdad, 6·abacacdcb, 2·abacadacb, abacadadb, 2·abacadbad, abacadbdb, 12·abacadcac, 2·abacadcdb, 6·abacbacac, 3·abacbacdc, 5·abacbadac, 9·abacbcacb, 3·abacbcdcd, abacbdabc, 3·abacbdadc, 9·abacbdbdc, 2·abacbdcad, 4·abacdabdc, 3·abacdadbd, 3·abacdadcd, abacdbadb, 3·abacdbcbc, 7·abacdbcbd, 6·abacdbcdb, abacdbcdc, 12·abacdbdab, 12·abacdbdad, 2·abacdbdcb, 7·abacdbdcd, 2·abacdcabc, 2·abacdcacb, 8·abacdcbcd, 12·abacdcdbc, 10·abacdcdcd, abcabdabc, abcacabcd, abcacabdb, abcacabdc, 3·abcacacac, abcacadab, abcacadad, abcacadbd, abcacadcd, abcacbadb, 2·abcacbdab, 4·abcacbdbd, abcacdbac, abcacdbad, 3·abcacdbcd, abcacdbdc, abcacdcab, abcacdcad, 7·abcacdcbd, 5·abcacdcdc, 2·abcadacdc, 4·abcadadac, 2·abcadadbd, 4·abcadbcbd, 12·abcadbdad, 3·abcadcdac, 5·abcadcdbd, 2·abcbabdad, 2·abcbacdad, abcbadbad, abcbcabdc, abcbcbadb, abcbcbdab, abcbcbdad, abcbcbdbd, abcbcbdcd, abcbcdadb, abcbcdadc, 3·abcbcdbcd, 8·abcbcdbdb, 3·abcbcdcad, abcbcdcbd, abcbcdcdc, 4·abcbdabdb, 5·abcbdacdb, 12·abcbdadab, 9·abcbdadad, abcbdadbc, 12·abcbdadcd, 3·abcbdbacd, 5·abcbdbcab, 7·abcbdbcad, 4·abcbdbdab, 3·abcbdcdab, 2·abcbdcdac, 3·abcdabcad, 6·abcdabdab, 6·abcdabdac, 2·abcdadbac, 5·abcdbacdb, abcdbadac, 5·abcdbadbd, 4·abcdbcdad, 8·abcdbdbac, 7·abcdbdcad, 12·abcdbdcbd, 4·abcdbdcdc, 4·abcdcabdb, 3·abcdcacad, 6·abcdcadab, 2·abcdcadad, abcdcadbc, 3·abcdcbdcd, 4·abcdcdacb, 6·abcdcdadb, 11·abcdcdbab, 12·abcdcdbdc, 4·abcdcdcad, 11·abcdcdcdb

Negative entries (each must extend into the configuration): ababacacb, 5·ababacbad, 11·ababacbcb, 2·ababacbdc, 6·ababacdab, 4·ababacdac, ababacdcb, 3·ababcabcb, 7·ababcabdc, 3·ababcacab, 6·ababcacdc, 4·ababcbacb, 7·ababcbcab, 8·ababcbcac, ababcbcbc, 7·ababcdacd, 4·ababcdbad, 2·ababcdcab, 6·ababcdcdc, 3·abacabcad, 9·abacabcdb, abacabdab, 11·abacabdad, 12·abacacacd, 5·abacacbac, abacacbad, 6·abacacbcb, 4·abacadbac, 12·abacadbcd, abacadbdc, 12·abacadcab, abacadcad, 9·abacadcdc, 4·abacbcacd, 9·abacbcbcd, 7·abacbcdbc, 9·abacbcdcb, 6·abacbdacd, 8·abacbdcac, abacbdcbc, 2·abacbdcdc, 8·abacdacbd, 2·abacdadac, 9·abacdadad, 3·abacdbcab, abacdbcac, 6·abacdbcad, 10·abacdbdac, 9·abacdbdbd, 2·abacdcadc, 4·abacdcbcb, 6·abacdcbdc, 8·abacdcdbd, 11·abacdcdcb, 2·abcacbdad, 3·abcacbdcd, 2·abcacdadb, 5·abcacdbdb, 3·abcacdcdb, 6·abcadacbd, abcadacdb, 9·abcadadad, 2·abcadadcd, 3·abcadbcab, abcadbcad, 4·abcadbcdb, 11·abcadbdab, 2·abcadbdac, 4·abcadbdbd, 10·abcadbdcd, 2·abcadcdad, 3·abcbcabcd, abcbcabdb, 7·abcbcadab, 9·abcbcadad, 4·abcbcdbdc, 5·abcbcdcab, 2·abcbcdcdb, 2·abcbdabcd, abcbdabdc, 2·abcbdacbd, 5·abcbdacdc, 5·abcbdadac, 4·abcbdadbd, 2·abcbdbcdb, 11·abcbdbdac, 3·abcbdcbad, 5·abcbdcbdc, 9·abcbdcdad, 2·abcdabcab, 4·abcdabdad, 5·abcdadbad, 11·abcdadcab, 11·abcdbacbd, abcdbacdc, 12·abcdbadad, abcdbadcd, 4·abcdbdadc, 8·abcdbdbad, 5·abcdbdcab, 2·abcdcabcd, 2·abcdcabdc, 3·abcdcadbd, 2·abcdcbadb, 7·abcdcbdab, 5·abcdcbdbd, 10·abcdcdadc, 2·abcdcdbac, 8·abcdcdbcd, 11·abcdcdbdb, 10·abcdcdcab, 11·abcdcdcbd, 9·abcdcdcdc

The reducer allows 123 ring colourings. Of these, 94 extend into the configuration: ababacacb, ababacbac, ababacbad, ababacbcb, ababacbcd, ababacbdc, ababacdab, ababacdac, ababacdad, ababacdcb, abacabcab, abacabcac, abacabcad, abacabcdb, abacabdab, abacabdac, abacabdad, abacabdcb, abacacacb, abacacacd, abacacbac, abacacbad, abacacbcb, abacacbcd, abacacbdc, abacacdab, abacacdac, abacacdbc, abacacdcb, abacacdcd, abacadadc, abacadbac, abacadbad, abacadbcd, abacadbdc, abacadcab, abacadcac, abacadcad, abacadcbd, abacadcdb, abacadcdc, abcacbadb, abcacbdab, abcacbdad, abcacbdbd, abcacbdcd, abcacdadb, abcacdadc, abcacdbcd, abcacdbdb, abcacdbdc, abcacdcbd, abcacdcdb, abcacdcdc, abcbcabcd, abcbcabdb, abcbcabdc, abcbcadab, abcbcadad, abcbcadbd, abcbcadcd, abcbcdadb, abcbcdbac, abcbcdbad, abcbcdbcd, abcbcdbdb, abcbcdbdc, abcbcdcab, abcbcdcad, abcbcdcdb, abcdcabcd, abcdcabdb, abcdcabdc, abcdcadab, abcdcadad, abcdcadbd, abcdcadcd, abcdcbadb, abcdcbdab, abcdcbdad, abcdcbdbd, abcdcbdcd, abcdcdadb, abcdcdadc, abcdcdbac, abcdcdbad, abcdcdbcd, abcdcdbdb, abcdcdbdc, abcdcdcab, abcdcdcad, abcdcdcbd, abcdcdcdb, abcdcdcdc. The other 29 all have a positive entry: abababcab, abababcac, abababcad, abababcdb, ababacacd, ababacdbc, ababacdcd, abacacdad, abacadadb, abacadbdb, abcacabcd, abcacabdb, abcacabdc, abcacadab, abcacadad, abcacadbd, abcacadcd, abcacdbac, abcacdbad, abcacdcab, abcacdcad, abcbcbadb, abcbcbdab, abcbcbdad, abcbcbdbd, abcbcbdcd, abcbcdadc, abcbcdcbd, abcbcdcdc.

## Configuration 324 (ring size 9): merge ring vertices 1~3~5 6~9

178 non-zero entries, largest 5; 89 extension witnesses; 225 non-empty sums with 3754 terms.

Positive entries: abababacb, abababcab, abababcdb, ababacabc, ababacadc, ababacbac, ababacbad, 2·ababacbcd, ababacdbc, ababacdcb, 2·ababcacac, ababcacdb, ababcacdc, ababcbdad, 2·ababcdbcd, ababcdbdc, 2·ababcdcac, ababcdcdb, abacabacb, abacabadb, abacabcab, abacabdac, abacacabc, 2·abacacadc, 4·abacacbcd, 3·abacacbdb, 2·abacacdac, 2·abacacdcb, abacadabd, abacadacd, abacadbac, 2·abacadcac, abacadcad, 2·abacadcdb, abacbacac, abacbcacb, abacbdcac, abacbdcdc, abacdadac, 2·abacdbadb, abacdbadc, 2·abacdbcdb, abacdbdab, 2·abacdbdad, abacdbdcd, abacdcabc, abacdcacb, abacdcbcd, 3·abacdcdcd, abcacbdbd, abcacbdcd, abcacdabd, abcacdbcd, abcacdbdc, abcacdcdc, 2·abcadadac, abcadadbd, abcadadcd, 3·abcadbdad, abcbacdab, 2·abcbcabdc, 2·abcbcbdad, abcbcdabd, 2·abcbcdadb, abcbcdbcd, 2·abcbcdcdb, 2·abcbdabdb, abcbdacad, abcbdadad, abcbdadcb, abcbdbcad, abcbdbcdc, abcbdcbac, 2·abcbdcdad, abcdabcad, abcdabdab, 2·abcdadcdb, abcdadcdc, abcdbacdb, abcdbadac, abcdbadbd, abcdbdadc, abcdbdbac, 2·abcdbdcbd, 2·abcdcabdb, abcdcabdc, abcdcadab, 2·abcdcadad, abcdcbcdb, abcdcbdad, abcdcdabd, abcdcdacb, abcdcdbad, 4·abcdcdbdc, 2·abcdcdcad, abcdcdcdb

Negative entries (each must extend into the configuration): 3·ababacacb, 5·ababacbdc, 2·ababacdab, 2·ababacdac, ababcbacb, 2·ababcbcab, ababcbcac, 2·ababcbcdc, 2·ababcdacd, 3·ababcdcdc, 3·abacabcac, abacabcad, 2·abacabcdb, abacabdad, abacabdcb, abacacacb, 4·abacacacd, 3·abacacbdc, 2·abacacdbc, abacacdcd, 2·abacadadc, abacadbad, 2·abacadbcd, abacadcab, abacbcacd, abacbcdcb, abacbdacd, abacbdcbc, 2·abacdacdb, 4·abacdadad, abacdbacb, abacdbcac, 2·abacdbcad, 2·abacdcbcb, abacdcbdc, abacdcdad, 2·abacdcdcb, 2·abcacdbdb, abcacdcdb, abcadacbd, abcadacdb, 2·abcadadad, abcadbadb, 2·abcadbdcd, abcadcdac, 2·abcadcdad, abcbcabcd, abcbcabdb, 2·abcbcadab, abcbcadad, 2·abcbcadbd, 2·abcbcdbac, abcbcdbdb, 2·abcbcdbdc, abcbcdcab, abcbdacdb, abcbdacdc, abcbdadac, abcbdadbd, abcbdbdac, abcbdbdad, abcbdcbad, abcdabcab, abcdabdad, 3·abcdadbdc, abcdadcab, 2·abcdbacbd, 2·abcdbadad, abcdbdbad, abcdbdcab, abcdbdcdc, abcdcabcd, 3·abcdcbadb, abcdcbdab, abcdcbdbd, 3·abcdcdadc, abcdcdbac, 2·abcdcdbcd, abcdcdbdb, abcdcdcab, 3·abcdcdcbd, abcdcdcdc

The reducer allows 27 ring colourings. Of these, 15 extend into the configuration: ababacbac, ababacbdc, ababacdac, abacabcab, abacabcdb, abacabdab, abacabdcb, abacacbac, abacacbdc, abacacdac, abacacdbc, abacadbad, abacadbcd, abacadcad, abacadcbd. The other 12 all have a positive entry: abababacb, abababcab, abababcdb, ababacabc, ababacadc, ababacdbc, abacabacb, abacabadb, abacacabc, abacacadc, abacadabd, abacadacd.
