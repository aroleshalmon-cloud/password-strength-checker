def suggest(length, common, patterns):
    tips = []
    if length < 12:
        tips.append("Use a longer password or passphrase.")
    if common:
        tips.append("Avoid commonly used passwords.")
    if "Predictable sequence" in patterns:
        tips.append("Avoid sequential numbers or letters.")
    if "Repeated characters or words" in patterns:
        tips.append("Avoid predictable repetitions.")
    return tips
