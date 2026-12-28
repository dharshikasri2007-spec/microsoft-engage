"""A small self-check for programming and logic fundamentals.
Run the script and record your actual score in learning_log.md.
"""
questions = [
    ("What is the result of 7 // 2?", ["3", "3.5", "4"], "1"),
    ("Which Python type stores True or False?", ["str", "bool", "float"], "2"),
    ("Which keyword starts a conditional branch?", ["for", "if", "def"], "2"),
    ("How many times does range(4) iterate?", ["3", "4", "5"], "2"),
    ("What does input() return by default?", ["int", "float", "str"], "3"),
    ("What is 5 + 2 * 3?", ["21", "11", "15"], "2"),
    ("Which loop is commonly used when repeating while a condition is true?", ["while", "if", "class"], "1"),
    ("Which operator checks equality?", ["=", "==", "!="], "2"),
]
score = 0
print("=== Programming & Logic Baseline ===")
print("Choose 1, 2, or 3. This is a self-assessment, not a graded exam.
")
for number, (question, options, answer) in enumerate(questions, start=1):
    print(f"{number}. {question}")
    for i, option in enumerate(options, start=1):
        print(f"   {i}. {option}")
    choice = input("Your answer: ").strip()
    if choice == answer:
        score += 1
        print("Correct!
")
    else:
        print(f"Not quite. Correct option: {answer}.
")
print(f"Baseline result: {score}/{len(questions)}")
print("Record this actual score and topics to revise in learning_log.md.")
