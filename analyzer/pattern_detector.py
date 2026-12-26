import re

SEQUENCES = ["abcdefghijklmnopqrstuvwxyz", "0123456789", "qwertyuiop", "asdfghjkl", "zxcvbnm"]

def detect_patterns(pw):
    low, found, covered = pw.lower(), [], set()
    for seq in SEQUENCES:
        for i in range(len(low) - 3):
            if low[i:i+4] in seq:
                found.append("Predictable sequence")
                covered.update(range(i, i+4))
    for m in re.finditer(r"(.)\1{3,}|(.{3,}?)\2+", low):
        found.append("Repeated characters or words")
        covered.update(range(*m.span()))
    # A short sequence inside a long passphrase is not penalised
    if len(pw) >= 15 and len(covered) < 0.4 * len(pw):
        return []
    return sorted(set(found))
