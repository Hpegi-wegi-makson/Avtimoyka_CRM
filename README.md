<p align="center">
  <img src="https://img.icons8.com/color/96/000000/crm.png" alt="Avtimoyka CRM Logo"/>
</p>

# 🚗 Avtimoyka CRM

**Avtimoyka CRM** — customer relationship management system tailored for car wash & automotive service businesses.

This tool helps you *track customers, their vehicles, service history, appointments, and daily workflow* in one place.

---

## 🚀 What is Avtimoyka CRM?

Avtimoyka CRM is a lightweight application designed to help small to medium car wash businesses keep customer data organized and simplify everyday tasks.

It allows you to:

✔ Store client information  
✔ Manage vehicles and services  
✔ Track appointments and service history  
✔ View active jobs at a glance

This makes your work more efficient, reduces mistakes, and improves overall workflow.

---

## ✨ Features

- ✅ Customer and vehicle management  
- ✅ Service history tracking  
- ✅ Appointment scheduling  
- ✅ Simple dashboard overview  
- ✅ Easy to use and clear UI

---

## 📥 Installation & Usage

You can run the project in **two ways**: via the prebuilt Windows executable (**recommended**) or from source code.

---

### 🟦 Option A — Run the Prebuilt `.exe` (Windows)

The easiest way to start the CRM, **no coding required**:

1. Download the repository  
2. Find the executable file:  
Avtimoyka_CRM.exe

csharp
Копировать код
3. Run it by double-clicking or via terminal:

```powershell
.\Avtimoyka_CRM.exe
If it’s a web-based interface, open the printed local address in your browser (e.g. http://localhost:8000).

✔ Simple all-in-one launch
✔ No setup or installs

🧑‍💻 Option B — Run From Source
(Use this if you want to modify or improve the code yourself.)

📌 Requirements
Git

Python 3.8+

Virtual environment (optional but recommended)

🔧 Steps
Clone the repo:

bash
Копировать код
git clone https://github.com/Hpegi-wegi-makson/Avtimoyka_CRM.git
cd Avtimoyka_CRM
Create virtual environment:

bash
Копировать код
python -m venv venv
source venv/bin/activate      # Linux / macOS
venv\Scripts\activate         # Windows
Install dependencies:

bash
Копировать код
pip install -r requirements.txt
Run the app:

bash
Копировать код
python manage.py migrate
python manage.py runserver
Open the browser and go to:

arduino
Копировать код
http://localhost:8000
(Modify above steps if your app uses another stack like Electron, .NET, JS etc.)

📖 How It Works
Avtimoyka CRM is structured so that users can:

Log in / Register

Add clients

Add vehicles

Create service entries

Track service and appointment history

Everything is stored and displayed in an organized way so you always know what’s next.

📁 File Overview
powershell
Копировать код
📦Avtimoyka_CRM
┣ 📂src/                       # Source code
┣ 📜Avtimoyka_CRM.exe          # Windows executable
┣ 📜requirements.txt
┣ 📜README.md
┗ 📂db/ or 📂data/             # (example) local database files
There may be other folders — customize this diagram based on your actual project layout.

🛠️ Where You Can Use It
Avtimoyka CRM is perfect for:

🚗 Car wash centers

🔧 Auto detailing shops

🛞 Small repair workshops

📅 Appointment-based service businesses

It’s simple, flexible, and you can extend or customize it as needed.

🤝 Contributing
Want to help make Avtimoyka CRM better? You’re welcome!

Fork the repository

Create a new branch

Make improvements

Submit a Pull Request

📜 License
Specify whichever license you choose (e.g., MIT, Apache 2.0, etc.) here.

📌 Contacts
Made by Hpegi-wegi-makson — feel free to open issues or send suggestions!

