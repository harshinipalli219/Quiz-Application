import json
import os
import time
import msvcrt
from datetime import datetime
from questions import questions

RESULTS_FILE = "results.json"
TIME_LIMIT = 30


def load_results():
    if os.path.exists(RESULTS_FILE):
        with open(RESULTS_FILE, "r") as file:
            return json.load(file)
    return []


def save_result(name, score, total, attempted, unattempted):
    results = load_results()

    result = {
        "name": name,
        "score": score,
        "total": total,
        "attempted": attempted,
        "unattempted": unattempted,
        "date": datetime.now().strftime("%d-%m-%Y %H:%M")
    }

    results.append(result)

    with open(RESULTS_FILE, "w") as file:
        json.dump(results, file, indent=4)


def timed_input(prompt, timeout):
    print(prompt, end="", flush=True)
    start = time.time()
    answer = ""

    while time.time() - start < timeout:
        if msvcrt.kbhit():
            char = msvcrt.getwch()

            if char == "\r":
                print()
                return answer

            elif char == "\b":
                if answer:
                    answer = answer[:-1]
                    print("\b \b", end="", flush=True)

            elif char in ("\x00", "\xe0"):
                msvcrt.getwch()

            else:
                answer += char
                print(char, end="", flush=True)

        time.sleep(0.05)

    print("\nTime is up!")
    return None


def start_quiz():
    print("\n===== PYTHON QUIZ =====")

    name = input("Enter your name: ")

    score = 0
    attempted = 0
    total = len(questions)

    for i, q in enumerate(questions):
        print("\nQuestion", i + 1)
        print(q["question"])

        for j, option in enumerate(q["options"], 1):
            print(j, ".", option)

        answer = timed_input(
            "Enter your answer (1-4): ",
            TIME_LIMIT
        )

        if answer is None:
            continue

        if not answer.strip().isdigit():
            print("Invalid answer. Skipped.")
            continue

        choice = int(answer)

        if choice < 1 or choice > len(q["options"]):
            print("Invalid option. Skipped.")
            continue

        attempted += 1

        selected = q["options"][choice - 1]

        if selected.strip().lower() == q["answer"].strip().lower():
            print("Correct!")
            score += 1
        else:
            print("Wrong!")

    unattempted = total - attempted
    wrong = attempted - score

    print("\n========== SCORE CARD ==========")
    print("Name:", name)
    print("Total Questions:", total)
    print("Attempted Questions:", attempted)
    print("Unattempted Questions:", unattempted)
    print("Correct Answers:", score)
    print("Wrong Answers:", wrong)
    print("Final Score:", str(score) + "/" + str(total))
    print("================================")

    save_result(name, score, total, attempted, unattempted)


start_quiz()