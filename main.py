import os
from storage import read_lines, write_csv
from logic import get_preview_rows, analyze_column, filter_rows, sort_rows


def print_available_columns(headers):
    """Print the available column names in a compact, readable format."""
    print("\nAvailable Columns:")
    print("------------------")
    print(" | ".join(headers))


def print_rows_table(headers, rows):
    """Print rows in a simple aligned table format for terminal output."""
    if not rows:
        return

    widths = []
    for i, header in enumerate(headers):
        max_width = len(str(header))
        for row in rows:
            max_width = max(max_width, len(str(row[i])))
        widths.append(max_width)

    header_line = " | ".join(str(headers[i]).ljust(widths[i]) for i in range(len(headers)))
    separator_line = "-+-".join("-" * widths[i] for i in range(len(headers)))

    print(header_line)
    print(separator_line)

    for row in rows:
        row_line = " | ".join(str(row[i]).ljust(widths[i]) for i in range(len(row)))
        print(row_line)


def main():
    """Run the CSV Analyzer command-line interface."""
    base_dir = os.path.dirname(__file__)
    default_file = os.path.join(base_dir, "sample_data", "sales.csv")
    file_path = input("Enter CSV file path (press Enter for sample_data/sales.csv): ").strip()
    if not file_path:
        file_name = default_file
    else:
        file_name = file_path

    lines = read_lines(file_name)
    if not lines:
        print("Unable to load CSV file. Check the file path or file contents.")
        return

    headers = lines[0]
    rows = lines[1:]

    while True:
        print("\nCSV Analyzer")
        print("------------")
        print("1. Show summary")
        print("2. Preview rows")
        print("3. Analyze column")
        print("4. Filter rows")
        print("5. Exit")

        choice = input("Choice: ").strip()
        if choice == '1':
            print("\nSummary:")
            print("--------")
            row_count = len(rows)
            column_count = len(headers)

            print(f"File: {file_name}")
            print(f"Rows: {row_count}")
            print(f"Columns: {column_count}")
            print("Headers:")
            for header in headers:
                print(f"- {header}")

            input("\nPress Enter to return to the menu...")

        elif choice == '2':
            print(f"\nRow count: {len(rows)}")
            preview_input = input("Enter number of rows to preview: ").strip().lower()

            if not preview_input:
                preview_count = 3
            elif preview_input.isdigit():
                preview_count = int(preview_input)
                if preview_count <= 0 or preview_count > len(rows):
                    print(f"Invalid preview size. Enter a number from 1 to {len(rows)}.")
                    input("\nPress Enter to return to the menu...")
                    continue
            else:
                print(f"Invalid preview size. Enter a number from 1 to {len(rows)}.")
                input("\nPress Enter to return to the menu...")
                continue

            warning_threshold = 100
            if preview_count > warning_threshold:
                confirm = input(
                    f"Previewing {preview_count} rows may be slow or cluttered. Continue? (y/n): "
                ).strip().lower()
                if confirm != "y":
                    input("\nPress Enter to return to the menu...")
                    continue

            preview_rows = get_preview_rows(rows, preview_count)
            print(f"\nPreview (showing {len(preview_rows)} of {len(rows)} rows):")
            print("--------")
            print_rows_table(headers, preview_rows)

            input("\nPress Enter to return to the menu...")

        elif choice == '3':
            print_available_columns(headers)

            column_name = input("\nEnter column name: ").strip().lower()
            analyzed_column = analyze_column(headers, rows, column_name)
            if not analyzed_column:
                print("Invalid column name.")
                input("\nPress Enter to return to the menu...")
                continue

            print("\nAnalyze Column:")
            print("---------------")
            print(f"Type: {analyzed_column['type']}")
            if analyzed_column["type"] == "numeric":
                print(f"Count: {analyzed_column['count']}")
                print(f"Min: {analyzed_column['min']:.2f}")
                print(f"Max: {analyzed_column['max']:.2f}")
                print(f"Average: {analyzed_column['avg']:.2f}")
                print(f"Sum: {analyzed_column['sum']:.2f}")

            else:
                print(f"Unique values: {analyzed_column['unique_count']}")
                print("\nMost Common Values:")
                sorted_values = sorted(analyzed_column["value_counts"].items(), key=lambda item: (-item[1], item[0]))
                for value, count in sorted_values:
                    print(f"- {value}: {count}")

            input("\nPress Enter to return to the menu...")

        elif choice == '4':
            print_available_columns(headers)
            column_name = input("\nEnter column name: ").strip().lower()
            analyzed_column = analyze_column(headers, rows, column_name)
            if not analyzed_column:
                print("Invalid column name.")
                input("\nPress Enter to return to the menu...")
                continue

            if analyzed_column["type"] == "numeric":
                operator = input("Enter operator: (=, >, <, >=, <=): ").strip()
                if operator not in ["=", ">", "<", ">=", "<="]:
                    print("Invalid operator.")
                    input("\nPress Enter to return to the menu...")
                    continue

                target_value = input("Enter target value: ").strip()
                filtered_rows = filter_rows(headers, rows, column_name, target_value, operator)
            else:
                value_counts = analyzed_column["value_counts"]
                if analyzed_column["unique_count"] <= 10:
                    print("\nAvailable values:")
                    print("-----------------")
                    sorted_values = sorted(value_counts.keys(), key=lambda value: value.lower())
                    print(" | ".join(sorted_values))

                target_value = input("\nEnter target value: ").strip()
                filtered_rows = filter_rows(headers, rows, column_name, target_value)

            if filtered_rows is None:
                print("Invalid column name.")
                input("\nPress Enter to return to the menu...")
                continue

            if not filtered_rows:
                print("No matching rows found.")
                input("\nPress Enter to return to the menu...")
                continue

            sort_choice = input("Sort results? (y/n): ").strip().lower()
            if sort_choice == "y":
                column_choice = input("Sort by column: ").strip().lower()

                sort_order = input("Sort order (a/d): ").strip().lower()
                if sort_order not in ["a", "d", "asc", "desc", "ascending", "descending"]:
                    print("Invalid sort order.")
                    input("\nPress Enter to return to the menu...")
                    continue

                descending = sort_order in ["d", "desc", "descending"]
                sorted_rows = sort_rows(headers, filtered_rows, column_choice, descending)
                if sorted_rows is None:
                    print("Invalid sort column.")
                    input("\nPress Enter to return to the menu...")
                    continue

                filtered_rows = sorted_rows
            print("\nFiltered Rows:")
            print("--------------")
            print(f"Column: {column_name}")

            if analyzed_column["type"] == "numeric":
                print(f"Operator: {operator}")

            print(f"Target: {target_value}")
            print(f"Matches found: {len(filtered_rows)}\n")

            print_rows_table(headers, filtered_rows)

            write_choice = input("Export filtered results to CSV? (y/n): ").strip().lower()
            if write_choice == "y":
                output_filename = input("Enter your output filename (without extension is fine): ").strip()

                if not output_filename.endswith(".csv"):
                    output_filename += ".csv"

                if write_csv(output_filename, headers, filtered_rows):
                    print(f"Export successful! Saved as {output_filename}")
                    print(f"Location: {os.path.abspath(output_filename)}")
                else:
                    print("Export failed.")

            input("\nPress Enter to return to the menu...")

        elif choice == '5':
            break
        else:
            print("Invalid choice. Enter 1, 2, 3, 4, or 5.")
            input("\nPress Enter to return to the menu...")


if __name__ == "__main__":
    main()