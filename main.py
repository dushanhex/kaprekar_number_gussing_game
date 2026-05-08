def is_kaprekar(n):
    square = n ** 2
    s = str(square)
    for i in range(1, len(s)):
        left, right = int(s[:i] or 0), int(s[i:] or 0)
        if right > 0 and left + right == n:
            return True
    return False

kaprekar_numbers = [n for n in range(1, 1000) if is_kaprekar(n)]
print(kaprekar_numbers)