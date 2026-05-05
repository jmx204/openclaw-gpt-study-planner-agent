"""
Local demo for OpenClaw GPT Study Planner Agent.

This script does not call any external AI API.
It only simulates the structured output of the Agent,
so beginners can understand the workflow before using OpenClaw.
"""

from datetime import datetime


def generate_learning_plan(topic: str, note: str, goal: str) -> str:
    """Generate a simple rule-based learning plan."""
    now = datetime.now().strftime("%Y-%m-%d %H:%M")

    return f"""
# Learning Plan Demo

Generated at: {now}

## 1. Content Type

Learning goal + note

## 2. Topic

{topic}

## 3. Summary

- You are learning about {topic}.
- Your current note says: {note}
- Your goal is: {goal}

## 4. Action List

1. Write down the core concepts.
2. Find one small example.
3. Try the example by yourself.
4. Record any errors or confusion.
5. Summarize what you learned in 5 bullet points.

## 5. Today's Plan

- Spend 20 minutes reading the material.
- Spend 20 minutes practicing.
- Spend 10 minutes writing a review note.

## 6. Check Standard

You are done when you can explain the topic in your own words and complete one small practice task.

## 7. Review Questions

1. What is the most important concept today?
2. What part is still confusing?
3. What is the next small task?
""".strip()


def main():
    topic = "GitHub basics"
    note = "I know GitHub can store code, but I do not understand repository, README, commit, and branch."
    goal = "Create a beginner AI Agent project and upload it to GitHub."

    result = generate_learning_plan(topic, note, goal)
    print(result)


if __name__ == "__main__":
    main()
