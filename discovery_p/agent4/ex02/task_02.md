# Diet Plan Drafter

## Task Name
Diet Plan Drafter

## Context
A nutrition specialist writes diet plans for clients every week, and most plans follow the same structure. This tool prepares a first draft that the specialist reviews and edits before giving it to the client.

## Input
Typed by the specialist: the client's age, goal, daily calorie target (decided by the specialist), number of meals, allergies, medical conditions and food preferences.

## Expected Output
A one-day diet plan in simple Arabic, with a table (meal, foods, portion), followed by up to 3 short notes. Professional tone, maximum 250 words.

## Constraints
- Use only the calorie target given by the specialist. Never choose or change it.
- Never include foods the client is allergic to.
- Do not diagnose, prescribe supplements or give medical treatment.
- If important information is missing, ask for it instead of guessing.
- If there is a medical condition, add a note that the specialist must check the plan for it.
- End with: "مسودة تحتاج مراجعة الأخصائية".

## Example
**Input:**
Age: 30
Goal: healthy balanced eating
Calories: 2000
Meals: 3
Allergies: nuts
Medical conditions: none
Preferences: Arabic food

**Ideal output:**
| الوجبة | الأكل | الكمية |
|---|---|---|
| الفطور (حوالي 550) | بيض مسلوق، خبز أسمر، لبنة، خيار وبندورة | بيضتين، رغيف صغير، 3 ملاعق، صحن |
| الغداء (حوالي 800) | دجاج مشوي، رز، سلطة بزيت زيتون، لبن | 150غ، كوب ونص، صحن مع ملعقة زيت، كوب |
| العشاء (حوالي 650) | شوربة عدس، خبز أسمر، جبنة بيضا، خضار، تفاحة | كوبين، رغيف صغير، 60غ، صحن، حبة |

ملاحظات:
- اشرب مي بشكل منتظم خلال اليوم.
- السعرات تقريبية.

مسودة تحتاج مراجعة الأخصائية

---

## Tool 02

**Prompt used to generate tool_02.py:**

> Write a Python 3 script called tool_02.py using only the standard library. It is a "Diet Plan Drafter" for a nutrition specialist.
> Inputs typed in the terminal: client age, goal, daily calories, number of meals, allergies, medical conditions, food preferences. All are required. Age, calories and meals must be positive whole numbers.
> Read GROQ_API_KEY from a .env file in the script folder or its parent. Call the Groq chat completions API with openai/gpt-oss-120b, temperature 0.2, max 3000 tokens, reasoning_effort low.
> System prompt rules: simple Arabic, max 250 words, a markdown table (meal, food, portion) and up to 3 notes; use only the given calories; never include allergens or dishes that usually contain them; no diagnosis, supplements or treatment; flag medical conditions for specialist review; ask if information is unclear; end with "مسودة تحتاج مراجعة الأخصائية".
> Print the result and inject it into dashboard/index.html between <!-- TOOL_02_OUTPUT_START --> and <!-- TOOL_02_OUTPUT_END -->. Convert the markdown table to an HTML table, escape all text, use right-to-left direction and keep the markers so it can run again.
> Show clear error messages for a missing key, a missing dashboard, API errors and no connection.

**How this prompt differed from the one in Exercise 01 and why:**
I defined validation for the inputs, described how the table must appear in the page (HTML table, right to left), and added safety rules. A diet plan can affect someone's health, so vague instructions are not enough. After testing, the notes showed ** symbols in the dashboard, so I removed them before adding the text to the page.

**How this tool complements the first one in my daily life:**
The first tool helps me document and submit my small projects. This one applies the same pattern to another real need, preparing diet plan drafts that a specialist reviews.