import re
from collections import Counter

# ---------------------------------------------------------
# PART 1: classify 3-digit patterns for the headpair (xyz, xyy, xyx, etc.)
# ---------------------------------------------------------

def classify_triplet(a, b, c):
    if a == b == c:
        return "xxx"
    if a == b and b != c:
        return "xxy"
    if a == c and b != a:
        return "xyx"
    if b == c and a != b:
        return "xyy"
    return "xyz"


def analyze_headpair_patterns(input_string, headpair="59"):
    nums = re.findall(r'\d+', input_string)

    patterns = []
    classified = []

    for n in nums:
        if len(n) != 4:
            continue

        if not n.startswith(headpair):
            continue

        a, b, c = n[0], n[1], n[2]
        pattern = classify_triplet(a, b, c)

        patterns.append(pattern)
        classified.append((n, a+b+c, pattern))

    freq = Counter(patterns)

    print(f"\nHead pair: {headpair}")
    print("Headpair pattern frequency:")
    for p, c in freq.items():
        print(f"{p} -> {c} times")

    return freq


# ---------------------------------------------------------
# PART 2: general 3-digit pattern counts (597 -> 5 times etc.)
# ---------------------------------------------------------

def analyze_three_digit_counts(input_string):
    nums = re.findall(r'\d+', input_string)

    patterns = []

    for n in nums:
        if len(n) < 3:
            continue

        tri = n[:3]

        if tri[0] == tri[1] == tri[2]:
            kind = "same"
        else:
            kind = "different"

        patterns.append((n, tri, kind))

    freq = Counter([p[1] for p in patterns])

    print("\nThree-digit group counts:")
    for tri, count in freq.items():
        typ = "same" if tri[0] == tri[1] == tri[2] else "different"
        print(f"{tri} -> {count} times ({typ})")

    return freq


# ---------------------------------------------------------
# PART 3: NEW — relationship of 3rd digit vs 2nd digit (z - y)
# ---------------------------------------------------------

def analyze_digit_difference(input_string, headpair="59"):
    nums = re.findall(r'\d+', input_string)
    diffs = []

    for n in nums:
        if len(n) != 4:
            continue

        if not n.startswith(headpair):
            continue

        y = int(n[1])   # second digit
        z = int(n[2])   # third digit
        diff = z - y

        diffs.append(diff)

    freq = Counter(diffs)

    print(f"\nDigit difference (3rd digit - 2nd digit) for headpair {headpair}:")
    for d, c in sorted(freq.items()):
        print(f"{d:+d} -> {c} times")

    return freq


# ---------------------------------------------------------
# RUN ALL ANALYSIS TOGETHER
# ---------------------------------------------------------

data = """5976 5996 5924 5927 5934 5909 5918 5964 5997 5946 5905 5939 5956 5985 
5960 5991 5981 5925 5952 5911 5920 5938 5953 5986 5962 5916 5974 5938 
5952 5980 5983 5975 5993 5985 5930 5953 5912 5908 5938 5912 5966 5924 
5909 5952 5999 5929 5935 5936 5902 5988 5976 5996 5918 5933 5940 5966 
5901 5902 5914 5925 5986 5995 5914 5937 5977 5932 5988 5932 5969 5917 5990"""

# 1 → frequency of each 3-digit group like 597, 599, 592 etc.
analyze_three_digit_counts(data)

# 2 → exact pattern of first three digits within headpair (59): xxx, xyy, xyx, xyz
analyze_headpair_patterns(data, headpair="59")

# 3 → new: difference between 3rd and 2nd digit for numbers starting with 59
analyze_digit_difference(data, headpair="59")
