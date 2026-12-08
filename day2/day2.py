results = [
    ("Maya", 24.6),
    ("Jack", 22.4),
    ("Ethan", 25.1),
    ("Sofia", 21.9),
    ("Liam", 23.7),
    ("Ava", 22.8),
    ("Noah", 26.2)
]



def analyze_results(results):
    # Sort the results from fastest → slowest.
    # Determine the winner and winning time.
    # Extract the top 3 names using slicing.
    # Determine the slowest racer.
    # Calculate the difference between the fastest and slowest times.
    # Use tuple unpacking somewhere in your solution.

    ordered = [] #this will store tuples that are ordered

    for item in results:
        name, time = item
        sub = (time, name) #rearrange
        ordered.append(sub)

    ordered = sorted(ordered)

    times = []
    names = []
    for time, name in ordered:
        time = float(time)
        times.append(time)
        names.append(name)

    output = {
        "winner": names[0],
        "winning_time": times[0],
        "podium": names[:3],
        "slowest": names[-1],
        "time_spread": round(times[-1] - times[0], 1)
    }

    return output


print(analyze_results(results=results))
        

