# Project README Writer

## Task Name
Project README Writer

## Context
I often build small coding projects and have to submit them. Before each submission I need a clear README and a checklist so that I do not forget any required file.

## Input
Typed by the user: the project name, a short description, the list of files and how to run the project.

## Expected Output
A README in simple, professional English, maximum 200 words, with these sections:
1. Project title and a short description
2. Files (one line each)
3. How to run
4. Submission checklist

## Constraints
- Never invent files, features or commands that are not in the input.
- Keep file names and commands exactly as written.
- The submission checklist covers only the listed files and the run command (no tests or style items).
- If the run command is missing, write "Not provided".
- Return only the README, with no explanation.

## Example
**Input:**
Name: Calculator
Description: adds and subtracts two numbers
Files: calc.py
Run: python3 calc.py

**Ideal output:**
# Calculator
A small program that adds and subtracts two numbers.

## Files
- `calc.py`: the main program

## How to run
`python3 calc.py`

## Submission checklist
- [ ] `calc.py` is in the project folder
- [ ] The program runs without errors