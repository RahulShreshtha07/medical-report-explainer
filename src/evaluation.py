import textstat


def readability_score(text: str) -> float:
    """
    Compute Flesch Reading Ease score.
    Higher score = easier to read.
    """
    return textstat.flesch_reading_ease(text)
