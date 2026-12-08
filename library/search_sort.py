"""
Searching and Sorting Algorithms for Digital Library System.
Implements Linear Search, Binary Search, Bubble Sort, and Insertion Sort.

Student: PATEL RUDRAKUMAR BRIJESHBHAI (ADT26COMM0728)
"""


# ==============================================================================
# SEARCHING ALGORITHMS
# ==============================================================================

def linear_search_books(books_list, query, field="title"):
    """
    Search books list sequentially by a specified field using Linear Search.
    O(n) time complexity.
    
    :param books_list: List of book dictionaries
    :param query: Search keyword (string or int)
    :param field: "title", "author", "category", "isbn", or "id"
    :return: (matches_list, comparisons_count)
    """
    matches = []
    comparisons = 0
    query_str = str(query).strip().lower()

    for book in books_list:
        comparisons += 1
        val = book.get(field)
        if val is None:
            continue

        if field == "id":
            if str(val) == query_str:
                matches.append(book)
        else:
            if query_str in str(val).lower():
                matches.append(book)

    return matches, comparisons


def binary_search_books_by_id(sorted_books, target_id):
    """
    Find a book by ID using Binary Search algorithm on a sorted list.
    Precondition: sorted_books must be sorted by 'id' in ascending order.
    O(log n) time complexity.
    
    :param sorted_books: List of book dicts sorted by 'id'
    :param target_id: Integer book ID to find
    :return: (found_book_dict_or_None, steps_log, comparisons_count)
    """
    low = 0
    high = len(sorted_books) - 1
    comparisons = 0
    steps = []

    try:
        target_id = int(target_id)
    except ValueError:
        return None, ["Invalid target ID: Must be an integer."], 0

    while low <= high:
        comparisons += 1
        mid = (low + high) // 2
        mid_id = sorted_books[mid]["id"]

        steps.append(f"Step {comparisons}: low={low} (ID {sorted_books[low]['id']}), "
                     f"mid={mid} (ID {mid_id}), high={high} (ID {sorted_books[high]['id']})")

        if mid_id == target_id:
            steps.append(f"Match found at index {mid} after {comparisons} comparisons!")
            return sorted_books[mid], steps, comparisons
        elif mid_id < target_id:
            low = mid + 1
        else:
            high = mid - 1

    steps.append(f"Target ID {target_id} not found after {comparisons} comparisons.")
    return None, steps, comparisons


# ==============================================================================
# SORTING ALGORITHMS
# ==============================================================================

def bubble_sort_books(books_list, key="title"):
    """
    Sort a copy of the books list using Bubble Sort algorithm.
    Compares adjacent elements and swaps them if in wrong order.
    O(n^2) time complexity.
    
    :param books_list: Original list of books (not mutated)
    :param key: "title", "year", or "id"
    :return: (sorted_books, swaps_count, comparisons_count)
    """
    result = [dict(b) for b in books_list]
    n = len(result)
    swaps = 0
    comparisons = 0

    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            comparisons += 1
            val_a = result[j].get(key)
            val_b = result[j + 1].get(key)

            # Handle case-insensitive comparison for strings
            if isinstance(val_a, str):
                val_a = val_a.lower()
            if isinstance(val_b, str):
                val_b = val_b.lower()

            if val_a > val_b:
                result[j], result[j + 1] = result[j + 1], result[j]
                swaps += 1
                swapped = True

        if not swapped:
            # Array is already sorted; early exit optimization
            break

    return result, swaps, comparisons


def insertion_sort_books(books_list, key="author"):
    """
    Sort a copy of the books list using Insertion Sort algorithm.
    Builds the sorted array one item at a time by inserting elements into place.
    O(n^2) time complexity.
    
    :param books_list: Original list of books (not mutated)
    :param key: "author" or "category"
    :return: (sorted_books, shifts_count, comparisons_count)
    """
    result = [dict(b) for b in books_list]
    n = len(result)
    shifts = 0
    comparisons = 0

    for i in range(1, n):
        current_book = result[i]
        key_val = current_book.get(key)
        key_val_comp = key_val.lower() if isinstance(key_val, str) else key_val
        j = i - 1

        while j >= 0:
            comparisons += 1
            prev_val = result[j].get(key)
            prev_val_comp = prev_val.lower() if isinstance(prev_val, str) else prev_val

            if prev_val_comp > key_val_comp:
                result[j + 1] = result[j]
                shifts += 1
                j -= 1
            else:
                break

        result[j + 1] = current_book

    return result, shifts, comparisons
