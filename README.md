# 🌦️ Weather Record Management System

## 📌 Project Overview

The Weather Record Management System is a Python-based mini project developed using Python, MySQL, and Streamlit.

The main purpose of this project is to store, manage, search, and analyze weather records for different cities. It provides an interactive user interface where users can add weather details, search existing records, and view weather information whenever required.

## 🎯 Project Objectives

- To maintain weather records in a MySQL database.
- To provide an easy interface for managing weather information.
- To search weather records based on city names.
- To calculate average and maximum temperatures.
- To organize and retrieve weather information efficiently.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Application logic and backend programming |
| MySQL | Database management and data storage |
| Streamlit | Interactive web application interface |

## ✨ Key Features

1. **Add Weather Records**
   - Enter city name and date.
   - Store temperature, humidity, and rainfall details.
   - Save records in the MySQL database.

2. **View Weather Records**
   - Retrieve stored weather information.
   - Display records through the Streamlit interface.

3. **Search Weather Records**
   - Search weather information using city names.
   - Retrieve previously stored records.

4. **Weather Data Analysis**
   - Calculate average temperature.
   - Identify maximum temperature.
   - Generate useful summaries from stored weather records.

5. **Database Management**
   - Store weather information permanently in MySQL.
   - Retrieve records whenever required.

## 📂 Project Structure

```text
Weather Record Management System/
│
├── app.py
├── database.py
├── .venv/
├── .gitignore
└── README.md
```

Note: This is an example structure. Adjust the filenames according to your actual project files.

## ⚙️ Installation and Setup

### Step 1: Clone the Repository

```bash
git clone https://github.com/rajukataru/Weather-Record-Management-System.git
```

### Step 2: Navigate to the Project Folder

```bash
cd "Weather Record Management System"
```

### Step 3: Create a Virtual Environment

```bash
python -m venv .venv
```

### Step 4: Activate Virtual Environment

For Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### Step 5: Install Required Packages

```bash
pip install streamlit mysql-connector-python
```

### Step 6: Configure MySQL Database

- Start your MySQL server.
- Create the required database.
- Configure the database connection details in your Python database connection file.
- Ensure the required tables are created.

Do not upload your actual database passwords to GitHub.

### Step 7: Run the Application

```bash
python -m streamlit run app.py
```

The application will open in your default web browser.

## 🔄 Project Workflow

1. User opens the Streamlit application.
2. User enters weather information.
3. Python processes the entered information.
4. MySQL stores the weather records.
5. User can search and retrieve records.
6. The application displays weather information and analysis.

## 🗄️ Weather Information Stored

The system maintains details such as:

- City Name
- Date
- Temperature
- Humidity
- Rainfall

## 💡 Advantages

- Easy-to-use interface.
- Organized weather data storage.
- Quick retrieval of weather records.
- Simple weather data analysis.
- Reduces manual record maintenance.

## 🚀 Future Enhancements

- Add graphical weather reports.
- Include weather forecasting features.
- Support additional weather parameters.
- Improve search and filtering options.
- Add user authentication.

## 👨‍💻 Author

**Katturu Venkata Thirumal Raju**

GitHub: https://github.com/rajukataru

## 📌 Project Type

College Mini Project

---

⭐ Thank you for visiting my project repository!
