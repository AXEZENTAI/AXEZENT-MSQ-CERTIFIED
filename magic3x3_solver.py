#!/usr/bin/env python3

def generate_magic_square(e, a, b):
    square = [
        [e + a,           e - (a + b),   e + b],
        [e - (a - b),     e,             e + (a - b)],
        [e - b,           e + (a + b),   e - a]
    ]
    return square

def is_distinct_and_valid(square):
    flat = [num for row in square for num in row]
    if len(set(flat)) != 9:
        return False

    expected = sum(square[0])
    rows = all(sum(row) == expected for row in square)
    cols = all(sum(square[i][j] for i in range(3)) == expected for j in range(3))
    diag1 = sum(square[i][i] for i in range(3)) == expected
    diag2 = sum(square[i][2 - i] for i in range(3)) == expected
    return rows and cols and diag1 and diag2

def main():
    print("Testing general 3x3 magic square formula:")
    count = 0
    for e in range(1, 21):
        for a in range(-10, 11):
            for b in range(-10, 11):
                square = generate_magic_square(e, a, b)
                if is_distinct_and_valid(square):
                    count += 1
                    print(f"\nMagic Square #{count} (e={e}, a={a}, b={b}):")
                    for row in square:
                        print(row)
    print(f"\nTotal valid magic squares found: {count}")

if __name__ == "__main__":
    main()
