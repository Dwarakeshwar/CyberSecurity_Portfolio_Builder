# 🔐 Cyber Security Portfolio Builder

A web-based platform that enables students to upload vulnerability findings and generate a GitHub-ready cybersecurity portfolio in Markdown format.

---

## 📑 Table of Contents

* [🚀 Overview](#-overview)
* [✨ Features](#-features)
* [🧠 Tech Stack](#-tech-stack)
* [📁 Project Structure](#-project-structure)
* [⚙️ Installation & Setup](#️-installation--setup)
* [📌 Usage](#-usage)
* [📄 Example Output](#-example-output)
* [🎯 Use Case](#-use-case)
* [⚠️ Disclaimer](#️-disclaimer)
* [🚀 Future Improvements](#-future-improvements)
* [👨‍💻 Author](#-author)
* [⭐ Support](#-support)

---

## 🚀 Overview

The Cyber Security Portfolio Builder helps cybersecurity learners transform raw vulnerability findings into structured, professional reports.

Users can:

* Upload vulnerability files or paste content
* Generate clean Markdown reports
* Download a complete portfolio
* Showcase work on GitHub

---

## ✨ Features

* 🔐 Secure login & registration (bcrypt)
* 📤 Upload .txt vulnerability reports
* 📄 Automatic Markdown report generation
* 📁 Portfolio export (ZIP download)
* 🎨 Dark cybersecurity-themed UI

---

## 🧠 Tech Stack

* Backend: Python (Flask)
* Frontend: HTML, CSS
* Database: SQLite
* Security: bcrypt

---

## 📁 Project Structure

cyber_portfolio/
│
├── app.py
├── database.db
│
├── templates/
│   ├── index.html
│   ├── dashboard.html
│
├── static/
│   └── style.css
│
├── portfolio/
│   └── *.md
---

## ⚙️ Installation & Setup

### 1. Clone repository

git clone https://github.com/your-username/cyber-portfolio-builder.git
cd cyber-portfolio-builder
### 2. Create virtual environment

python3 -m venv venv
source venv/bin/activate
### 3. Install dependencies

pip install flask bcrypt
### 4. Run the app

python app.py
### 5. Open in browser

http://127.0.0.1:5000
---

## 📌 Usage

1. Register a new account
2. Login to dashboard
3. Upload vulnerability file OR paste content
4. Generate report
5. Download portfolio
6. Upload to GitHub

---

## 📄 Example Output

# SQL Injection Vulnerability

## Description
The login form is vulnerable to SQL injection...

## Impact
Authentication bypass...

## Fix
Use prepared statements...
---

## 🎯 Use Case

* Cybersecurity students
* Bug bounty beginners
* Ethical hacking learners
* Final year academic projects

---

## ⚠️ Disclaimer

This project is for educational purposes only.
Do not test vulnerabilities without proper authorization.

---

## 🚀 Future Improvements

* GitHub API auto push
* CVSS scoring integration
* AI-based report generator
* Public portfolio profiles
* Advanced dashboard UI (Kali style)

---

## 👨‍💻 Author

TS DWARAKESHWAR
Developed as a cybersecurity learning project.

---

## ⭐ Support

If you like this project, give it a ⭐ on GitHub!