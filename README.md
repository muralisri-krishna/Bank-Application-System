# Bank-Application-System
This Bank Application is a console-based mini-banking system developed using core Python programming concepts such as functions, conditionals, loops, and dictionaries.
It simulates basic banking operations including Login, Balance Enquiry, Deposit, Withdraw, Transfer, Mini Statement and Logout.

The system securely handles user accounts using in-memory dictionaries, making it fast and easy to understand. It is ideal for learning data structures, modular programming, and problem-solving.

🎯 Objectives

Create a simple banking management system using Python

Implement secure login authentication

Practice CRUD operations (Create, Read, Update, Delete values)

Demonstrate real-world banking operations (deposit, withdraw, transfer)

Implement modular programming using functions

🧠 System Workflow

👉 User opens application
👉 Enter Account Number & Password (Login Authentication)
👉 If credentials match → Access Main Menu
👉 Select operation (Withdraw / Deposit / Transfer / Balance / Mini Statement / Logout)
👉 System processes and updates user account details
👉 Display updated values and return to main menu
👉 Logout ends program safely

🧰 Technologies & Tools Used
Component	Description
Language	Python
Storage	Dictionaries (in-memory database)
Programming Concepts	Functions, Loops, Conditionals, Dictionaries
IDE / Tools	VS Code / PyCharm / IDLE
OS Support	Windows / Linux / MacOS
External Libraries	None required (Pure Python program)
🏗 Data Storage Structure
📍 Account Table
accounts_table = { account_number : password }

📍 Users Table
users_table = { account_number : [balance, Name, Email] }


Example Data:

123 : [1000, "Srinu Babu", "srinubabu@gmail.com"]
1235 : [500, "Siva", "siva@gmail.com"]

✨ Features Implemented
Feature	Description
Login authentication	Validates account number & password
Withdraw money	Deduct balance after checking availability
Deposit amount	Adds amount to account
Balance enquiry	Displays current user balance
Transfer money	Send money between accounts
Mini statement	Placeholder for transaction history
Logout	Safely exits banking session
💡 Key Programming Concepts Used
Concept	Explanation
Functions	Each operation handled separately
Dictionaries	Store and update user data
Loop (while)	Keeps program running till logout
Conditional statements	Decision-making flow
Input handling	Read user data from console
Modularity	Separates logic into reusable components
🔐 Authentication Logic

Checks if account exists in accounts_table

Validates password correctness

Returns True/False for login control

Prevents unauthorized access

🏦 Real-World Applications / Uses

Bank employee training systems

ATM machine operation simulation

Mini project for B.Tech / Diploma students

Python programming skill assessment

Foundation for web-based banking apps

🚀 Future Improvements
Enhancement	Benefit
Store data in MySQL / SQLite	Permanent database
Transaction history storage	Mini statement enhancement
GUI interface with Tkinter	User-friendly display
OTP / Email authentication	More security
Loan & FD calculator	Extended financial services
Mobile app using Kivy / Flutter	Real deployment
📌 Conclusion

The Bank Application project demonstrates strong understanding of Python fundamentals, real-world problem solving, and modular system design.
It is scalable, easy to understand, and can be extended into a full-fledged banking management application.
