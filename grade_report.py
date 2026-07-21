#!/usr/bin/env python3
"""
Grade Report Generator
Processes student marks and generates a comprehensive class report
"""

def calculate_grade(average):
    """Determine grade based on average score"""
    if average >= 90:
        return 'A'
    elif average >= 80:
        return 'B'
    elif average >= 70:
        return 'C'
    elif average >= 60:
        return 'D'
    else:
        return 'F'

def determine_status(grade):
    """Determine pass/fail status based on grade"""
    if grade in ['A', 'B', 'C', 'D']:
        return 'Pass'
    else:
        return 'Fail'

def main():
    # Store at least 5 students as a list of dictionaries
    students = [
        {'name': 'Thabo Moloi', 'maths': 85, 'english': 92, 'science': 78},
        {'name': 'Naledi Nkosi', 'maths': 72, 'english': 68, 'science': 75},
        {'name': 'Kamogelo Nku', 'maths': 95, 'english': 88, 'science': 91},
        {'name': 'Sipho Moses', 'maths': 58, 'english': 62, 'science': 55},
        {'name': 'Vusimusi Ncube', 'maths': 76, 'english': 81, 'science': 79},
        {'name': 'Katlego Mokoena', 'maths': 88, 'english': 84, 'science': 90},
        {'name': 'Joseph Diary', 'maths': 65, 'english': 70, 'science': 68}
    ]

    # Build results list
    results = []
    total_averages = 0
    all_marks = []

    print("=" * 60)
    print("STUDENT GRADE REPORT".center(60))
    print("=" * 60)
    print()

    # Process each student using a for loop
    for student in students:
        # Calculate average
        average = (student['maths'] + student['english'] + student['science']) / 3
        
        # Apply grade logic
        grade = calculate_grade(average)
        status = determine_status(grade)
        
        # Create result dictionary
        result = {
            'name': student['name'],
            'average': average,
            'grade': grade,
            'status': status
        }
        results.append(result)
        
        # Accumulate for class statistics
        total_averages += average
        all_marks.extend([student['maths'], student['english'], student['science']])

    # Calculate class statistics
    class_average = total_averages / len(students)
    highest_mark = max(all_marks)
    lowest_mark = min(all_marks)

    # Display individual results
    print("INDIVIDUAL STUDENT RESULTS".center(60))
    print("-" * 60)
    print(f"{'Name':<20} {'Average':<10} {'Grade':<8} {'Status':<10}")
    print("-" * 60)
    
    for result in results:
        print(f"{result['name']:<20} {result['average']:>6.1f}    {result['grade']:>4}     {result['status']:<10}")
    
    print()
    print("=" * 60)
    print("CLASS STATISTICS".center(60))
    print("=" * 60)
    print(f"Number of Students: {len(students)}")
    print(f"Class Average: {class_average:.2f}")
    print(f"Highest Mark: {highest_mark}")
    print(f"Lowest Mark: {lowest_mark}")
    print()
    print("-" * 60)
    print("GRADE DISTRIBUTION")
    print("-" * 60)
    
    # Count grade distribution
    grade_counts = {'A': 0, 'B': 0, 'C': 0, 'D': 0, 'F': 0}
    for result in results:
        grade_counts[result['grade']] += 1
    
    for grade in ['A', 'B', 'C', 'D', 'F']:
        count = grade_counts[grade]
        percentage = (count / len(students)) * 100
        bar = '█' * int(percentage / 5)  # Simple visual bar
        print(f"{grade}: {count} student(s) ({percentage:.1f}%) {bar}")

    # Search functionality using a while loop
    print()
    print("=" * 60)
    print("STUDENT SEARCH".center(60))
    print("=" * 60)
    
    while True:
        search_name = input("\nEnter a student name to search (or 'quit' to exit): ").strip()
        
        # Exit condition
        if search_name.lower() == 'quit':
            print("Exiting search. Goodbye!")
            break
        
        # Search for student
        found = False
        for result in results:
            if result['name'].lower() == search_name.lower():
                print(f"\nStudent Found!")
                print(f"Name: {result['name']}")
                print(f"Average: {result['average']:.2f}")
                print(f"Grade: {result['grade']}")
                print(f"Status: {result['status']}")
                found = True
                break
        
        if not found:
            print(f"\nStudent '{search_name}' not found. Please try again.")
            # Demonstrate continue - skip the rest of loop iteration
            continue
        
        # If student was found, ask if they want to search again
        print("\n" + "-" * 40)
        search_again = input("Search for another student? (yes/no): ").strip().lower()
        if search_again not in ['yes', 'y']:
            print("Exiting search. Goodbye!")
            break

if __name__ == "__main__":
    main()