import pytest
from solution import encode


def test_docstring_example_test():
    assert encode('test') == 'TGST'


def test_docstring_example_sentence():
    assert encode('This is a message') == 'tHKS KS C MGSSCGG'


def test_empty_string():
    assert encode('') == ''


def test_single_lowercase_consonant():
    assert encode('b') == 'B'


def test_single_uppercase_consonant():
    assert encode('B') == 'b'


def test_single_lowercase_vowel():
    # 'a' -> swaps to 'A' -> vowel replaced by 'C'
    assert encode('a') == 'C'


def test_single_uppercase_vowel():
    # 'A' -> swaps to 'a' -> vowel replaced by 'c'
    assert encode('A') == 'c'


def test_all_lowercase_vowels():
    # a->A->C, e->E->G, i->I->K, o->O->Q, u->U->W
    assert encode('aeiou') == 'CGKQW'


def test_all_uppercase_vowels():
    # A->a->c, E->e->g, I->i->k, O->o->q, U->u->w
    assert encode('AEIOU') == 'cgkqw'


def test_mixed_case_vowels():
    assert encode('aEiOu') == 'CgKqW'


def test_lowercase_alphabet():
    # vowels shift by +2, consonants just swapcase
    # a->C b->B c->C d->D e->G f->F g->G h->H i->K j->J k->K l->L m->M
    # n->N o->Q p->P q->Q r->R s->S t->T u->W v->V w->W x->X y->Y z->Z
    assert encode('abcdefghijklmnopqrstuvwxyz') == \
        'CBCDGGFHJKJKLMMNQPQRSSTWVWXYZ'


def test_uppercase_alphabet():
    # A->c B->b C->c D->d E->g F->f G->g H->h I->k J->j K->k L->l M->m
    # N->n O->q P->p Q->q R->r S->s T->t U->w V->v W->w X->x Y->y Z->z
    assert encode('ABCDEFGHIJKLMNOPQRSTUVWXYZ') == \
        'cbcdggfhjkjklmmnqpqrsstwvwxyz'


def test_special_vowel_u():
    # 'u' is last vowel; ord('U')+2 = ord('W')
    assert encode('u') == 'W'
    assert encode('U') == 'w'


def test_swapped_vowel_characters_not_reprocessed():
    # 'w' after swapcase-consonant should remain as-is; vowel replacement
    # happens on swapped chars. Verify a message containing 'v' and 'w'.
    assert encode('vw') == 'VW'


def test_word_with_spaces_and_punctuation():
    assert encode('Hello, World!') == 'hGLLQ, wQRLC!'


def test_consonant_only_message():
    assert encode('rhythm') == 'RHYTHM'


def test_numbers_and_symbols_unchanged():
    assert encode('123 !?') == '123 !?'


def test_longer_mixed_message():
    assert encode('Quick Brown Fox') == 'qWKcK bRQWN fQX'


def test_does_not_mutate_input_type():
    result = encode('abc')
    assert isinstance(result, str)
    assert result == 'CBD'


def test_repeated_vowels():
    assert encode('aaaa') == 'CCCC'
    assert encode('AAAA') == 'cccc'
