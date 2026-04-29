# main.py
import logging
import borrowing_utils
import report_utils

# --- CONFIGURATION ---
logging.basicConfig(
    filename='logs/system.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

# --- TASK 1: Enhanced Member Filtering ---
def filter_members(members_list, branch=None, age_threshold=None):
    filtered_list = members_list
    def filter_by_clinic(m_list, b):
        return [m for m in m_list if m["branch"] == b]
    def filter_by_age(m_list, a):
        return [m for m in m_list if m["age"] >= a]

    if branch:
        filtered_list = filter_by_clinic(filtered_list, branch)
    if age_threshold:
        filtered_list = filter_by_age(filtered_list, age_threshold)
    return filtered_list

# --- MAIN EXECUTION FLOW ---
if __name__ == "__main__":
    print("--- 1. Testing Member Filter ---")
    central_members = filter_members(borrowing_utils.members, branch="Central", age_threshold=25)
    for m in central_members:
        print(f"Found: {m['name']} ({m['age']})")

    print("\n--- 2. Testing Exception-Rich Booking System ---")
    test_cases = [
        (201, "B006", "2025-08-25", "Central"), # Success
        (202, "B001", "2025-08-26", "South"),   # Branch Mismatch
        (999, "B001", "2025-08-27", "Central"), # Invalid Member
        (201, "B001", "2025-08-20", "Central")  # Duplicate
    ]

    for m_id, b_id, date, branch in test_cases:
        print(f"\nAttempting to borrow Book {b_id} for Member {m_id} at {branch}...")
        try:
            borrowing_utils.borrow_book(m_id, b_id, date, branch)
        except borrowing_utils.BranchMismatchError as e:
            print(f"Error Caught: {e}")
            logging.error(f"Branch Mismatch: {e}")
        except borrowing_utils.DuplicateBorrowError as e:
            print(f"Error Caught: {e}")
            logging.error(f"Duplicate Borrow: {e}")
        except borrowing_utils.InvalidEntityError as e:
            print(f"Error Caught: {e}")
            logging.error(f"Validation Error: {e}")
        except Exception as e:
            print(f"Unexpected Error: {e}")
            logging.error(f"Unexpected Error: {e}")
        finally:
            logging.info("Borrowing Attempt Completed")

    print("\n--- 3. Testing Return Book ---")
    try:
        # Return the book we just successfully borrowed (B006 from Member 201)
        borrowing_utils.return_book(201, "B006")
        
        # Try to return it again (Should fail)
        borrowing_utils.return_book(201, "B006")
    except borrowing_utils.BorrowingNotFoundError as e:
        print(f"Error Caught: {e}")
        logging.error(f"Return Error: {e}")

    print("\n--- 4. Testing Report Generation ---")
    try:
        # Get summary for "Human Biology" (B003)
        summary = report_utils.generate_book_summary("B003")
        print(f"Borrowing Summary for B003: {summary}")
        
        # Try invalid book
        report_utils.generate_book_summary("B999")
    except ValueError as e:
        print(f"Report Error Caught: {e}")
        logging.error(f"Report Generation Error: {e}")

    print("\n--- 5. Saving Data ---")
    borrowing_utils.save_borrowings("borrowings.csv")