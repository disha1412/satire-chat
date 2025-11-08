from textblob import TextBlob
import random

# Probability of sarcasm for neutral or slightly positive messages
NEUTRAL_SATIRE_PROB = 0.15
# Probability of sarcasm for slightly negative messages
NEGATIVE_SATIRE_PROB = 0.5

def should_reply_satirical(message: str) -> bool:
    """
    Determine if a message should get a sarcastic/satirical reply
    based on sentiment analysis.
    
    Returns True for sarcasm, False for normal reply.
    """
    blob = TextBlob(message)
    polarity = blob.sentiment.polarity  # range -1 (negative) to +1 (positive)

    # Strongly negative → high chance of sarcasm
    if polarity < -0.3:
        return random.random() < NEGATIVE_SATIRE_PROB
    # Slightly negative → moderate chance
    elif -0.3 <= polarity < 0:
        return random.random() < NEGATIVE_SATIRE_PROB * 0.7
    # Neutral → low chance
    elif 0 <= polarity < 0.3:
        return random.random() < NEUTRAL_SATIRE_PROB
    # Positive → very low chance
    else:
        return random.random() < NEUTRAL_SATIRE_PROB * 0.5
