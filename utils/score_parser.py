def parse_scores(text):

    scores = {}

    for line in text.split("\n"):

        if "Impact Score:" in line:
            scores["impact"] = line.split(":")[1].strip()

        if "Clarity Score:" in line:
            scores["clarity"] = line.split(":")[1].strip()

        if "Role Alignment:" in line:
            scores["role"] = line.split(":")[1].strip()

        if "ATS Friendliness:" in line:
            scores["ats"] = line.split(":")[1].strip()

        if "Fluff Density:" in line:
            scores["fluff"] = line.split(":")[1].strip()

    return scores