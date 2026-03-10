# ⚡ PowerPay Database Management System

A full-stack **Utility Billing Web Application** built using the **Flask** framework and **MySQL**. **PowerPay** provides a digital interface for utility providers to manage consumer data, track electricity usage, and automate bill generation, while offering consumers a portal to view and manage their accounts.



## 🚀 Features

* **User & Admin Authentication:**
    * Secure login system for both Administrators and Consumers.
    * Session-based access control to protect sensitive billing data.
* **Dynamic Dashboard:**
    * **Admin Panel:** Overview of total consumers, pending bills, and system-wide usage statistics.
    * **Consumer Portal:** Personal dashboard showing current month's units, bill status, and payment history.
* **Automated Billing Engine:**
    * Backend logic calculates total charges based on tiered unit pricing and applicable taxes.
* **Database Management (CRUD):**
    * Full Create, Read, Update, and Delete capabilities for consumer profiles and meter records.
* **Responsive UI:**
    * Built with **HTML5, CSS3, and JavaScript** for a clean, professional look that works on both desktop and mobile.

## 🛠️ Tech Stack

* **Backend:** Python (Flask)
* **Frontend:** HTML, CSS, JavaScript
* **Database:** MySQL
* **Libraries:** MySQL-Connector

## 🗂️ Database Schema

The system relies on a relational database structure:

| Table Name | Description |
| :--- | :--- |
| **`users`** | Stores account credentials and roles (Admin vs. Consumer). |
| **`consumers`** | Stores personal details, meter numbers, and addresses. |
| **`bills`** | Records unit consumption, billing dates, and payment status. |
| **`transactions`** | Tracks payment history and timestamps. |

## 💻 How to Run

### 1. Clone the Repository
```bash
git clone [https://github.com/AbuBakar2006/PowerPay-DataBase.git](https://github.com/AbuBakar2006/PowerPay-DataBase.git)
cd PowerPay-DataBase
```

### 2. Install Dependencies
* flask
* mysql-connector-python

### 3. Configure Database
Import the provided .sql file.
Update the config.py or database URI in app.py with your MySQL credentials.

### 4. Run the Application
```bash
python app.py
```
### 5. Open HTML HomePage
Open **FrontEnd > HomePage > home.html** in your web browser.

## 📝 Example Flow
**Admin Task:** Generating a Bill
* Log in to the Admin Dashboard.
* Navigate to "Manage Bills".
* Select a Consumer ID, input the current meter reading, and click "Generate".
* The system calculates the total and updates the MySQL database instantly.

**Consumer Task:** Checking Payment Status
* Log in with Consumer credentials.
* The homepage displays the most recent bill:
  * Units: 320
  * Status: [UNPAID]
  * Due Date: 25th of the Month
