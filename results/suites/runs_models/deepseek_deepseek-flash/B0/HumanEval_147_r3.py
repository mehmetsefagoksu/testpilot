import pytest
from solution import get_max_triples


def test_n_equals_1():
    # No triples possible
    assert get_max_triples(1) == 0


def test_n_equals_2():
    # No triples possible
    assert get_max_triples(2) == 0


def test_n_equals_3():
    # a = [1, 3, 7], sum = 11, not divisible by 3
    assert get_max_triples(3) == 0


def test_n_equals_4():
    # a = [1, 3, 7, 13]
    # triples: (1,3,7)=11, (1,3,13)=17, (1,7,13)=21 (valid), (3,7,13)=23
    assert get_max_triples(4) == 1


def test_n_equals_5():
    # Example from docstring
    assert get_max_triples(5) == 1


def test_n_equals_6():
    # a = [1, 3, 7, 13, 21, 31]
    # residues mod 3: 1, 0, 1, 1, 0, 1
    # Count valid triples by residue combination:
    # residues: three 1s (indices 0,2,3,5 -> 4 of them), two 0s, zero 2s
    # (1,1,1) sum=3 valid: C(4,3)=4
    # (1,1,0) sum=2 not valid; (1,0,0) sum=1 not valid; (0,0,0) not possible
    assert get_max_triples(6) == 4


def test_n_equals_7():
    # a = [1, 3, 7, 13, 21, 31, 43]
    # residues mod 3: 1,0,1,1,0,1,1 -> five 1s, two 0s
    # (1,1,1): C(5,3)=10
    # (0,0,0): not possible
    # (1,1,0): sum=2 no; (1,0,0): sum=1 no
    assert get_max_triples(7) == 10


def test_n_equals_8():
    # a = [1,3,7,13,21,31,43,57]
    # residues: five 1s, three 0s (57 mod 3 == 0)
    # (1,1,1): C(5,3)=10
    # (0,0,0): C(3,3)=1
    # (1,1,0): sum 2 -> no; (1,0,0): sum 1 -> no
    assert get_max_triples(8) == 11


def test_n_equals_9():
    # a[9] = 81-9+1 = 73, 73 mod 3 == 1
    # Now six 1s, three 0s
    # (1,1,1): C(6,3)=20 ; (0,0,0): C(3,3)=1
    assert get_max_triples(9) == 21


def test_n_equals_10():
    # a[10] = 100-10+1 = 91, 91 mod 3 == 1 -> seven 1s, three 0s
    # (1,1,1): C(7,3)=35 ; (0,0,0): 1 -> 36
    assert get_max_triples(10) == 36


def test_result_non_negative_and_monotonic():
    prev = 0
    for n in range(1, 15):
        cur = get_max_triples(n)
        assert cur >= prev
        prev = cur


def test_type_of_return():
    assert isinstance(get_max_triples(5), int)
    assert isinstance(get_max_triples(1), int)
