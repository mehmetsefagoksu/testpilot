from solution import encode


def test_examples():
    """Test the examples provided in the docstring."""
    assert encode('test') == 'TGST'
    assert encode('This is a message') == 'tHKS KS C MGSSCGG'


def test_empty_string():
    """Test encoding an empty string."""
    assert encode('') == ''


def test_case_swapping():
    """Test that cases are properly swapped for consonants and non-vowels."""
    # lowercase -> uppercase
    assert encode('b') == 'B'
    # uppercase -> lowercase
    assert encode('B') == 'b'
    # Mixed cases
    assert encode('aBcD') == 'CbCd'


def test_vowel_replacement_lowercase():
    """Test that lowercase vowels are replaced by the letter 2 places ahead in the alphabet,
    while also keeping the case swap in mind.
    
    Wait, let's trace the exact implementation order:
    1. message = message.swapcase()
    2. vowels_replace maps 'a' -> 'c', 'e' -> 'g', 'i' -> 'k', 'o' -> 'q', 'u' -> 'w'
       and uppercase vowels to uppercase equivalents.
    3. The list comprehension checks: `if i in vowels` where `vowels = "aeiouAEIOU"`.
    
    Let's trace 'a':
    - swapcase('a') -> 'A'
    - 'A' is in `vowels` (since 'AEIOU' are included).
    - vowels_replace['A'] = chr(ord('A') + 2) = 'C'.
    So 'a' becomes 'C'.
    
    Let's trace 'A':
    - swapcase('A') -> 'a'
    - 'a' is in `vowels` ('aeiou').
    - vowels_replace['a'] = chr(ord('a') + 2) = 'c'.
    So 'A' becomes 'c'.
    """
    # Lowercase vowels become swapped case + 2 places ahead:
    # 'a' (swap -> 'A') -> 'C'
    # 'e' (swap -> 'E') -> 'G'
    # 'i' (swap -> 'I') -> 'K'
    # 'o' (swap -> 'O') -> 'Q'
    # 'u' (swap -> 'U') -> 'W'
    assert encode('a') == 'C'
    assert encode('e') == 'G'
    assert encode('i') == 'K'
    assert encode('o') == 'Q'
    assert encode('u') == 'W'


def test_vowel_replacement_uppercase():
    """Test uppercase vowels."""
    # 'A' (swap -> 'a') -> 'c'
    # 'E' (swap -> 'e') -> 'g'
    # 'I' (swap -> 'i') -> 'k'
    # 'O' (swap -> 'o') -> 'q'
    # 'U' (swap -> 'u') -> 'w'
    assert encode('A') == 'c'
    assert encode('E') == 'g'
    assert encode('I') == 'k'
    assert encode('O') == 'q'
    assert encode('U') == 'w'


def test_all_vowels_combined():
    """Test all vowels together in both cases."""
    assert encode('aeiouAEIOU') == 'CGKQWcgkqw'


def test_alphabet_boundaries():
    """Test characters near vowels or edges of alphabet if applicable."""
    # 'z' -> 'Z'
    assert encode('z') == 'Z'
    # 'Z' -> 'z'
    assert encode('Z') == 'z'
