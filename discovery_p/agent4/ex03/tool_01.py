"""Tool 01 - Project README Writer."""

import html
import json
import os
import re
import sys
import urllib.error
import urllib.request

GROQ_URL = "https://api.groq.com/openai/v1/chat/completions"
GROQ_MODEL = "openai/gpt-oss-120b"
TEMPERATURE = 0.2
MAX_TOKENS = 3000

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
HTML_OUTPUT_FILE = os.path.join(SCRIPT_DIR, "dashboard", "index.html")
TOOL_SECTION = "TOOL_01_OUTPUT"

SYSTEM_PROMPT = """
You write README files for small coding projects.
Write simple, professional English, maximum 200 words, with these parts:
1. "# <project name>" followed by a short description
2. "## Files" with one line per file
3. "## How to run"
4. "## Submission checklist" using "- [ ]" items.
   Include only: one item per listed file checking it is in the project folder,
   and one item checking that the run command works.
   Never mention tests, style guidelines or anything else not in the input.
Rules:
- Never invent files, features or commands that are not in the input.
- Keep file names and commands exactly as written.
- If the run command is missing, write "Not provided".
- Return only the README, with no explanation and no surrounding code fence.
"""


def load_env():
    """Read GROQ_API_KEY from .env in this folder or its parent."""
    for folder in (SCRIPT_DIR, os.path.dirname(SCRIPT_DIR)):
        path = os.path.join(folder, ".env")
        if os.path.exists(path):
            with open(path, "r", encoding="utf-8-sig") as f:
                for line in f:
                    line = line.strip()
                    if line and not line.startswith("#") and "=" in line:
                        key, value = line.split("=", 1)
                        os.environ[key.strip()] = value.strip()
            return
    sys.exit("[ERROR] .env file not found.")


def call_ai(user_prompt):
    api_key = os.environ.get("GROQ_API_KEY", "").strip()
    if not api_key or api_key == "your_key_here":
        sys.exit("[ERROR] GROQ_API_KEY is missing. Check your .env file.")

    payload = json.dumps({
        "model": GROQ_MODEL,
        "messages": [
            {"role": "system", "content": SYSTEM_PROMPT.strip()},
            {"role": "user", "content": user_prompt},
        ],
        "temperature": TEMPERATURE,
        "max_tokens": MAX_TOKENS,
        "reasoning_effort": "low",
    }).encode("utf-8")

    request = urllib.request.Request(
        GROQ_URL,
        data=payload,
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
            "User-Agent": "python-urllib/3",
        },
    )

    print("\nSending to the AI...")
    try:
        with urllib.request.urlopen(request, timeout=30) as response:
            data = json.loads(response.read().decode("utf-8"))
    except urllib.error.HTTPError as error:
        sys.exit(f"[ERROR] API error (HTTP {error.code}): {error.read().decode('utf-8')}")
    except OSError:
        sys.exit("[ERROR] Could not connect. Check your internet connection.")
    return data["choices"][0]["message"]["content"].strip()


def inject_into_dashboard(content):
    """Put the result between the markers so the tool can be run again."""
    start = f"<!-- {TOOL_SECTION}_START -->"
    end = f"<!-- {TOOL_SECTION}_END -->"
    if not os.path.exists(HTML_OUTPUT_FILE):
        sys.exit(f"[ERROR] {HTML_OUTPUT_FILE} not found.")
    with open(HTML_OUTPUT_FILE, "r", encoding="utf-8") as f:
        page = f.read()
    if start not in page or end not in page:
        sys.exit("[ERROR] Output markers not found in the dashboard.")

    block = f'{start}\n<pre style="white-space: pre-wrap;">{html.escape(content)}</pre>\n{end}'
    pattern = re.escape(start) + r".*?" + re.escape(end)
    page = re.sub(pattern, lambda match: block, page, flags=re.DOTALL)

    with open(HTML_OUTPUT_FILE, "w", encoding="utf-8") as f:
        f.write(page)
    print("Output added to dashboard/index.html")


def ask(question, required=True):
    while True:
        answer = input(question).strip()
        if answer or not required:
            return answer
        print("This field is required.")


def main():
    load_env()
    print("=== Project README Writer ===")
    name = ask("Project name: ")
    description = ask("Short description: ")
    files = ask("Files (separated by commas): ")
    run = ask("How to run (press Enter to skip): ", required=False)

    result = call_ai(
        f"Name: {name}\nDescription: {description}\nFiles: {files}\nRun: {run}"
    )
    print("\n" + result)
    inject_into_dashboard(result)


if __name__ == "__main__":
    main()