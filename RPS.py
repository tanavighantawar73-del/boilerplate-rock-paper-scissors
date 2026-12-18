
import random

def player(prev_play, opponent_history=[]):

    if prev_play == "":
        opponent_history.clear()
    else:
        opponent_history.append(prev_play)

    if len(opponent_history) < 5:
        return random.choice(["R", "P", "S"])

    pattern_length = 3
    recent_pattern = "".join(opponent_history[-3:])

    counts = {"R": 0, "P": 0, "S": 0}

    for i in range(len(opponent_history) - pattern_length):
        pattern = "".join(opponent_history[i:i + pattern_length])

        if pattern == recent_pattern:
            next_move = opponent_history[i + pattern_length]
            counts[next_move] += 1

    if sum(counts.values()) == 0:
        return random.choice(["R", "P", "S"])

    predicted_move = max(counts, key=counts.get)

    counter = {
        "R": "P",
        "P": "S",
        "S": "R"
    }

    return counter[predicted_move]
