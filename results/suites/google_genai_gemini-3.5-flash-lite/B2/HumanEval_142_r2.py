from solution import sum_squares

def test_examples():
    assert sum_squares([1, 2, 3]) == 6
    assert sum_squares([]) == 0
    assert sum_squares([-1, -5, 2, -1, -5]) == -126

def test_additional_branches():
    # Test index 12: multiple of both 3 and 4 -> hits i % 3 == 0 first (squared)
    # Let's verify each index of a short list:
    # lst = [1, 2, 3, 4]
    # i=0: 0%3==0 -> 1**2 = 1
    # i=1: 1%3!=0, 1%4!=0 -> 2
    # i=2: 2%3!=0, 2%4!=0 -> 3
    # i=3: 3%3==0 -> 4**2 = 16
    assert sum_squares([1, 2, 3, 4]) == 1 + 2 + 3 + 16

    # i=4: 4%3!=0 and 4%4==0 -> 5**3 = 125
    assert sum_squares([1, 2, 3, 4, 5]) == 1 + 2 + 3 + 16 + 125

    # i=12: 12%3==0 -> 1**2 = 1
    lst_13 = [1]*13
    # indices:
    # 0: 1^2 = 1 (i%3==0)
    # 1: 1 (neither)
    # 2: 1 (neither)
    # 3: 1^2 = 1 (i%3==0)
    # 4: 1^3 = 1 (i%4==0 and i%3!=0)
    # 5: 1 (neither)
    # 6: 1^2 = 1 (i%3==0)
    # 7: 1 (neither)
    # 8: 1 (neither)
    # 9: 1^2 = 1 (i%3==0)
    # 10: 1 (neither)
    # 11: 1 (neither)
    # 12: 1^2 = 1 (i%3==0)
    # sum: 1+1+1+1+1+1+1+1+1+1+1+1+1 = 13 (since all elements are 1)
    assert sum_squares([1]*13) == 13
