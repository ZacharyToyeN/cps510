
#!/usr/bin/env python3
"""
Generate Oracle SQL inserts for:
    - SEASON
    - EPISODE
    - HIDES

Reads an existing SQL file containing INSERT statements for the
rest of the database, discovers existing IDs, and generates
additional records without duplicating existing primary keys.

Example:
    python generate_data.py input.sql generated_data.sql
"""

import argparse
import random
import re
from collections import defaultdict
from pathlib import Path

from itertools import product


def build_episode_content():
    """Build 150 distinct, plausible episode titles and summaries."""
    title_starts = [
        "The Silent", "Beyond the", "A Question of", "The Last",
        "Shadows of", "Beneath the", "Into the", "Echoes of",
        "The Missing", "A Matter of", "The Hidden", "Across the",
        "The Forgotten", "Against the", "Secrets of", "The Final",
        "Edge of the", "Return to the", "Inside the", "Under the",
        "The Broken", "A World of", "The Fall of", "The Rise of",
        "Between Two", "Chasing the", "Searching for", "The Price of",
        "In Search of", "The Weight of", "A Trace of", "The Shape of",
        "The Cost of", "A Shadow Behind", "The Road to",
        "The Other Side of", "The Truth About", "The Heart of",
        "The Mystery of", "The End of", "A Glimpse of",
        "The Sound of", "The Memory of", "The Promise of",
        "The Secret Behind", "The Danger Within", "A Crack in the",
        "The Light Beyond", "The Point of", "The Burden of",
    ]

    title_ends = [
        "Horizon", "Evidence", "Promise", "Signal", "Boundary",
        "Truth", "Witness", "Passage", "Discovery", "Beginning",
        "Silence", "Departure", "Return", "Aftermath", "Reckoning",
        "Deception", "Memory", "Identity", "Rescue", "Betrayal",
        "Midnight", "Storm", "Escape", "Warning", "Legacy",
        "Secret", "Crossroads", "Descent", "Awakening", "Judgment",
        "Connection", "Uncertainty", "Consequence", "Mistake",
        "Confession", "Alliance", "Sacrifice", "Revelation",
        "Promise", "Shadow", "Origin", "Frontier", "Turning Point",
        "Last Chance", "Lost Cause", "New Beginning", "Old Wounds",
        "Final Hour", "Missing Piece", "Impossible Choice",
    ]

    summary_starts = [
        "After a strange discovery",
        "When an old friend returns",
        "Following a sudden emergency",
        "As tensions begin to rise",
        "When a long-kept secret emerges",
        "After a routine investigation goes wrong",
        "As the deadline approaches",
        "When an unexpected visitor arrives",
        "Following a series of mysterious messages",
        "As the team searches for answers",
        "After a valuable item disappears",
        "When two rivals are forced to cooperate",
        "As a storm approaches the region",
        "Following a surprising announcement",
        "When a familiar face is recognized",
        "After a witness changes their story",
        "When an experiment produces unexpected results",
        "As an important meeting draws near",
        "After a late-night phone call",
        "When a forgotten document resurfaces",
        "Following an unexplained power outage",
        "As a new employee joins the team",
        "When a trusted colleague becomes a suspect",
        "After a journey takes an unexpected turn",
        "When a secret recording is discovered",
        "As a long-running dispute reaches its peak",
        "Following a failed attempt to make peace",
        "When a promising lead suddenly disappears",
        "After an anonymous tip reaches the authorities",
        "As an unusual pattern begins to emerge",
        "When a family member reveals the truth",
        "Following a narrow escape",
        "As preparations for a major event begin",
        "When a familiar place feels strangely different",
        "After a difficult decision is made",
        "When a stranger asks for help",
        "As conflicting accounts come to light",
        "Following a break-in at a secure facility",
        "When a long-awaited package arrives",
        "After an unexpected reunion",
        "As a competition enters its final round",
        "When a small inconsistency raises suspicion",
        "Following a failed negotiation",
        "When a missing person leaves a new clue",
        "As a deadline is moved forward",
        "After an old case is reopened",
        "When a promising partnership begins to unravel",
        "Following a message from an unknown sender",
        "As a remote location becomes inaccessible",
        "When a routine test reveals an anomaly",
        "After a public accusation sparks controversy",
        "When a carefully planned operation goes off course",
        "As a long-standing tradition comes under threat",
        "Following a sudden change in leadership",
        "When a private conversation is overheard",
        "After an unexpected visitor refuses to leave",
        "As a critical resource begins to run out",
        "When an old photograph raises new questions",
        "Following a disagreement over a crucial decision",
        "As strange events spread through the community",
        "When a valuable opportunity comes with a cost",
        "After a close call forces everyone to reconsider",
        "When a long-lost object is finally recovered",
        "As a new theory challenges the accepted explanation",
        "Following a mysterious incident at dawn",
        "When a routine delivery contains something unusual",
        "After a key witness refuses to cooperate",
        "As two investigations begin to overlap",
        "When a seemingly harmless lie is exposed",
        "Following an unexpected act of generosity",
        "As a rival group makes its next move",
        "When a technical failure threatens the mission",
        "After a strange signal is detected",
        "When an important file is found to be missing",
        "As an approaching celebration brings old tensions back",
        "Following a chance encounter on a quiet evening",
        "When a colleague notices a troubling detail",
        "After an agreement is broken",
        "As a search uncovers an unexpected connection",
        "When an abandoned building attracts attention",
    ]

    summary_ends = [
        "the team uncovers evidence that changes their plans",
        "a difficult choice threatens to divide the group",
        "an overlooked detail reveals a larger mystery",
        "old disagreements return at the worst possible moment",
        "an unexpected ally offers a new perspective",
        "a risky plan puts everyone's trust to the test",
        "the investigation takes an unsettling turn",
        "a hidden connection links several recent events",
        "the characters must reconsider what they believe",
        "a small mistake leads to far-reaching consequences",
        "the discovery raises questions no one is ready to answer",
        "a promising lead points in an unexpected direction",
        "the group realizes that someone has been withholding information",
        "a carefully guarded secret threatens to come to light",
        "an unlikely partnership begins to take shape",
        "the truth proves more complicated than anyone expected",
        "a disagreement forces the team to choose sides",
        "the evidence contradicts everything they were told",
        "a personal rivalry interferes with the search for answers",
        "a new clue brings the investigation closer to home",
        "the situation becomes more dangerous with every passing hour",
        "an innocent misunderstanding creates a serious setback",
        "the team must act before an opportunity disappears",
        "a familiar explanation no longer fits the facts",
        "someone's loyalty is tested by an unexpected demand",
        "a hidden motive begins to emerge",
        "the consequences reach far beyond the original problem",
        "a surprising revelation changes the group's priorities",
        "the characters struggle to decide whom they can trust",
        "an apparent dead end leads to a breakthrough",
        "a private conflict threatens a carefully laid plan",
        "the discovery puts a fragile alliance at risk",
        "a second look reveals that the first conclusion was wrong",
        "the team uncovers a clue connecting two unrelated events",
        "an urgent decision leaves little room for compromise",
        "a long-standing assumption is challenged by new evidence",
        "the investigation exposes tensions beneath the surface",
        "an unexpected setback forces everyone to improvise",
        "the group must work together despite conflicting interests",
        "a seemingly minor detail turns out to be essential",
        "the truth threatens to damage an important relationship",
        "a bold decision opens the door to further complications",
        "the search reveals a history that had been deliberately concealed",
        "an unexplained event forces the team to reconsider its theory",
        "the characters discover that they have been asking the wrong question",
        "a new development puts an earlier promise to the test",
        "the outcome depends on a choice no one wants to make",
        "a missing piece of information changes the entire investigation",
        "the group finds itself caught between duty and personal loyalty",
        "a final piece of evidence brings a difficult truth into focus",
        "the incident exposes a weakness in an otherwise sound plan",
        "an unexpected confession changes the course of events",
        "the team must decide whether the risks are worth taking",
        "a growing sense of urgency makes cooperation more difficult",
        "the discovery gives the characters a reason to doubt one another",
        "a chance encounter reveals a connection no one had considered",
        "the characters face the consequences of an earlier mistake",
        "an apparently simple problem develops into a much larger crisis",
        "the investigation leads to a place no one expected to revisit",
        "a new perspective helps explain a series of puzzling events",
        "the group must separate fact from speculation before time runs out",
        "an attempt to protect someone only makes matters worse",
        "the revelation forces an important conversation into the open",
        "a carefully maintained balance begins to fall apart",
        "the team discovers that the most obvious suspect may be innocent",
        "a difficult compromise becomes the only practical way forward",
        "the discovery brings a forgotten conflict back to life",
        "the characters must confront the difference between truth and loyalty",
        "an unexpected obstacle threatens to undo weeks of preparation",
        "the evidence suggests that the incident was not an accident",
        "a quiet moment reveals how much has changed",
        "the group must decide what information should remain confidential",
        "a personal sacrifice gives the investigation a new direction",
        "the outcome depends on whether an old promise can be kept",
        "the team uncovers a pattern that had gone unnoticed for years",
        "a new complication emerges just as a solution seems possible",
        "the characters discover that their interests are more closely linked than they thought",
        "a difficult conversation reveals the source of a growing conflict",
        "the investigation forces everyone to reconsider their next move",
        "a surprising discovery provides answers while raising new questions",
        "the team must choose between a quick solution and a lasting one",
        "the incident leaves the characters facing an uncertain future",
    ]
    titles = [
        f"{start} {end}"
        for start, end in product(title_starts, title_ends)
    ]

    summaries = [
        f"{start}, {ending}."
        for start, ending in product(summary_starts, summary_ends)
    ]

    return titles, summaries


def escape_sql_string(value):
    """Escape apostrophes for Oracle SQL string literals."""
    return value.replace("'", "''")


def generate_episodes(
    data, new_seasons, rng, min_episodes, max_episodes
):
    """Generate episodes with unique titles and summaries."""

    existing_numbers = defaultdict(set)

    for row in data["EPISODE"]:
        season_id = row.get("SEASON_ID")
        number = row.get("EPISODE_NUMBER")

        if season_id is not None and number is not None:
            existing_numbers[season_id].add(number)

    # Build all 150 options and randomly assign them without replacement.
    titles, summaries = build_episode_content()
    rng.shuffle(titles)
    rng.shuffle(summaries)

    # Determine how many episodes will be generated.
    episode_plan = []

    for season in new_seasons:
        count = rng.randint(min_episodes, max_episodes)
        episode_plan.append((season, count))

    total_episodes = sum(count for _, count in episode_plan)

    if total_episodes > 150:
        raise ValueError(
            f"Requested {total_episodes} episodes, but only 150 "
            "unique titles and summaries are available. "
            "Reduce the episode limits or expand the content pools."
        )

    inserts = []
    content_index = 0

    for season, count in episode_plan:
        season_id = season["SEASON_ID"]
        next_number = max(
            existing_numbers[season_id], default=0
        ) + 1

        for offset in range(count):
            episode_number = next_number + offset

            title = escape_sql_string(titles[content_index])
            summary = escape_sql_string(summaries[content_index])
            content_index += 1

            inserts.append(
                "INSERT INTO EPISODE "
                "(SEASON_ID, EPISODE_NUMBER, EPISODE_TITLE, "
                "EPISODE_SUMMARY) "
                f"VALUES ({season_id}, {episode_number}, "
                f"'{title}', '{summary}');"
            )

    return inserts


# ---------------------------------------------------------
# SQL parsing helpers
# ---------------------------------------------------------

def extract_insert_statements(sql_text):
    """
    Extract simple INSERT INTO table (columns) VALUES (values);
    statements, including statements split across multiple lines.

    Supports quoted strings containing commas, semicolons,
    and escaped apostrophes.
    """
    pattern = re.compile(
        r"\bINSERT\s+INTO\s+([A-Z_][A-Z0-9_]*)\s*"
        r"\((.*?)\)\s*VALUES\s*\((.*?)\)\s*;",
        re.IGNORECASE | re.DOTALL,
    )

    for match in pattern.finditer(sql_text):
        table = match.group(1).upper()
        columns = [
            column.strip().upper()
            for column in match.group(2).split(",")
        ]
        values = split_sql_values(match.group(3))

        if len(columns) != len(values):
            continue

        yield table, dict(zip(columns, values))


def split_sql_values(text):
    """Split VALUES on commas outside strings and parentheses."""
    values = []
    start = 0
    in_string = False
    depth = 0
    i = 0

    while i < len(text):
        char = text[i]

        if char == "'":
            if in_string and i + 1 < len(text) and text[i + 1] == "'":
                i += 2
                continue
            in_string = not in_string

        elif not in_string:
            if char == "(":
                depth += 1
            elif char == ")":
                depth -= 1
            elif char == "," and depth == 0:
                values.append(text[start:i].strip())
                start = i + 1

        i += 1

    values.append(text[start:].strip())
    return values


def sql_value(value):
    """
    Convert a simple SQL literal to a Python value.

    Handles numeric values, NULL, DATE literals and strings.
    Other SQL expressions are left as text.
    """
    value = value.strip()

    if value.upper() == "NULL":
        return None

    date_match = re.fullmatch(
        r"DATE\s*'((?:''|[^'])*)'",
        value,
        re.IGNORECASE,
    )
    if date_match:
        return date_match.group(1).replace("''", "'")

    if value.startswith("'") and value.endswith("'"):
        return value[1:-1].replace("''", "'")

    try:
        return int(value)
    except ValueError:
        pass

    try:
        return float(value)
    except ValueError:
        pass

    return value


def read_database_data(input_file):
    """Read the source SQL file and collect existing records."""
    sql_text = Path(input_file).read_text(encoding="utf-8")

    data = defaultdict(list)

    for table, raw_row in extract_insert_statements(sql_text):
        row = {
            column: sql_value(value)
            for column, value in raw_row.items()
        }
        data[table].append(row)

    return data


# ---------------------------------------------------------
# Random data generation
# ---------------------------------------------------------

def generate_seasons(data, rng, min_seasons, max_seasons):
    """Generate additional seasons for existing TV shows."""
    tv_show_ids = {
        row["MEDIA_ID"]
        for row in data["TV_SHOW"]
        if row.get("MEDIA_ID") is not None
    }

    existing_seasons = data["SEASON"]

    existing_ids = {
        row["SEASON_ID"]
        for row in existing_seasons
        if row.get("SEASON_ID") is not None
    }

    max_id = max(existing_ids, default=0)

    # Find existing season numbers for each show.
    season_numbers = defaultdict(set)

    for row in existing_seasons:
        media_id = row.get("MEDIA_ID")
        number = row.get("SEASON_NUMBER")

        if media_id is not None and number is not None:
            season_numbers[media_id].add(number)

    inserts = []
    new_seasons = []

    for media_id in sorted(tv_show_ids):
        count = rng.randint(min_seasons, max_seasons)

        next_number = max(season_numbers[media_id], default=0) + 1

        for offset in range(count):
            season_id = max_id + 1
            max_id = season_id

            season_number = next_number + offset
            title = f"Season {season_number}"

            inserts.append(
                "INSERT INTO SEASON "
                "(SEASON_ID, MEDIA_ID, SEASON_NUMBER, SEASON_TITLE) "
                f"VALUES ({season_id}, {media_id}, "
                f"{season_number}, '{title}');"
            )

            new_seasons.append({
                "SEASON_ID": season_id,
                "MEDIA_ID": media_id,
                "SEASON_NUMBER": season_number,
            })

    return inserts, new_seasons


def generate_episodes(
    data, new_seasons, rng, min_episodes, max_episodes
):
    """Generate episodes for the newly generated seasons."""
    existing_episodes = data["EPISODE"]

    # Episodes use (SEASON_ID, EPISODE_NUMBER) as their primary key.
    existing_numbers = defaultdict(set)

    for row in existing_episodes:
        season_id = row.get("SEASON_ID")
        number = row.get("EPISODE_NUMBER")

        if season_id is not None and number is not None:
            existing_numbers[season_id].add(number)

    inserts = []

    titles, summaries = build_episode_content()
    content_index=0
    for season in new_seasons:
        season_id = season["SEASON_ID"]
        count = rng.randint(min_episodes, max_episodes)
        next_number = max(existing_numbers[season_id], default=0) + 1

        for offset in range(count):
            episode_number = next_number + offset
            title = escape_sql_string(titles[content_index])
            summary = escape_sql_string(summaries[content_index])
            content_index += 1

            inserts.append(
                "INSERT INTO EPISODE "
                "(SEASON_ID, EPISODE_NUMBER, EPISODE_TITLE, "
                "EPISODE_SUMMARY) "
                f"VALUES ({season_id}, {episode_number}, "
                f"'{title}', '{summary}');"
            )
    return inserts



def generate_hides(data, rng, min_hides, max_hides):
    """Generate valid HIDES rows for existing administrators and reviews."""

    admin_ids = {
        row["ACCOUNT_ID"]
        for row in data["ADMIN_ACCOUNT"]
        if row.get("ACCOUNT_ID") is not None
    }

    review_ids = {
        row["REVIEW_ID"]
        for row in data["REVIEWS"]
        if row.get("REVIEW_ID") is not None
    }

    existing_pairs = {
        (row.get("ACCOUNT_ID"), row.get("REVIEW_ID"))
        for row in data["HIDES"]
    }

    inserts = []
    used_pairs = set(existing_pairs)

    for admin_id in sorted(admin_ids):
        candidates = [
            review_id
            for review_id in sorted(review_ids)
            if (admin_id, review_id) not in used_pairs
        ]

        rng.shuffle(candidates)
        target = min(
            rng.randint(min_hides, max_hides),
            len(candidates)
        )

        for review_id in candidates[:target]:
            inserts.append(
                "INSERT INTO HIDES (ACCOUNT_ID, REVIEW_ID) "
                f"VALUES ({admin_id}, {review_id});"
            )
            used_pairs.add((admin_id, review_id))

    return inserts



# ---------------------------------------------------------
# Main
# ---------------------------------------------------------

def main():
    parser = argparse.ArgumentParser(
        description="Generate Oracle SQL data for seasons, "
                    "episodes and hidden reviews."
    )

    parser.add_argument(
        "input",
        help="SQL file containing the existing INSERT statements",
    )
    parser.add_argument(
        "output",
        nargs="?",
        default="generated_data.sql",
        help="Output SQL filename (default: generated_data.sql)",
    )
    parser.add_argument("--seed", type=int, default=None)
    parser.add_argument("--min-seasons", type=int, default=1)
    parser.add_argument("--max-seasons", type=int, default=3)
    parser.add_argument("--min-episodes", type=int, default=3)
    parser.add_argument("--max-episodes", type=int, default=8)
    parser.add_argument("--min-hides", type=int, default=1)
    parser.add_argument("--max-hides", type=int, default=3)

    args = parser.parse_args()

    for minimum, maximum, name in [
        (args.min_seasons, args.max_seasons, "seasons"),
        (args.min_episodes, args.max_episodes, "episodes"),
        (args.min_hides, args.max_hides, "hides"),
    ]:
        if minimum < 0 or maximum < minimum:
            parser.error(
                f"Invalid {name} range: minimum must be >= 0 "
                "and maximum must be >= minimum."
            )

    rng = random.Random(args.seed)
    data = read_database_data(args.input)

    season_sql, new_seasons = generate_seasons(
        data, rng, args.min_seasons, args.max_seasons
    )

    episode_sql = generate_episodes(
        data,
        new_seasons,
        rng,
        args.min_episodes,
        args.max_episodes,
    )

    hides_sql = generate_hides(
        data, rng, args.min_hides, args.max_hides
    )

    output_lines = [
        "-- Generated data for the Online Movie Store",
        "-- Run after the original schema and data inserts.",
        "",
        *season_sql,
        "",
        *episode_sql,
        "",
        *hides_sql,
        "",
        "COMMIT;",
        "",
    ]

    Path(args.output).write_text(
        "\n".join(output_lines),
        encoding="utf-8",
    )

    print(f"Generated SQL file: {args.output}")
    print(f"New seasons:  {len(season_sql)}")
    print(f"New episodes: {len(episode_sql)}")
    print(f"New HIDES rows: {len(hides_sql)}")


if __name__ == "__main__":
    main()
