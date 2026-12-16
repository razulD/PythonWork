# 4. password check
passwords = ["qwerty", "Tash2026!", "a1", "KattaQurgon99"]

for pwd in passwords:
    has_num = any(c.isdigit() for c in pwd)
    has_upper = any(c.isupper() for c in pwd)

    if len(pwd) < 8:
        print(pwd + " -> WEAK (shorter than 8)")
    elif not has_num:
        print(pwd + " -> WEAK (no digit)")
    elif not has_upper:
        print(pwd + " -> WEAK (no uppercase)")
    else:
        print(pwd + " -> STRONG")
