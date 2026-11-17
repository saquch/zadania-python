#from fractions import gcd   # Py2
from math import gcd   # Py3

def skroc(ulamek):
    licznik,mianownik = ulamek

    if mianownik ==0:
       raise ZeroDivisionError("Mianownik nie może być zerem") 
    if licznik ==0:
        return [0,1]
    if mianownik <0:
        licznik = -licznik
        mianownik = -mianownik
    dzielnik =gcd(licznik, mianownik)
    return [licznik//dzielnik, mianownik//dzielnik]

def add_frac(frac1, frac2):             # frac1 + frac2

    licznik = frac1[0] * frac2[1] + frac2[0] *frac1[1]
    mianownik = frac1[1] * frac2[1]
    wynik =[licznik,mianownik]
    return skroc(wynik)

def sub_frac(frac1, frac2):            # frac1 - frac2
    licznik = frac1[0] * frac2[1] - frac2[0] * frac1[1]
    mianownik = frac1[1] * frac2[1]
    wynik =[licznik,mianownik]
    return skroc(wynik)

def mul_frac(frac1, frac2):        # frac1 * frac2
    licznik = frac1[0] *frac2[0]
    mianownik = frac1[1] * frac2[1]
    wynik =[licznik,mianownik]
    return skroc(wynik)

def div_frac(frac1, frac2):        # frac1 / frac2
    licznik = frac1[0] *frac2[1]
    mianownik = frac1[1] * frac2[0]
    wynik =[licznik,mianownik]
    return skroc(wynik)

def is_positive(frac):            # bool, czy dodatni
    wynik_skroc = skroc(frac)
    if wynik_skroc[0] >0:
        return True
    else:
        return False

 
def is_zero(frac):                  # bool, typu [0, x]
    if frac[0] == 0:
        return True
    else:
        return False
    


def cmp_frac(frac1, frac2):       # -1 | 0 | +1

    u1 =skroc(frac1)
    u2=skroc(frac2)
    lewa= u1[0] * u2[1]
    prawa= u2[0]* u1[1]

    if lewa > prawa:
        return 1
    elif lewa < prawa:
        return -1
    else:
        return 0

def frac2float(frac):              # konwersja do float
    return frac[0] / frac[1]

# f1 = [-1, 2]      # -1/2
# f2 = [1, -2]      # -1/2 (niejednoznaczność)
# f3 = [0, 1]       # zero
# f4 = [0, 2]       # zero (niejednoznaczność)
# f5 = [3, 1]       # 3
# f6 = [6, 2]       # 3 (niejednoznaczność)

import unittest

class TestFractions(unittest.TestCase):

    def setUp(self):
        self.zero = [0, 1]

    def test_add_frac(self):
        self.assertEqual(add_frac([1, 2], [1, 3]), [5, 6])

    def test_sub_frac(self):
        self.assertEqual(sub_frac([1, 2], [1, 3]), [1, 6])
        self.assertEqual(sub_frac([1, 3], [1, 2]), [-1, 6])
    def test_mul_frac(self): 
        self.assertEqual(mul_frac([2, 3], [3, 4]), [1, 2])


    def test_div_frac(self): 
        self.assertEqual(div_frac([1, 2], [1, 4]), [2, 1])

    def test_is_positive(self): 
        self.assertTrue(is_positive([1, 2]))
        self.assertTrue(is_positive([-1, -2]))
        self.assertFalse(is_positive([-1, 2]))
        self.assertFalse(is_positive([0, 2]))

    def test_is_zero(self): 
        self.assertTrue(is_zero(self.zero))
        self.assertTrue(is_zero([0, 2]))
        self.assertFalse(is_zero([1, 2]))


    def test_cmp_frac(self):
        self.assertEqual(cmp_frac([1, 2], [2, 4]), 0)
        self.assertEqual(cmp_frac([1, 3], [1, 2]), -1)
        self.assertEqual(cmp_frac([1, 2], [1, 3]), 1)


    def test_frac2float(self): 
        self.assertEqual(frac2float([1, 2]), 0.5)

        
    def tearDown(self): pass

if __name__ == '__main__':
    unittest.main()     # uruchamia wszystkie testy