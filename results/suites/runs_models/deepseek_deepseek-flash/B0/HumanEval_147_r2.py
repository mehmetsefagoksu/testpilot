from solution import *

def test_n_1():
    # Only one element: [1], no triples possible
    assert get_max_triples(1) == 0

def test_n_2():
    # [1, 3], no triples possible
    assert get_max_triples(2) == 0

def test_n_3():
    # a = [1, 3, 7], triple (1,3,7) sums to 11, not divisible by 3
    assert get_max_triples(3) == 0

def test_n_4():
    # a = [1, 3, 7, 13]
    # Triples:
    # (1,3,7) = 11 -> no
    # (1,3,13) = 17 -> no
    # (1,7,13) = 21 -> yes
    # (3,7,13) = 23 -> no
    assert get_max_triples(4) == 1

def test_n_5():
    assert get_max_triples(5) == 1

def test_n_6():
    # a = [1, 3, 7, 13, 21, 31]
    # Enumerate all valid triples:
    # Values mod 3: [1, 0, 1, 1, 0, 1]
    # Count triples with sum mod 3 == 0:
    # Need (1,1,1) or (0,0,0) or (1,1,? -> 1+1=2 needs 1) -> so (1,1,1) or (0,0,0)
    # 1s: indices 0,2,3,5 -> C(4,3) = 4
    # 0s: indices 1,4 -> C(2,3) = 0
    # Also (0,1,2) patterns but no 2s exist.
    # Total = 4
    assert get_max_triples(6) == 4

def test_n_7():
    # a = [1, 3, 7, 13, 21, 31, 43]
    # mod 3: i^i - i + 1 mod 3
    # i=1:1, i=2:3->0, i=3:7->1, i=4:13->1, i=5:21->0, i=6:31->1, i=7:43->1
    # 1s: 5, 0s: 2, need (1,1,1) or (0,0,0) or (0,1,2)-no 2s
    # C(5,3)=10, C(2,3)=0 -> 10
    assert get_max_triples(7) == 10

def test_n_8():
    # a = [..., 57] for i=8: 64-8+1=57 -> 0 mod 3
    # mods: 1,0,1,1,0,1,1,0 -> five 1s, three 0s
    # C(5,3) + C(3,3) = 10 + 1 = 11
    assert get_max_triples(8) == 11

def test_n_9():
    # i=9: 81-9+1=73 -> 1 mod 3
    # mods: six 1s, three 0s
    # C(6,3) + C(3,3) = 20 + 1 = 21
    assert get_max_triples(9) == 21

def test_returns_int():
    assert isinstance(get_max_triples(5), int)

def test_non_negative():
    for n in range(1, 10):
        assert get_max_triples(n) >= 0
