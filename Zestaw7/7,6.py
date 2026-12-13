import random

# a)


class IterA:
    def __init__(self):
        self.x = 1

    def __iter__(self):
        return self

    def __next__(self):
        if self.x == 1:
            self.x = 0
        else :
            self.x =1
        return self.x



# b)
class IterB:
    def __init__(self):
        self.kierunki = ("N", "E", "S", "W")


    def __iter__(self):
        return self


    def __next__(self):
        return random.choice(self.kierunki)



# c)
class IterC:
    def __init__(self):
        self.d = 0

    def __iter__(self):
        return self

    def __next__(self):
        wynik = self.d
        self.d = (self.d + 1) % 7
        return wynik


if __name__ == "__main__":

    a = IterA()
    for i in range(10):
        print(next(a),end=" ")
    print()



    b = IterB()
    for i in range(10):
        print(next(b),end=" ")
    print()

    c = IterC()
    for i in range(15):
        print(next(c),end=" ")
    print()