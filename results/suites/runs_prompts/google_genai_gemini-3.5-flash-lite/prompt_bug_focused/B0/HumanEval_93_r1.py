from solution import encode


def test_example_1():
    assert encode('test') == 'TGST'


def test_example_2():
    assert encode('This is a message') == 'tHKS KS C MGSSCGG'


def test_empty_string():
    assert encode('') == ''


def test_all_lowercase_vowels():
    # 'a' -> 'c', 'e' -> 'g', 'i' -> 'k', 'o' -> 'q', 'u' -> 'w'
    # After swapcase, they become uppercase, but replacement happens *after* swapcase?
    # Let's trace:
    # 1. message.swapcase() converts lowercase to uppercase (and vice versa).
    # 2. Then the list comprehension checks `i in vowels`.
    # Wait! Let's trace carefully:
    # `vowels = "aeiouAEIOU"`
    # `message = message.swapcase()`
    # If input is 'a', swapcase makes it 'A'.
    # Is 'A' in `vowels`? Yes, 'AEIOU' are in `vowels`.
    # Then `vowels_replace['A']` will be `chr(ord('A') + 2)` which is 'C'.
    # Let's verify with input 'aeiou':
    # 'aeiou' -> swapcase -> 'AEIOU' -> replaced by 'CGKQW'
    assert encode('aeiou') == 'CGKQW'


def test_all_uppercase_vowels():
    # Input 'AEIOU' -> swapcase -> 'aeiou'
    # 'aeiou' are in `vowels`, replaced by `chr(ord(i) + 2)`:
    # 'a'->'c', 'e'->'g', 'i'->'k', 'o'->'q', 'u'->'w'
    assert encode('AEIOU') == 'cgkqw'


def test_consonants_case_swapping():
    # Lowercase consonants become uppercase, uppercase consonants become lowercase
    assert encode('bcdfghjklmnpqrstvwxyz') == 'BCDFGHJKLMNPQRSTVWXYZ'.lower()
    assert encode('BCDFGHJKLMNPQRSTVWXYZ') == 'BCDFGHJKLMNPQRSTVWXYZ'


def test_mixed_case_and_spaces():
    # Spaces are preserved (though example 2 shows spaces, wait, 
    # Example: encode('This is a message') -> 'tHKS KS C MGSSCGG'
    # Let's test a simple space string:
    assert encode('a b') == 'C B'
