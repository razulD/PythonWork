# 14. quiz game
questions = [
    {"q": "Capital of Uzbekistan?", "options": ["Samarkand", "Tashkent", "Bukhara"], "correct": 1},
    {"q": "2 + 2 * 2 = ?", "options": ["6", "8", "4"], "correct": 0},
    {"q": "Largest planet?", "options": ["Mars", "Saturn", "Jupiter"], "correct": 2},
    {"q": "Year Amir Temur was born?", "options": ["1336", "1405", "1220"], "correct": 0},
]
user_answers = [1, 1, 2, 0]

def start_quiz(q_list, ans_list):
    correct_count = 0
    for i in range(len(q_list)):
        q_data = q_list[i]
        ans = ans_list[i]
        right = q_data["correct"]

        if ans == right:
            correct_count += 1
            print(f"Q{i+1}: {q_data['q']} -> {q_data['options'][ans]} ✓")
        else:
            print(f"Q{i+1}: {q_data['q']} -> {q_data['options'][ans]} ✗ (correct: {q_data['options'][right]})")

    score_pct = int(correct_count / len(q_list) * 100)
    if score_pct == 100:
        msg = "Champion!"
    elif score_pct >= 50:
        msg = "Not bad"
    else:
        msg = "Read more books"

    print(f"Result: {correct_count}/{len(q_list)} ({score_pct}%) - {msg}")

start_quiz(questions, user_answers)
