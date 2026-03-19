# 📚 Simple Library Management System (OOP Python)
This project is a terminal-based Library Management System built using Python. It demonstrates the core principles of Object-Oriented Programming (OOP) to manage different types of reading materials like Novels and Magazines.

## 🚀 Key Features
Encapsulation: Uses private attributes (__judul, __status) with @property getters and setters to ensure data security and controlled access.

Inheritance: A base Book class provides shared functionality, while Novel and Magazine classes extend it with unique attributes (Genre and Edition).

Polymorphism: A unified pinjam() method that behaves differently based on the object type, and a global catalog function that processes all book types interchangeably.

State Management: Smart borrowing logic that prevents a book from being borrowed twice and tracks its availability in real-time.

## 🛠️ Tech Stack
Language: Python 3.x

Concepts: OOP (Inheritance, Encapsulation, Polymorphism), F-String Formatting, List Iteration.

## 📋 How it Works
The system initializes a collection of books (Novels and Magazines).

Users can trigger the .pinjam() (borrow) action.

The system checks the status; if "Tersedia" (Available), it updates to "Dipinjam" (Borrowed).

A formatted catalog table displays the final state of all library items.
