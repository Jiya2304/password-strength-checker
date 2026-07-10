# 🔒 Password Strength Checker

A modern and interactive "Password Strength Checker" built using "Python" and "Streamlit". This application evaluates password strength based on essential security criteria, provides real-time feedback, and generates secure passwords to help users create stronger credentials.

---
## 🌐 Live Demo

🔗 **Try the application here:**

https://password-strength-checker-soevs2app4wtzaqkrcl2gwy.streamlit.app/

## 📂 GitHub Repository

https://github.com/Jiya2304/password-strength-checker
## 🚀 Features

- 🔐 Analyze password strength
- 📊 Visual progress bar
- 🎯 Password strength score
- 🎲 Generate strong random passwords
- 💡 Real-time improvement suggestions
- 📋 Password requirement analysis
- 🖥️ Interactive and user-friendly interface

---

## 🛠️ Tech Stack

- Language:Python
- Framework:Streamlit
- Libraries: re, random, string

---

## 📂 Project Structure

```text
Password-Strength-Checker/
│
├── app.py              # Streamlit user interface
├── utils.py            # Password validation logic
├── generator.py        # Strong password generator
├── requirements.txt
├── README.md
└── screenshots/
```

---

## 📸 Screenshots

### 🏠 Home Screen

![Home](Screenshots/Homescreen.png)

### 🔴 Weak Password

![Weak](Screenshots/weakpassword.png)

### 🟡 Medium Password

![Medium](Screenshots/mediumpassword.png)

### 🟢 Strong Password

![Strong](Screenshots/strongpassword.png)

---

## ⚙️ Installation

Clone the repository

```bash
git clone https://github.com/Jiya2304/password-strength-checker.git
```

Navigate to the project directory

```bash
cd password-strength-checker
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run the application

```bash
streamlit run app.py
```

---

## 💻 How It Works

The application evaluates a password based on the following criteria:

- Minimum 8 characters
- At least one uppercase letter
- At least one lowercase letter
- At least one number
- At least one special character

Based on these checks, it calculates a password score and displays suggestions for improvement.

---

## 🎯 Future Improvements

- Password breach detection
- Password history
- Password strength visualization

---

## 👨‍💻 Author

Jiya Jain

Artificial Intelligence & Data Science Student

---

## ⭐ Support

If you found this project helpful, consider giving it a ⭐ on GitHub!