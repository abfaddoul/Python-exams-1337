def alternateCase(s: str) -> str:
    result = []
    counter = 0

    for i in s:
        if i.isalpha():
            if counter % 2 == 0:
                result.append(i.upper())
            else:
                result.append(i.lower())
            counter += 1
        else:
            result.append(i)
    return "".join(result)
