# password-strength-checker
A Python CLI application to analyze password strength.

# 🔐 Password Strength Checker

A simple command-line Python application that evaluates the strength of a password and provides suggestions for creating stronger passwords.

---

## Features

- Checks password length
- Detects uppercase letters
- Detects lowercase letters
- Detects numbers
- Detects special characters
- Rates password as:
  - Weak
  - Medium
  - Strong
- Gives improvement suggestions

---

## Technologies

- Python 3
- Regular Expressions (`re`)

---

## Installation

Clone the repository:

```bash
git clone https://github.com/yourusername/password-strength-checker.git
```

Move into the project:

```bash
cd password-strength-checker
```

Run the program:

```bash
python main.py
```

---

## Example

```
Enter a password:

hello123

Score: 3/5
Strength: Medium

Suggestions:
- Add at least one uppercase letter.
- Include at least one special character.
```

---

## Project Structure

```
password-strength-checker/
│
├── main.py
├── README.md
├── LICENSE
├── .gitignore
└── requirements.txt
```

---

## Future Improvements

- Password generator
- GUI using Tkinter
- Flask web version
- Password history
- Dark mode interface
- Strength meter

---

## License

MIT License
