def pyramid_stars(n):
    m = 3*n
    for i in range(0,(n-1)//2):
        print("-" * (9 - (3 * i)), ".|." * ((2 * i) + 1), "-" * (9 - (3 * i)))

    print("-" * 7, "WELCOME", "-" * 7)

    for i in reversed(range((n - 1) // 2)):
        print("-" * (9 - (3 * i)), ".|." * ((2 * i) + 1), "-" * (9 - (3 * i)))

pyramid_stars(9)