def atoiBase(s: str, base: int) -> int:
    INT_MIN = -2**31
    INT_MAX = 2**31 - 1

    i = 0
    n = len(s)

    while i < n and s[i].isspace():
        i += 1
    sign = 1

    if i < n and (s[i] == '-' or s[i] == '+'):
        if s[i] == '-':
            sign *= -1
        i += 1

    def digit_value(ch: str) -> int:
        if '0' <= ch <= '9':
            return ord(ch) - ord('0')
        elif 'A' <= ch <= 'Z':
            return ord(ch) - ord('A') + 10
        return -1
    value = 0
    while i < n:
        d = digit_value(s[i])
        if d < 0 or d >= base:
            break
        if value > (INT_MAX - d) // base:
            return INT_MAX if sign == 1 else INT_MIN
        value = value * base + d
        i += 1
    value = value * sign
    if value < INT_MIN:
        return INT_MIN
    if value > INT_MAX:
        return INT_MAX
    return value


def main():
    print(atoiBase("   -1A", 16))   # -26
    print(atoiBase("101", 2))       # 5
    print(atoiBase("123abc", 10))   # 123
    print(atoiBase("ZZ", 36))       # 1295
    print(atoiBase("2147483648", 10))  # 2147483647 (clamp)


main()
