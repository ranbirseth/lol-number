from collections import defaultdict

# Input data
data = """
0639 0665 0637 0611 0622 0644 0696 0626 0678 0694 0611 0692 0691 0627 0609 0681 0684 0613 0636 0649 0662 0603 0658 0602 0696 0650 0680 0602 0661 0682 0633 0616 0617 0637 0651 0630 0681 0610 0661 0699 0681 0617 0667 0615 0639 0665 0687 0637 0694 0651 0672 0636 0690 0608 0620 0629 0644 0623 0632 0665 0678 0651 0686 0641 0656 0631 0641 0655 0671 0631 0682
"""

# Clean and split numbers
numbers = [n.strip() for n in data.replace(",", " ").split() if n.strip().isdigit()]

# Group numbers by first two digits (head pair)
groups = defaultdict(list)
for n in numbers:
    head = n[:2]
    groups[head].append(n)

# Calculate and print 4th digit frequency
for head in sorted(groups.keys()):
    fourth_digits = [n[3] for n in groups[head] if len(n) >= 4]
    # third_digit_list = [n[2] for n in groups[head] if len(n) >= 3]
    frequency = {str(i): 0 for i in range(10)}
    for digit in fourth_digits:
        frequency[digit] += 1

    print(f"Head pair {head}\n")
    print("4th Digit -> Usage Count")
    print("------------------------")
    for i in range(10):
        print(f"{i} -> {frequency[str(i)]}")
    print()
