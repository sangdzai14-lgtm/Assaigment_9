"""Exercise 1"""
def count_non_empty_lines(filename):
    count = 0
    with open(filename, "r", encoding="utf-8") as f:
        for line in f:
            if line.strip() != "":
                count += 1
    return count


"""Exercise 2"""
def find_keyword_lines(filename, keyword):
    result = []
    try:
        with open(filename, "r", encoding="utf-8") as f:
            for i, line in enumerate(f, start=1):
                if keyword.lower() in line.lower():
                    result.append(i)
    except:
        print("Error: Cannot open file")
    return result

"""Exercise 3"""
def calculate_average_score(filename):
    total = 0
    count = 0

    with open(filename, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line != "":
                parts = line.split(",")
                if len(parts) == 2:
                    try:
                        total += float(parts[1])
                        count += 1
                    except:
                        continue

    if count == 0:
        return 0
    return total / count


"""Exercise 4"""
def caesar_cipher(input_file, output_file, shift, direction):
    if direction == "left":
        shift = -shift

    result = ""

    with open(input_file, "r", encoding="utf-8") as f:
        text = f.read()

    for char in text:
        if char.isalpha():
            if char.isupper():
                base = ord('A')
                result += chr((ord(char) - base + shift) % 26 + base)
            else:
                base = ord('a')
                result += chr((ord(char) - base + shift) % 26 + base)
        else:
            result += char

    with open(output_file, "w", encoding="utf-8") as f:
        f.write(result)

"""Main"""
if __name__ == "__main__":
    print("Q1:", count_non_empty_lines("text.txt"))
    print("Q2:", find_keyword_lines("text.txt", "em"))
    print("Q3:", calculate_average_score("score.txt"))

    caesar_cipher("text.txt", "encoded.txt", 3, "right")
    print("Q4: Done")