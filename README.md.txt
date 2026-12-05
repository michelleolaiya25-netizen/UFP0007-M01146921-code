UFP0007 Software Development Project

Module: UFP0007 Fundamentals of Computing and Software Development
Option chosen: Option B: Lab Equipment Loans

About
A command-line Python program that keeps track of lab equipment that students borrow (laptops and Arduino kits). 
You can add, lend, view, serach and return items and see which loans are overdue. Data is saved to a csv file and loaded again when program starts.

Menu 
Option | What it does
1.     | Add equipment
2.     | View all equipment
3.     | Search equipment by id or part of the name
4.     | Update an item's name and RAM/ number of componenets
5.     | Lend an Item
6.     | Return an item
7.     | Show overdue loans
8.     | View current loans
9.     | Save equipment to the csv file
0.     | Exit (saves automatically)
Note: Laptops can be borrowed for 8days, Arduino kits for 14days. An item is overdue when today is after its duedate.

Classes
LabEquipment: parent class(id, name, borrower, collected date, due date)
Laptop: child class(adds RAM)
ArduinoKit: child class(adds number of components)

How to run
Install Python 3 (no other libraries are needed; only the standard library is used).
Download or clone this repository and open a terminal in its folder.
Run:
Follow the menu on screen and select the option of your choice from 0 to 9. Choose the exit (0) option to quit.