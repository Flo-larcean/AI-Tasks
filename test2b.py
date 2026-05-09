colours = ["Red", "Green", "Blue", "Yellow"]

neighbours = {
    "Westlands": ["Dagoretti North", "Starehe", "Ruaraka"],
    "Dagoretti North": ["Westlands", "Dagoretti South", "Langata"],
    "Dagoretti South": ["Dagoretti North", "Langata"],
    "Langata": ["Dagoretti South", "Dagoretti North", "Kibra"],
    "Kibra": ["Langata", "Starehe"],
    "Roysambu": ["Kasarani", "Ruaraka"],
    "Kasarani": ["Roysambu", "Embakasi North", "Ruaraka"],
    "Embakasi East": ["Embakasi Central", "Embakasi South"],
    "Embakasi West": ["Embakasi Central", "Makadara"],
    "Embakasi North": ["Kasarani", "Embakasi Central"],
    "Embakasi South": ["Embakasi East", "Embakasi Central"],
    "Embakasi Central": [
        "Embakasi East",
        "Embakasi West",
        "Embakasi North",
        "Embakasi South",
        "Makadara"
    ],
    "Makadara": ["Embakasi Central", "Kamukunji"],
    "Kamukunji": ["Makadara", "Starehe"],
    "Starehe": ["Westlands", "Kamukunji", "Kibra", "Mathare"],
    "Mathare": ["Starehe", "Ruaraka"],
    "Ruaraka": ["Westlands", "Roysambu", "Kasarani", "Mathare"]
}

assignment = {}

def is_valid(subcounty, colour):
    for neighbour in neighbours[subcounty]:
        if neighbour in assignment and assignment[neighbour] == colour:
            return False
    return True

def solve(subcounties):
    if len(assignment) == len(subcounties):
        return True

    unassigned = [s for s in subcounties if s not in assignment]
    current = unassigned[0]

    for colour in colours:
        if is_valid(current, colour):
            assignment[current] = colour

            if solve(subcounties):
                return True

        
            del assignment[current]

    return False

subcounties = list(neighbours.keys())

if solve(subcounties):
    print("Solution Found:\n")

    used_colours = set()

    for subcounty in assignment:
        print(f"{subcounty} -> {assignment[subcounty]}")
        used_colours.add(assignment[subcounty])

    print(f"\nMinimum colours used: {len(used_colours)}")

else:
    print("No solution found.")
