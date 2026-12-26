from pathlib import Path
from .pattern_detector import detect_patterns
from .suggestions import suggest

LIST = Path(__file__).parent.parent / "data" / "common_passwords.txt"
COMMON = {line.strip().lower() for line in LIST.read_text().splitlines() if line.strip()}
MAX_LENGTH = 128

def analyze(pw):
    if not pw or len(pw) > MAX_LENGTH:
        raise ValueError(f"Enter 1 to {MAX_LENGTH} characters.")
    checks = {
        "uppercase": any(c.isupper() for c in pw),
        "lowercase": any(c.islower() for c in pw),
        "numbers": any(c.isdecimal() for c in pw),
        "special": any(not c.isalnum() for c in pw),
    }
    common = pw.lower() in COMMON
    patterns = detect_patterns(pw)
    score = min(len(pw) * 4, 60) + 10 * sum(checks.values())
    if patterns:
        score -= 30
    if len(pw) < 8:
        score = min(score, 30)
    if common:
        score = 5
    score = max(0, min(score, 100))
    if score >= 70 and len(pw) >= 12 and not patterns:
        rating = "Strong"
    else:
        rating = "Medium" if score >= 40 else "Weak"
    return {"length": len(pw), **checks, "common": common, "patterns": patterns,
            "score": score, "rating": rating, "suggestions": suggest(len(pw), common, patterns)}
