from statistics import Statistics
from player_reader import PlayerReader
from query_builder import QueryBuilder
from matchers import PlaysIn


def main():
    url = "https://studies.cs.helsinki.fi/nhlstats/2024-25/players.txt"
    reader = PlayerReader(url)
    stats = Statistics(reader)

    matcher = (
        QueryBuilder()
        .one_of(
            PlaysIn("PHI"),
            PlaysIn("EDM")
        )
        .build()
    )

    matches = stats.matches(matcher)
    print(len(matches))


if __name__ == "__main__":
    main()
