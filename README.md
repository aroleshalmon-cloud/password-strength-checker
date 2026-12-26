# Password Strength Checker
An educational web app that rates password strength and suggests improvements.
Built with Python, Flask, SQLite, HTML, CSS and JavaScript.

## Features
- Length and character analysis
- Common password and predictable pattern detection
- Live strength meter, suggestions and random password generator
- Anonymous history (passwords are never stored)

## Screenshots
!<img width="1440" height="900" alt="screenshots:home" src="https://github.com/user-attachments/assets/246bf01c-d2a0-41ad-97fe-e8b6fb514e01" />
(screenshots/home.png)
!<img width="1440" height="900" alt="screenshots:weak" src="https://github.com/user-attachments/assets/fbb511ab-de74-4a5b-9f07-4587ae4bf008" />
(screenshots/weak.png)
!<img width="1440" height="900" alt="screenshots:strong" src="https://github.com/user-attachments/assets/34731923-9829-4868-bf79-309cbb8d3705" />
(screenshots/strong.png)
!<img width="1440" height="900" alt="Screenshots:history" src="https://github.com/user-attachments/assets/95c812ea-9029-43ce-83cb-986e5ebc8c23" />
(screenshots/history.png)

## Installation (macOS/Linux)
    git clone https://github.com/YOUR-USERNAME/password-strength-checker.git
    cd password-strength-checker
    python3 -m venv venv
    source venv/bin/activate
    pip install -r requirements.txt
    python app.py
Open http://127.0.0.1:5001

## Algorithm
1. 4 points per character (maximum 60).
2. 10 points each for uppercase, lowercase, number and special character.
3. Minus 30 for sequences or repetitions. These are ignored if they cover under 40% of a password of 15+ characters.
4. Under 8 characters: score capped at 30. Common password: score set to 5.
5. Strong: 70+, at least 12 characters, no patterns. Medium: 40+. Otherwise Weak.

## Test cases
Run `python -m unittest -v`

| Input | Expected |
|---|---|
| 123456 | Weak |
| admin123 | Weak |
| Hello@123 | Medium |
| river lamp orbit maple cloud | Strong |
| Empty (click Analyze) | Validation message |

## Limitations
- Small common-password list
- Simple score, not a guarantee against attacks
- zxcvbn and personal-information detection are not included

## Demo video
https://drive.google.com/file/d/1TKnugwhfeQqzy8-Z8S9aGVUzv4g_mZjM/view?usp=sharing
