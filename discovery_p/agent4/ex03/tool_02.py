"""Tool 02 - Diet Plan Drafter."""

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
TOOL_SECTION = "TOOL_02_OUTPUT"

SYSTEM_PROMPT = """
You help a nutrition specialist prepare a first draft of a one-day diet plan.
Write in simple Arabic, professional tone, maximum 250 words:
a markdown table with the columns (الوجبة | الأكل | الكمية), then up to 3 short notes.
Rules:
- Use only the calorie target given. Never choose or change it.
- Never include allergy foods, or dishes and sauces that usually contain them.
- Do not diagnose, prescribe supplements or give medical treatment.
- If there is a medical condition, add a note that the specialist must check the plan for it.
- If important information is unclear, ask for it instead of guessing.
- End with this exact line: مسودة تحتاج مراجعة الأخصائية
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


def to_html(content):
    """Turn markdown table rows into an HTML table and other lines into paragraphs."""
    parts, rows = [], []
    for line in content.split("\n") + [""]:
        line = line.strip()
        if not line.startswith("|"):
            line = line.replace("**", "")
        if line.startswith("|"):
            cells = [html.escape(c.strip()) for c in line.strip("|").split("|")]
            if not all(set(c) <= set("-: ") for c in cells):
                rows.append("<tr>" + "".join(f"<td>{c}</td>" for c in cells) + "</tr>")
            continue
        if rows:
            parts.append('<table border="1" cellpadding="6">' + "".join(rows) + "</table>")
            rows = []
        if line:
            parts.append(f"<p>{html.escape(line)}</p>")
    return '<div dir="rtl">\n' + "\n".join(parts) + "\n</div>"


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

    block = f"{start}\n{to_html(content)}\n{end}"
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


def ask_number(question):
    while True:
        answer = ask(question)
        if answer.isdecimal() and int(answer) > 0:
            return int(answer)
        print("Please enter a positive number.")


def main():
    load_env()
    print("=== Diet Plan Drafter ===")
    age = ask_number("Client age: ")
    goal = ask("Goal: ")
    calories = ask_number("Daily calories (decided by the specialist): ")
    meals = ask_number("Number of meals: ")
    allergies = ask("Allergies (write none if there are none): ")
    conditions = ask("Medical conditions (write none if there are none): ")
    preferences = ask("Food preferences: ")

    result = call_ai(
        f"Age: {age}\nGoal: {goal}\nCalories: {calories}\nMeals: {meals}\n"
        f"Allergies: {allergies}\nMedical conditions: {conditions}\nPreferences: {preferences}"
    )
    print("\n" + result)
    inject_into_dashboard(result)


if __name__ == "__main__":
    main()