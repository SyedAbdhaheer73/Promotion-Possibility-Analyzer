def parse_conversation(text):
    lines = text.split("\n")
    messages = []

    for line in lines:
        line = line.strip()
        if not line:
            continue

        if line.lower().startswith("manager:"):
            messages.append(("manager", line[8:].strip()))
        elif line.lower().startswith("you:"):
            messages.append(("you", line[4:].strip()))
        else:
            messages.append(("unknown", line))

    return messages


def conversation_stats(messages):
    manager_msgs = [m for s, m in messages if s == "manager"]

    total_words = sum(len(m.split()) for m in manager_msgs)
    questions = sum(1 for m in manager_msgs if "?" in m)

    avg_len = total_words / max(len(manager_msgs), 1)

    return {
        "manager_messages": len(manager_msgs),
        "manager_questions": questions,
        "avg_manager_len": avg_len
    }
