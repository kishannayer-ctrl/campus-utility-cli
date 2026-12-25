from attendance import check_attendance
from sgpa import calculate_sgpa
from internals import check_cie_eligibility


def main():
    while True:
        print("\n=== Campus Utility & Grade Calculator ===")
        print("1. Attendance Shortage Predictor")
        print("2. SGPA Calculator")
        print("3. CIE Eligibility Checker")
        print("4. Exit")
        choice = input("Select an option (1-4): ").strip()

        if choice == "1":
            attended = int(input("Classes attended: "))
            total = int(input("Total classes held: "))
            print(check_attendance(attended, total))
        elif choice == "2":
            n = int(input("Number of subjects: "))
            credits, grade_points = [], []
            for i in range(1, n + 1):
                c = float(input(f"Subject {i} credits: "))
                gp = float(input(f"Subject {i} grade point (0-10): "))
                credits.append(c)
                grade_points.append(gp)
            print(f"SGPA: {calculate_sgpa(credits, grade_points):.2f}")
        elif choice == "3":
            score = float(input("Enter CIE score (out of 50): "))
            print(check_cie_eligibility(score))
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 1-4.")


if __name__ == "__main__":
    main()