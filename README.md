# 📊 CSV Analyzer

A simple, interactive command-line tool for exploring and analyzing CSV files.

Built to practice core Python concepts like file handling, data processing, and clean CLI design — while still being genuinely useful.

---

## 🚀 Features

- 📄 Load any CSV file (or use built-in sample data)
- 📊 View dataset summary (rows, columns, headers)
- 👀 Preview rows in a clean table format
- 🔍 Analyze columns:
  - Numeric → min, max, average, sum
  - Text → unique values and frequencies
- 🎯 Filter rows:
  - Text matching (case-insensitive)
  - Numeric comparisons (`=, >, <, >=, <=`)
- 🔄 Sort filtered results (ascending or descending)
- 💾 Export results to a new CSV file
- ⚠️ Smart warnings for large previews

---

## 🧠 Why I Built This

This project was part of my push to:
- strengthen Python fundamentals
- build something practical (not just tutorials)
- focus on **clean code + good UX**, even in the terminal

It started simple… and turned into a much more polished tool than expected.

---

## 🛠️ Tech Stack

- Python 3
- Built-in `csv` module
- Command-line interface (CLI)

---

## 📂 Project Structure

```
csv_analyzer/
│
├── main.py        # CLI + user interaction
├── logic.py       # data processing logic
├── storage.py     # file reading/writing
├── sample_data/   # example CSV files
└── README.md
```

---

## ▶️ How to Run

1. Clone the repo:
```bash
git clone https://github.com/jamescharron100-cpu/csv-analyzer.git
cd csv-analyzer
```

2. Run the program:
```bash
python main.py
```

3. Enter a CSV file path or press Enter to use the default sample.

---

## 🧪 Example Usage

```
CSV Analyzer
------------
1. Show summary
2. Preview rows
3. Analyze column
4. Filter rows
5. Exit
```

---

## 💡 Notable Design Choices

- **Case-insensitive column handling**
- **Robust CSV parsing using `csv.reader`**
- **Clean table formatting for readability**
- **User-friendly prompts and validation**
- **Warnings for large data previews**
- **Modular structure (main / logic / storage)**

---

## ⚠️ Limitations

- Entire CSV is loaded into memory (not optimized for huge files)
- No pagination (large previews can still be heavy)
- Date handling is treated as text (for now)

---

## 🔮 Future Improvements

- Pagination for large datasets
- Better date parsing and filtering
- Column type detection improvements
- CLI flags / arguments (non-interactive mode)
- Possibly a GUI or web version

---

## 📌 Final Thoughts

This project pushed me to think beyond just “making it work” and focus on:
- structure
- usability
- edge cases
- polish

It’s simple, but it’s solid — and that was the goal.

---

## 👤 Author

James Charron

---

## ⭐️ If you found this useful

Give it a star or use it to build your own project.