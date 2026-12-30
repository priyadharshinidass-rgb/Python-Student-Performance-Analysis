
from analysis import (
    load_student_data,
    calculate_marks,
    get_top_students,
    get_subject_average,
    get_highest_marks,
    get_lowest_marks,
    get_result_summary,
    get_class_average,
    save_report
)


def main():

    try:
        print("\n===================================")
        print(" STUDENT PERFORMANCE ANALYSIS")
        print("===================================")

        # 1. Load student data
        df = load_student_data("data/students.csv")

        print("\nTotal Students:", len(df))

        # 2. Calculate marks
        df = calculate_marks(df)

        print("\n========== STUDENT REPORT ==========")
        print(df.to_string(index=False))

        # 3. Top 3 students
        print("\n========== TOP 3 STUDENTS ==========")

        top_students = get_top_students(df)

        print(
            top_students[
                ["Name", "Total", "Percentage"]
            ].to_string(index=False)
        )

        # 4. Subject averages
        print("\n========== SUBJECT AVERAGE ==========")
        print(get_subject_average(df).to_string())

        # 5. Highest marks
        print("\n========== HIGHEST MARKS ==========")
        print(get_highest_marks(df).to_string())

        # 6. Lowest marks
        print("\n========== LOWEST MARKS ==========")
        print(get_lowest_marks(df).to_string())

        # 7. Pass and fail summary
        print("\n========== RESULT SUMMARY ==========")
        print(get_result_summary(df).to_string())

        # 8. Class average
        print("\nClass Average:", get_class_average(df), "%")

        # 9. Save report
        report_path = save_report(
            df,
            "output/student_report.csv"
        )

        print("\nReport saved:", report_path)

        print("\nApplication completed successfully!")

    except FileNotFoundError as error:
        print("\nFILE ERROR:", error)

    except ValueError as error:
        print("\nDATA VALIDATION ERROR:", error)

    except PermissionError:
        print("\nERROR: Please close the output CSV file and try again.")

    except Exception as error:
        print("\nUNEXPECTED ERROR:", error)


if __name__ == "__main__":
    main()
