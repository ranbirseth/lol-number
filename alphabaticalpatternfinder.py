# -*- coding: utf-8 -*-
import sys
from collections import Counter, OrderedDict

# Ensure UTF-8 output (optional, but safe)
sys.stdout.reconfigure(encoding='utf-8')


# --- Pattern and classification functions ---

def get_pattern_with_mapping(number):
    """Return pattern (x,y,z...) and digit→letter mapping."""
    s = str(number).zfill(4)
    mapping = OrderedDict()
    next_char = ord('x')
    pattern_chars = []
    for d in s:
        if d not in mapping:
            mapping[d] = chr(next_char)
            next_char += 1
        pattern_chars.append(mapping[d])
    pattern = "".join(pattern_chars)
    return pattern, mapping


def classify_pattern(number):
    """Classify number based on repeated digits."""
    s = str(number).zfill(4)
    freq = Counter(s)
    counts = sorted(freq.values(), reverse=True)
    if counts == [4]:
        cls = "All 4 digits same"
    elif counts == [3, 1]:
        cls = "Three of a kind (3 same, 1 different)"
    elif counts == [2, 2]:
        cls = "Two pairs"
    elif counts == [2, 1, 1]:
        cls = "One pair (exactly one pair)"
    elif counts == [1, 1, 1, 1]:
        cls = "All digits different"
    else:
        cls = "Unknown pattern"
    return cls


def analyze_numbers_from_text(text):
    """Extract and analyze all 4-digit numbers from multiline text."""
    numbers = [n.strip() for n in text.split() if n.strip().isdigit() and len(n.strip()) <= 4]
    results = []
    for n in numbers:
        pattern, mapping = get_pattern_with_mapping(n)
        classification = classify_pattern(n)
        mapping_text = ", ".join(f"{d}->{l}" for d, l in mapping.items())
        results.append((n.zfill(4), pattern, mapping_text, classification))
    return results


# --- Input Data ---
data = """
head pair  70
Numbers starting with 70 are: 7084 7037 7010 7092 7058 7064 7073 7090 7086 7055 7037 7002 7025 7041 7027 7042 7073 7017 7077 7089 7088 7024 7016 7030 7063 7008 7072 7074 7092 7035 7007 7036 7035 7046 7087 7065 7098 7056 7021 7087 7007 7009 7045 7092 7018 7017 7027 7051 7072 7086 7058 7064 7073 7090 7010 7092 7037 7084 7046 7025 7049 7065 7094 7068 7008 7028 7069 7035 7002 7025 7006 7030 7040 7084 7037 7010 7092 7058 7064 7073 7090 7086 7072 7017 7027 7051 7018 7007 7009 7045 7092 7021 7087 7056 7065 7098 7087 7035 7046 7007 7036 7035

"""


# --- Run analysis ---
results = analyze_numbers_from_text(data)

# --- Display results in a table ---
print(f"{'Number':<6} {'Pattern':<6} {'Mapping':<25} {'Classification'}")
print("-" * 95)

class_counts = Counter()

for num, pat, map_text, cls in results:
    print(f"{num:<6} {pat:<6} {map_text:<25} {cls}")
    class_counts[cls] += 1

# --- Summary section ---
print("\nSummary (count by classification type):")
print("-" * 95)
for cls, count in class_counts.items():
    print(f"{cls:<40} {count}")
print("-" * 95)
print(f"Total numbers analyzed: {len(results)}")
