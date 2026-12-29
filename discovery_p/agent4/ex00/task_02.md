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