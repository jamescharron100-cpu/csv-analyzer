import csv


def read_lines(filename):
    """Read a CSV file and return its rows as lists using csv.reader for robustness."""
    lines = []

    try:
        with open(filename, "r", newline="") as file:
            reader = csv.reader(file)
            for row in reader:
                if not row:
                    continue
                lines.append(row)
        return lines

    except FileNotFoundError:
        print(f"File not found: {filename}")
        return []


def write_csv(filename, headers, rows):
    """Write headers and rows to a CSV file and return whether it succeeded."""
    try:
        with open(filename, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(headers)
            writer.writerows(rows)
        return True
    except OSError:
        return False
