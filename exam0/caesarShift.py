def caesarShift(s: str, shift: int) -> str:
    result = []
    shift = shift % 26

    for ch in s:
        if ord('a') <= ord(ch) <= ord('z'):
            pos = ord(ch) - ord('a')
            new_pos = (pos + shift) % 26
            new_char = ord('a') + new_pos
            result.append(chr(new_char))
        elif ord('A') <= ord(ch) <= ord('Z'):
            pos = ord(ch) - ord('A')
            new_pos = (pos + shift) % 26
            new_char = ord('A') + new_pos
            result.append(chr(new_char))
        else:
            result.append(ch)
    return "".join(result)


def main():
    print("Test 1:")
    print(caesarShift("abc32141dsAFAFa", 1))
    # Expected: bcd

    print("\nTest 2:")
    print(caesarShift("xyz", 2))
    # Expected: zab

    print("\nTest 3:")
    print(caesarShift("hello", 5))
    # Expected: mjqqt

    print("\nTest 4:")
    print(caesarShift("abc", 26))
    # Expected: abc (full rotation)

    print("\nTest 5:")
    print(caesarShift("abc", -1))
    # Expected: zab


if __name__ == "__main__":
    main()
