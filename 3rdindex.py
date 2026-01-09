# Data string
data = """
head pair  70
Numbers starting with 70 are: 7084 7037 7010 7092 7058 7064 7073 7090 7086 7055 7037 7002 7025 7041 7027 7042 7073 7017 7077 7089 7088 7024 7016 7030 7063 7008 7072 7074 7092 7035 7007 7036 7035 7046 7087 7065 7098 7056 7021 7087 7007 7009 7045 7092 7018 7017 7027 7051 7072 7086 7058 7064 7073 7090 7010 7092 7037 7084 7046 7025 7049 7065 7094 7068 7008 7028 7069 7035 7002 7025 7006 7030 7040 7084 7037 7010 7092 7058 7064 7073 7090 7086 7072 7017 7027 7051 7018 7007 7009 7045 7092 7021 7087 7056 7065 7098 7087 7035 7046 7007 7036 7035
"""

# Clean and split numbers
numbers = [n.strip() for n in data.replace(",", " ").split() if n.strip().isdigit()]

# Group numbers by first two digits (head pair)
from collections import defaultdict

groups = defaultdict(list)
for n in numbers:
    head = n[:2]
    groups[head].append(n)

# For each head pair, calculate 3rd digit frequency
for head in sorted(groups.keys()):
    third_digit_list = [n[2] for n in groups[head] if len(n) >= 3]
    frequency = {}
    for digit in third_digit_list:
        frequency[digit] = frequency.get(digit, 0) + 1

    # Print frequency table
    print(f"Head pair {head} \n")
    print(f"3rd Digit -> Usage Count")
    print("------------------------")
    for i in range(10):
        key = str(i)
        count = frequency.get(key, 0)
        print(f"{key} -> {count}")
    print()  # blank line between head pairs
