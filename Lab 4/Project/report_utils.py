# report_utils.py
import borrowing_utils

def generate_book_summary(book_id):
    """
    Generates a report of how many times a specific book has been borrowed
    per branch using an inner function.
    """
    # Verify book exists first
    book_exists = any(b['id'] == book_id for b in borrowing_utils.books)
    if not book_exists:
        raise ValueError(f"Book ID {book_id} not found in library.")

    # Inner function to compute frequencies
    def branch_counter(borrow_list, target_book_id):
        counts = {}
        for record in borrow_list:
            if record['book_id'] == target_book_id:
                branch = record['branch']
                counts[branch] = counts.get(branch, 0) + 1
        return counts

    # Execution
    summary = branch_counter(borrowing_utils.borrowings, book_id)
    return summary