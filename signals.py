WARMTH = {
    "appreciate": 2,
    "great job": 3,
    "impressed": 3,
    "thanks": 1,
    "good work": 2
}

DEFLECTION = {
    "right now": -3,
    "let's revisit": -4,
    "depends": -2,
    "multiple factors": -3,
    "later": -2
}

FUTURE = {
    "next cycle": 3,
    "lead": 4,
    "own": 4,
    "drive": 3,
    "responsibility": 3
}

DELAY_PHRASES = {
    "not now": -6,
    "down the lane": -6,
    "next quarters": -4,
    "later": -4,
    "somewhere": -3,
    "eventually": -5,
    "right now": -6
}



def score_phrases(messages):
    warmth = 0
    deflection = 0
    future = 0
    delay = 0

    for speaker, msg in messages:
        if speaker != "manager":
            continue

        text = msg.lower()

        for k, v in WARMTH.items():
            if k in text:
                warmth += v

        for k, v in DEFLECTION.items():
            if k in text:
                deflection += v

        for k, v in FUTURE.items():
            if k in text:
                future += v



        for k, v in DELAY_PHRASES.items():
            if k in text:
                delay += v


    return {
        "warmth": warmth,
        "deflection": deflection,
        "future": future,
        "delay": delay
    }

