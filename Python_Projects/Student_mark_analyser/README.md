# Student Mark Analyser

A simple command-line Python tool that collects marks for multiple students, validates the input, and prints a clean summary report — including total, average, highest, and lowest marks per student, plus a count of top performers.

## Features

- Collects marks for any number of students
- Validates input at every step:
  - Ensures marks are whole numbers
  - Ensures exactly 5 marks are entered per student
  - Ensures each mark falls within the valid range (0–100)
  - Re-prompts on invalid input instead of crashing
- Calculates and displays for each student:
  - Total marks
  - Average marks
  - Highest mark
  - Lowest mark
- Reports the number of students who scored above 80 in any subject

## Requirements

- Python 3.x (no external libraries required)

## Usage

Run the script from the terminal:

```bash
python student_mark_analyser.py
```

You'll be prompted to enter:
1. The number of students
2. Each student's name
3. Exactly 5 space-separated marks per student (each between 0 and 100)

### Example

```
Enter the number of students: 2
Enter the name of student 1: Asha
Enter exactly 5 marks for student 1 (space-separated): 85 90 78 92 88
Enter the name of student 2: Ravi
Enter exactly 5 marks for student 2 (space-separated): 60 55 70 65 80
----------------------------------------

Student Marks Analysis

----------------------------------------
Student: Asha
	Total Marks: 433
	Average Marks: 86.6
	Highest Marks: 92
	Lowest Marks: 78

Student: Ravi
	Total Marks: 330
	Average Marks: 66.0
	Highest Marks: 80
	Lowest Marks: 55

Number of students who scored more than 80: 1
```

## Configuration

These constants at the top of the script can be adjusted as needed:

| Constant | Default | Description |
|---|---|---|
| `MIN_MARK` | 0 | Minimum valid mark |
| `MAX_MARK` | 100 | Maximum valid mark |
| `MARKS_PER_STUDENT` | 5 | Number of marks required per student |

## Project Structure

```
.
├── student_mark_analyser.py
└── README.md
```

## Possible Improvements

- Export results to a CSV or JSON file
- Add grade calculation (A/B/C/etc.) based on average
- Sort students by average or total marks
- Add unit tests for the validation logic

## License

This project is open source and available under the [MIT License](LICENSE).