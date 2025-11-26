# import unicodedata
# for i in range(0, 0x10FFFF + 1): 
#     try:
#         c = chr(i)
#     except ValueError:
#         continue
#     print(f"Code Point: U+{i:04X}, Character: {c}")

import unicodedata

def is_xid_start(char):
    """
    Checks if a character has the XID_Start property.
    """
    # Python's unicodedata module provides access to character properties.
    # While there isn't a direct 'XID_Start' property exposed,
    # we can approximate it by checking the general categories that
    # contribute to ID_Start, and then considering normalization.
    # For a more precise check, one would need to consult the
    # Unicode Character Database (UCD) files directly.
    # However, for practical purposes in Python, checking the 'category'
    # and 'isidentifier' can provide a good approximation for XID_Start.
    
    # A common approach is to check if the character is a valid identifier start
    # according to Python's own rules, which are based on XID_Start.
    return char.isidentifier() and not char.isdecimal() and char != '_'

print("Iterating through XID_Start characters:")
count = 0
# Iterate through the valid range of Unicode code points
for i in range(0x110000):  # U+0000 to U+10FFFF
    char = chr(i)
    if is_xid_start(char):
        print(f"U+{i:04X}: {char}")
        count += 1
        # if count >= 20:  # Print a few examples and then stop for brevity
        #     print("...")
        #     break
# print(f"Found at least {count} XID_Start characters.")
