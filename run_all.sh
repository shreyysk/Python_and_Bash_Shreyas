#!/bin/bash
# runs the file handling programs one after another
# (grade_checker.py and student_grades.py need input so run them separately)

echo "Running write_file.py"
python3 write_file.py

echo
echo "Running read_file.py"
python3 read_file.py

echo "Checking the file with cat"
cat sample.txt
