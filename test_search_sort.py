"""
Test Script: Searching and Sorting Algorithms
Tests Linear Search, Binary Search, Bubble Sort, and Insertion Sort.

Student: PATEL RUDRAKUMAR BRIJESHBHAI (ADT26COMM0728)
"""

from data.sample_data import books
from library.search_sort import (
    linear_search_books,
    binary_search_books_by_id,
    bubble_sort_books,
    insertion_sort_books
)

print("=" * 60)
print("TESTING SEARCHING AND SORTING ALGORITHMS")
print("=" * 60)

# 1. Linear Search Tests
print("\n--- LINEAR SEARCH ---")
print("1. Searching by title substring 'Algorithms':")
matches, comps = linear_search_books(books, "Algorithms", field="title")
print(f"Found {len(matches)} matches in {comps} comparisons.")
for m in matches:
    print(f"  * {m['title']} by {m['author']}")
assert len(matches) >= 1

print("\n2. Searching by author 'Robert C. Martin':")
matches_author, _ = linear_search_books(books, "Martin", field="author")
assert len(matches_author) >= 1
print(f"  * Found: {matches_author[0]['title']}")

print("\n3. Searching for non-existent keyword 'NonExistentBookXYZ':")
matches_empty, comps_empty = linear_search_books(books, "NonExistentBookXYZ", field="title")
print(f"Matches: {len(matches_empty)} ({comps_empty} comparisons)")
assert len(matches_empty) == 0

# 2. Binary Search Tests
print("\n--- BINARY SEARCH ---")
# Precondition: list must be sorted by ID
sorted_by_id, _, _ = bubble_sort_books(books, key="id")

print("1. Binary search for Book ID 105 (Present):")
found, steps, comps = binary_search_books_by_id(sorted_by_id, 105)
print(f"Comparisons: {comps}")
for s in steps:
    print(f"  {s}")
assert found is not None and found["id"] == 105

print("\n2. Binary search for Book ID 999 (Absent):")
not_found, steps2, comps2 = binary_search_books_by_id(sorted_by_id, 999)
print(f"Comparisons: {comps2}")
assert not_found is None

# 3. Bubble Sort Tests
print("\n--- BUBBLE SORT ---")
print("Sorting books by Title alphabetically...")
sorted_by_title, swaps, comps = bubble_sort_books(books, key="title")
print(f"Bubble Sort Completed: {swaps} swaps, {comps} comparisons.")
for b in sorted_by_title[:5]:
    print(f"  * {b['title']}")
# Verify sorted property
titles = [b["title"].lower() for b in sorted_by_title]
assert titles == sorted(titles), "Bubble sort by title failed!"

print("\nSorting books by Publication Year chronologically...")
sorted_by_year, swaps_y, comps_y = bubble_sort_books(books, key="year")
print(f"Bubble Sort by Year Completed: {swaps_y} swaps, {comps_y} comparisons.")
years = [b["year"] for b in sorted_by_year]
assert years == sorted(years), "Bubble sort by year failed!"

# 4. Insertion Sort Tests
print("\n--- INSERTION SORT ---")
print("Sorting books by Author alphabetically...")
sorted_by_author, shifts, comps_ins = insertion_sort_books(books, key="author")
print(f"Insertion Sort Completed: {shifts} shifts, {comps_ins} comparisons.")
for b in sorted_by_author[:5]:
    print(f"  * {b['author']} -> '{b['title']}'")
authors = [b["author"].lower() for b in sorted_by_author]
assert authors == sorted(authors), "Insertion sort by author failed!"

print("\nAll Searching and Sorting tests passed successfully!\n")
