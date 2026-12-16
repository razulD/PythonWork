passwords = ["secret", "Samarkand2026", "b9", "FerganaValley7"]

for pwd in passwords:
    has_digit = any(c.isdigit() for c in pwd)
    has_upper = any(c.isupper() for c in pwd)

    if len(pwd) < 8:
        print(f"{pwd} -> WEAK (shorter than 8)")
    elif not has_digit:
        print(f"{pwd} -> WEAK (no digit)")
    elif not has_upper:
        print(f"{pwd} -> WEAK (no uppercase)")
    else:
        print(f"{pwd} -> STRONG")
