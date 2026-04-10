def sortStrings(words: list[str]) -> list[str]:
    vowels = set("aeiou")

    def count_vowelts(s):
        count = 0
        for ch in s:
            if ch in vowels:
                count += 1
        return count

    def sort_key(s):
        return len(s), s, count_vowelts(s)

    return sorted(words, key=sort_key)
