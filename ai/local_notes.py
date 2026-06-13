import re


ACTION_PATTERNS = re.compile(
    r"\b(action|assign|assigned|follow up|todo|to-do|need to|needs to|must|should|will|by)\b",
    re.IGNORECASE,
)


def split_sentences(transcript):
    return [
        sentence.strip(" \n\t-")
        for sentence in re.split(r"(?<=[.!?])\s+|\n+", transcript.strip())
        if sentence.strip(" \n\t-")
    ]


def generate_local_summary(transcript):
    sentences = split_sentences(transcript)

    if not sentences:
        return "No transcript content was provided."

    key_points = sentences[:5]
    decisions = [
        sentence
        for sentence in sentences
        if re.search(
            r"\b(decided|agreed|approved|confirmed|finalized)\b",
            sentence,
            re.IGNORECASE,
        )
    ]

    lines = ["Key discussion points:"]
    lines.extend(f"- {sentence}" for sentence in key_points)

    if decisions:
        lines.append("")
        lines.append("Important decisions:")
        lines.extend(f"- {sentence}" for sentence in decisions[:3])

    return "\n".join(lines)


def extract_local_action_items(transcript):
    sentences = split_sentences(transcript)
    action_items = [
        sentence for sentence in sentences if ACTION_PATTERNS.search(sentence)
    ]

    if not action_items:
        return "1. No clear action items found."

    return "\n".join(
        f"{index}. {sentence}"
        for index, sentence in enumerate(action_items[:10], start=1)
    )
