# # trimear.py

# data = r"""


# """

# # Split the raw data into separate runs
# blocks = data.split("[Running]")

# for block in blocks:
#     block = block.strip()
#     if not block or "Real Number" not in block:
#         continue

#     lines = block.splitlines()
#     valid_rows = []
#     unique_real_numbers = set()

#     for line in lines:
#         line = line.strip()
#         if (
#             not line
#             or line.startswith("Real Number")
#             or line.startswith("-")
#             or line.startswith("[Done]")
#         ):
#             continue

#         if "|" in line and "match" in line:
#             parts = [p.strip() for p in line.split("|")]
#             if len(parts) == 3:
#                 real, mock, result = parts
#                 valid_rows.append((real, mock, result))
#                 unique_real_numbers.add(real)

#     # print formatted output for each run
#     if valid_rows:
#         print("Real Number | Mock Number | Digit Matched")
#         print("----------------------------------------")
#         for real, mock, result in valid_rows:
#             print(f"{real:<10} | {mock:<10} | {result}")
#         print(f"\nTotal Unique Real Numbers Matched: {len(unique_real_numbers)}\n")

