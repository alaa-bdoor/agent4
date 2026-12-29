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
---

## Tool 01

**Prompt used to generate tool_01.py:**

> Write a Python 3 script called tool_01.py using only the standard library. It is a "Project README Writer".
> It asks the user in the terminal for: project name, short description, files (comma separated) and how to run (optional).
> It reads GROQ_API_KEY from a .env file in the script folder or its parent, and calls the Groq chat completions API with the model openai/gpt-oss-120b, temperature 0.2 and max 3000 tokens, reasoning_effort low.
> The system prompt must ask for a README in simple professional English, maximum 200 words, with: title and description, Files, How to run, and a Submission checklist limited to the listed files and the run command (no tests or style items). It must never invent files, features or commands, keep names exactly as written, write "Not provided" if the run command is missing, and return only the README.
> The script prints the result and injects it into dashboard/index.html between <!-- TOOL_01_OUTPUT_START --> and <!-- TOOL_01_OUTPUT_END -->. Escape the HTML, keep the line breaks and keep the markers so it can be run again.
> Show clear error messages for a missing key, a missing dashboard, API errors and no connection.

**What I had to fix and how many iterations it took:**
The first output added checklist items that were not in my input (tests, style guidelines). I restricted the checklist to the listed files and the run command. It took 2 iterations.

**Why this tool is useful for me:**
It prepares a clear README for my small projects in a few seconds. Its checklist helps me avoid forgetting a required file before I submit.

---

## Dashboard

**Prompt used to generate the dashboard design:**

> Create dashboard/index.html and dashboard/style.css for my personal AI toolkit, with no external libraries.
> Header: my name, the title "My AI Toolkit" and the tagline "Small AI tools that turn my repeated tasks into ready first drafts."
> A SKILLS.md collection with six cards, each with a one-line description: Journalist, HR Recruiter, Communications, Sales, Project README Writer, Diet Plan Drafter. Highlight my two personal ones.
> Two tool cards: Project README Writer and Diet Plan Drafter, each with a short description and an output area.
> In the Tool 01 card add the lines <!-- TOOL_01_OUTPUT_START --> and <!-- TOOL_01_OUTPUT_END --> where the output should appear. Do the same in the Tool 02 card with TOOL_02_OUTPUT_START and TOOL_02_OUTPUT_END.
> Design: clean and modern, dark header, light background, white rounded cards, teal (#00babc) accent, responsive.

**Final reflection:**
This week I built instructions for different AI roles and then two tools for tasks from real life. My first tool prepares a README and checklist, and the second drafts diet plans for a specialist to review. What surprised me is how much the result depends on clear instructions, inputs and constraints. I learned that an AI tool is more than one prompt: a script collects data, sends it with rules and acts on the answer. I also learned that the output must be checked, especially when it affects health. I plan to use the first tool before submissions and keep improving the second with feedback from a specialist.س