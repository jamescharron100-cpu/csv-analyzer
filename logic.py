def get_column_index(headers, column_name):
    """Return the index of a column name (case-insensitive), or None if not found."""
    column_name = column_name.lower()
    headers_lower = [h.lower() for h in headers]

    if column_name not in headers_lower:
        return None

    return headers_lower.index(column_name)


def get_preview_rows(rows, preview_count):
    """Return the first preview_count rows without going out of bounds."""
    preview_rows = []
    for i in range(min(preview_count, len(rows))):
        preview_rows.append(rows[i])
    return preview_rows


def analyze_column(headers, rows, column_name):
    """Analyze one column and return either numeric stats or text frequencies."""
    column_index = get_column_index(headers, column_name)
    if column_index is None:
        return None

    values = []
    for row in rows:
        values.append(row[column_index])

    numeric_values = []
    text_values = {}
    for value in values:
        try:
            numeric_values.append(float(value))
        except ValueError:
            text_values[value] = 1 + text_values.get(value, 0)

    if numeric_values:
        sum_val = sum(numeric_values)
        count_val = len(numeric_values)
        avg_val = sum_val / count_val
        min_val, max_val = numeric_values[0], numeric_values[0]

        for value in numeric_values:
            min_val = min(min_val, value)
            max_val = max(max_val, value)

        return {
            "type": "numeric",
            "min": min_val,
            "max": max_val,
            "avg": avg_val,
            "sum": sum_val,
            "count": count_val,
        }
    else:
        return {
            "type": "text",
            "unique_count": len(text_values),
            "value_counts": text_values,
        }


def filter_rows(headers, rows, column_name, target_value, operator=None):
    """Return rows matching a text value or numeric comparison for one column."""
    column_index = get_column_index(headers, column_name)
    if column_index is None:
        return None

    is_numeric_column = True
    for row in rows:
        try:
            float(row[column_index])
        except ValueError:
            is_numeric_column = False
            break

    filtered_rows = []
    if is_numeric_column:
        try:
            numeric_target = float(target_value)
        except ValueError:
            return []

        for row in rows:
            row_value = float(row[column_index])

            if operator == "=" and row_value == numeric_target:
                filtered_rows.append(row)
            elif operator == ">" and row_value > numeric_target:
                filtered_rows.append(row)
            elif operator == "<" and row_value < numeric_target:
                filtered_rows.append(row)
            elif operator == ">=" and row_value >= numeric_target:
                filtered_rows.append(row)
            elif operator == "<=" and row_value <= numeric_target:
                filtered_rows.append(row)
    else:
        for row in rows:
            row_value = row[column_index]
            if row_value.lower() == target_value.lower():
                filtered_rows.append(row)

    return filtered_rows


def sort_rows(headers, rows, column_name, descending=False):
    """Return a sorted copy of rows using either numeric or text ordering."""
    column_index = get_column_index(headers, column_name)
    if column_index is None:
        return None

    is_numeric_column = True
    for row in rows:
        try:
            float(row[column_index])
        except ValueError:
            is_numeric_column = False
            break

    if is_numeric_column:
        sorted_rows = sorted(rows, key=lambda row: float(row[column_index]), reverse=descending)
    else:
        sorted_rows = sorted(rows, key=lambda row: row[column_index].lower(), reverse=descending)

    return sorted_rows