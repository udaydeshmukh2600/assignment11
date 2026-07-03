def CheckPrime(no):
    if no <= 1:
        return False

    for i in range(2, no):
        if no % i == 0:
            return False

    return True


def main():
    Value = int(input("Enter a Number: "))

    Ret = CheckPrime(Value)

    if Ret == True:
        print("Prime Number")
    else:
        print("Not a Prime Number")


if __name__ == "__main__":
    main()