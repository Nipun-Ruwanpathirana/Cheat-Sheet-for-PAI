==============================================================================
M.Sc. in Artificial Intelligence - IT5042 Programming for AI
Self-Learning Task 4: Modular Scheduling & Borrowing System
==============================================================================

PROJECT OVERVIEW
-----------------
This project implements a modular Python system for managing clinic/library 
schedules and resource borrowing. It demonstrates the use of advanced Python 
concepts including:
- Nested functions for filtering data.
- Custom Exception handling for robust error management.
- Decorators for input validation.
- The logging module for tracking system events.

PROJECT STRUCTURE
-----------------
The project is organized into the following modules and directories:

1. main.py
   - The entry point of the application.
   - It runs a series of test cases to demonstrate member filtering, borrowing 
     books, handling errors, returning books, and generating reports.

2. borrowing_utils.py
   - Contains the core datasets (members, books, borrowings).
   - Defines custom exception classes (e.g., BranchMismatchError, DuplicateBorrowError).
   - Implements the primary logic for borrowing and returning items.
   - Includes the @validate_input decorator to ensure ID validity.

3. report_utils.py
   - Handles the generation of administrative reports.
   - Uses an inner function `branch_counter` to calculate borrowing statistics 
     per branch.

4. logs/system.log
   - Automatically generated log file.
   - Records all successful transactions, warnings (like duplicate attempts), 
     and errors for audit purposes.

5. output/borrowings.csv
   - The final output file where the updated borrowing records are saved.
   - This file is generated/updated automatically when the program finishes.

HOW TO RUN
----------
1. Ensure you have Python installed (Standard Library only, no external packages required).
2. Navigate to the project directory in your terminal.
3. Run the following command:

   python main.py

4. Check the console for the test output, the 'logs' folder for the log file, 
   and the 'output' folder for the CSV file.

==============================================================================
Student Name: Nipun Ruwanpathirana          
Student ID:   MS26916880
Date:         2026-02-21
==============================================================================