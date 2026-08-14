# Make a list of the teams on the current F1 grid
f1_teams = [
    ["Mercedes", "United Kingdom"],
    ["Red Bull", "Austria"],
    ["Ferrari", "Italy"],
    ["McLaren", "United Kingdom"],
    ["Alpine", "France"],
    ["Aston Martin", "United Kingdom"],
    ["Williams", "United Kingdom"],
    ["Haas", "United States"],
    ["Cadillac", "United States"],
    ["Racing Bulls", "United Kingdom"],
    ["Audi", "Germany"],
]
if __name__ == '__main__':
    for team in f1_teams:
        print(team)

    print("\nTotal number of F1 teams on the current grid:", len(f1_teams))

