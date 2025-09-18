

def addmultiplenumbers(numbers):
    return sum(numbers)

def multiplymultiplenumbers(numbers):
    result = 1
    for n in numbers:
        result *= n
    return result

def isiteven(num):
    if isinstance(num, int) and num % 2 == 0:
        return True
    return False

def isitaninteger(num):
    return isinstance(num, int)



def main():
   
    print("Suma:", addmultiplenumbers([1, 2, 3]))
    print("Multiplicación:", multiplymultiplenumbers([2, 3, 4]))
    print("¿Es par 4?:", isiteven(4))
    print("¿Es entero 3.5?:", isitaninteger(3.5))

if __name__ == "__main__":
    main()

