
import pandas as pd


def assess_mental_wellness(stress, anxiety, depression):
    """
    Collects self-reported wellness scores.
    Scores range from 0 to 10.
    This is not an ML prediction or medical diagnosis.
    """

    results = {
        "Stress": stress,
        "Anxiety": anxiety,
        "Low Mood": depression
    }

    return results
