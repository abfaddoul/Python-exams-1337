def convertBase(num: str, fromBase: int, toBase: int) -> str:

    deci = 0
    for n in num:
        if n.isdigit():
            digit = ord(n) - ord('0')
        else:
            digit = ord(n) - ord('A') + 10
        deci = deci * fromBase + digit

    if deci == 0:
        return "0"

    result = []

    while deci > 0:
        remain = deci % toBase
        if remain < 10:
            result.append(chr(remain + ord('0')))
        else:
            result.append(chr(remain - 10 + ord('A')))
        deci //= toBase
    return "".join(reversed(result))


def main():
    test = convertBase("100", 10, 2)
    print(test)


main()
