# borrowing_utils.py
import logging
import csv

# --- CUSTOM EXCEPTIONS [cite: 58-62] ---
class BranchMismatchError(Exception):
    """Raised when book is not available in the requested branch."""
    pass

class DuplicateBorrowError(Exception):
    """Raised when a member borrows the same book twice."""
    pass

class BorrowingNotFoundError(Exception):
    """Raised when a return is attempted for a non-existent record."""
    pass

class InvalidEntityError(Exception):
    """Raised when member_id or book_id is invalid."""
    pass

# --- SHARED DATASETS ---
members = [
    {"id": 201, "name": "Nisali Perera", "age": 21, "branch": "Central"},
    {"id": 202, "name": "Chamod Silva", "age": 34, "branch": "West"},
    {"id": 203, "name": "Ishani Fernando", "age": 28, "branch": "Central"},
    {"id": 204, "name": "Kasun Jayawardena", "age": 19, "branch": "South"},
    {"id": 205, "name": "Tharuka Bandara", "age": 42, "branch": "East"},
    {"id": 206, "name": "Malithi Abeysekera", "age": 37, "branch": "West"},
    {"id": 207, "name": "Ravindu Wickramasinghe", "age": 25, "branch": "South"},
    {"id": 208, "name": "Sithmi Gunaratne", "age": 31, "branch": "Central"},
    {"id": 209, "name": "Dulani Rajapaksha", "age": 45, "branch": "East"},
    {"id": 210, "name": "Shehan Wijeratne", "age": 23, "branch": "Central"}
]

books = [
    {"id": "B001", "title": "Python for AI", "category": "Technology", "branches": ["Central"]},
    {"id": "B002", "title": "Data Science Essentials", "category": "Technology", "branches": ["West", "South"]},
    {"id": "B003", "title": "Human Biology", "category": "Science", "branches": ["East", "Central"]},
    {"id": "B004", "title": "World History", "category": "Arts", "branches": ["West", "South"]},
    {"id": "B005", "title": "Modern Economics", "category": "Commerce", "branches": ["South"]},
    {"id": "B006", "title": "General Knowledge Handbook", "category": "Reference", "branches": ["Central", "East", "West"]}
]

borrowings = [
    {"member_id": 201, "book_id": "B001", "date": "2025-08-20", "branch": "Central"},
    {"member_id": 202, "book_id": "B002", "date": "2025-08-21", "branch": "West"},
    {"member_id": 203, "book_id": "B003", "date": "2025-08-20", "branch": "Central"},
    {"member_id": 204, "book_id": "B005", "date": "2025-08-22", "branch": "South"},
    {"member_id": 205, "book_id": "B003", "date": "2025-08-22", "branch": "East"}
]

# [cite_start]--- TASK 7: DECORATOR [cite: 83-90] ---
def validate_input(func):
    """Decorator to validate member_id and book_id exist."""
    def wrapper(member_id, book_id, *args, **kwargs):
        # Check Member ID
        member_exists = any(m['id'] == member_id for m in members)
        if not member_exists:
            raise InvalidEntityError(f"Member ID {member_id} not found.")
        
        # Check Book ID
        book_exists = any(b['id'] == book_id for b in books)
        if not book_exists:
            raise InvalidEntityError(f"Book ID {book_id} not found.")
        
        return func(member_id, book_id, *args, **kwargs)
    return wrapper

# [cite_start]--- TASK 2: BORROW BOOK FUNCTION [cite: 49-56] ---
@validate_input
def borrow_book(member_id, book_id, date, branch):
    # 1. Check for Duplicate Borrowing
    for record in borrowings:
        if record['member_id'] == member_id and record['book_id'] == book_id:
            msg = f"Duplicate borrow attempt: Member {member_id} already has Book {book_id}"
            logging.warning(msg)
            raise DuplicateBorrowError(msg)

    # 2. Check Branch Availability
    book = next((b for b in books if b['id'] == book_id), None)
    
    if branch not in book['branches']:
        msg = f"Book {book_id} is not available in {branch} branch."
        logging.warning(msg)
        raise BranchMismatchError(msg)

    # 3. Process Borrowing
    new_record = {
        "member_id": member_id,
        "book_id": book_id,
        "date": date,
        "branch": branch
    }
    borrowings.append(new_record)
    logging.info(f"Book {book_id} borrowed by Member {member_id} at {branch}.")
    print(f"Success: '{book['title']}' borrowed.")

# [cite_start]--- TASK 5: RETURN BOOK FUNCTION [cite: 75-78] ---
@validate_input
def return_book(member_id, book_id):
    global borrowings
    # Find the record
    record_to_remove = None
    for record in borrowings:
        if record['member_id'] == member_id and record['book_id'] == book_id:
            record_to_remove = record
            break
            
    if record_to_remove:
        borrowings.remove(record_to_remove)
        logging.info(f"Book {book_id} returned by Member {member_id}.")
        print(f"Success: Book {book_id} returned.")
    else:
        msg = f"Return failed: No record found for Member {member_id} borrowing Book {book_id}."
        logging.warning(msg)
        raise BorrowingNotFoundError(msg)

# [cite_start]--- TASK 4: SAVE BORROWINGS [cite: 66-74] ---
def save_borrowings(filename):
    try:
        # Construct path to output folder
        filepath = f"output/{filename}"
        
        with open(filepath, mode='w', newline='') as file:
            writer = csv.writer(file)
            # Write Header
            writer.writerow(["member_id", "book_id", "date", "branch"])
            # Write Data
            for record in borrowings:
                writer.writerow([record['member_id'], record['book_id'], record['date'], record['branch']])
        
        logging.info(f"Data successfully saved to {filepath}")
        print(f"Data saved to {filepath}")

    except FileNotFoundError:
        logging.error("Output directory not found.")
        print("Error: Output directory not found.")
    except PermissionError:
        logging.error("Permission denied when writing to file.")
        print("Error: Permission denied.")