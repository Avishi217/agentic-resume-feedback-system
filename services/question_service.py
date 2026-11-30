import os
import random
import re

QUESTION_BANK_FILE = os.path.join("data", "interview_questions.txt")


def _normalize_difficulty(value):
    if not value:
        return "any"

    value = value.strip().lower()
    if value in {"any", "all", "select difficulty"}:
        return "any"
    if value.startswith("easy"):
        return "easy"
    if value.startswith("medium"):
        return "medium"
    if value.startswith("hard"):
        return "hard"
    return "any"


def _clean_text(text):
    return re.sub(r"\s+", " ", text or "").strip()


def _parse_line(line):
    """
    Supported formats:
    1) Easy|Python|What is a list in Python?
    2) Medium|SQL|Explain JOIN types.
    3) What is Object Oriented Programming?   -> treated as Any|General|question
    """
    line = _clean_text(line)
    if not line or line.startswith("#"):
        return None

    parts = [part.strip() for part in line.split("|")]

    if len(parts) >= 3:
        difficulty = parts[0]
        topic = parts[1]
        question = "|".join(parts[2:]).strip()
    elif len(parts) == 2:
        difficulty = "Any"
        topic = parts[0]
        question = parts[1]
    else:
        difficulty = "Any"
        topic = "General"
        question = line

    if not question:
        return None

    return {
        "difficulty": _normalize_difficulty(difficulty),
        "topic": topic.strip(),
        "question": question.strip()
    }


def load_question_bank(file_path=QUESTION_BANK_FILE):
    questions = []

    if not os.path.exists(file_path):
        return questions

    with open(file_path, "r", encoding="utf-8") as file:
        for line in file:
            parsed = _parse_line(line)
            if parsed:
                questions.append(parsed)

    return questions


def _skill_match_score(question_item, missing_skills):
    if not missing_skills:
        return 0

    haystack = f"{question_item['topic']} {question_item['question']}".lower()
    score = 0

    for skill in missing_skills:
        skill_text = str(skill).strip().lower()
        if not skill_text:
            continue

        if skill_text in haystack:
            score += 3
        else:
            skill_tokens = [token for token in re.split(r"[^a-z0-9]+", skill_text) if token]
            if any(token in haystack for token in skill_tokens):
                score += 1

    return score


def generate_questions_from_file(missing_skills=None, difficulty="Easy", question_count=5, file_path=QUESTION_BANK_FILE):
    missing_skills = missing_skills or []
    question_count = max(1, int(question_count))

    all_questions = load_question_bank(file_path)

    if not all_questions:
        return []

    wanted_difficulty = _normalize_difficulty(difficulty)

    if wanted_difficulty != "any":
        difficulty_pool = [
            q for q in all_questions
            if q["difficulty"] in {wanted_difficulty, "any"}
        ]
    else:
        difficulty_pool = list(all_questions)

    if not difficulty_pool:
        difficulty_pool = list(all_questions)

    scored_questions = []
    for item in difficulty_pool:
        score = _skill_match_score(item, missing_skills)
        scored_questions.append((score, item))

    scored_questions.sort(key=lambda x: x[0], reverse=True)

    top_questions = []
    seen = set()

    for _, item in scored_questions:
        question_text = item["question"]
        if question_text not in seen:
            top_questions.append(question_text)
            seen.add(question_text)

    if len(top_questions) < question_count:
        remaining_questions = [
            q["question"] for q in all_questions
            if q["question"] not in seen
        ]
        random.shuffle(remaining_questions)
        top_questions.extend(remaining_questions)

    # Shuffle a little so output feels less repetitive, while still staying relevant
    chosen_pool = top_questions[:]
    random.shuffle(chosen_pool)

    return chosen_pool[:min(question_count, len(chosen_pool))]