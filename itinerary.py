import csv, math, sys
KM_PER_DEGREE = 111 
MINUTES_PER_KM = 4.2
HOME_LAT = -20.2780
HOME_LON = -40.2750

def load_places(csv_path):
    """Reads the places file into a list of dictionaries.

    Converts lat and lon to floats, visit_min and both scores to ints,
    and opens and closes from hours to minutes since midnight.

    Args:
        csv_path: path to places.csv.

    Returns:
        A list with one dictionary per place, with keys name, lat, lon,
        visit_min, opens, closes, score_friends, score_bf.

    Runtime: O(n) for n places.
    """
    with open(csv_path, mode='r', newline='', encoding='utf-8') as file:
        reader = csv.DictReader(file)
        places =[]
        for row in reader:
            row["lat"]=float(row["lat"]) 
            row["lon"]=float(row["lon"])
            row["visit_min"]=int(row["visit_min"])
            row["opens"]=round(float(row["opens"]) *60)
            row["closes"]=round(float(row["closes"]) *60)
            row["score_friends"]=int(row["score_friends"])
            row["score_bf"]=int(row["score_bf"])
            places.append(row)
    return places
            

def load_days(csv_path):
    """Reads the days file into a list of dictionaries.

    Converts start and end from hours to minutes since midnight.

    Args:
        csv_path: path to days.csv.

    Returns:
        A list with one dictionary per day, in file order, with keys
        date, group, start, end.

    Runtime: O(d) for d days.
    """
    with open(csv_path, mode='r', newline='', encoding='utf-8') as file:
        reader = csv.DictReader(file)
        days =[]
        for row in reader:
            row["start"]=round(float(row["start"]) *60)
            row["end"]=round(float(row["end"]) *60)
            days.append(row)
    return days
            

def format_time(minutes_since_midnight):
    """Turns minutes since midnight into text for printing.

    Args:
        minutes_since_midnight: whole minutes, for example 570.

    Returns:
        A string in HH:MM form, for example "09:30".

    Runtime: O(1).
    """
    hours = minutes_since_midnight//60
    leftover = minutes_since_midnight%60
    return f"{hours:02d}:{leftover:02d}"

def travel_minutes(p1, p2):
    """Estimates the travel time between two points.

    Treats latitude and longitude as a flat grid (111 km per degree)
    and multiplies the distance by 4.2 minutes per km.

    Args:
        p1: (lat, lon) of the starting point.
        p2: (lat, lon) of the destination.

    Returns:
        Whole minutes, rounded up.

    Runtime: O(1).
    """
    lat1, lon1 = p1
    lat2, lon2 = p2
    north_south_km = (lat2-lat1)*KM_PER_DEGREE
    east_west_km = (lon2-lon1)*KM_PER_DEGREE
    dist = math.sqrt((north_south_km*north_south_km) + (east_west_km*east_west_km))
    return math.ceil(dist*MINUTES_PER_KM)

def check_stop(place, now, curr_p, day_end):
    """Checks whether a place can be visited from the current position.

    A place is rejected if we would arrive before it opens, if the visit
    would end after it closes, or if there would not be time to travel
    back to HOME_LAT, HOME_LON before the day ends.

    Args:
        place: one place dictionary from load_places.
        now: current time in minutes since midnight.
        curr_p: (lat, lon) of where we are now.
        day_end: the day's end in minutes since midnight.

    Returns:
        (arrive, leave) in minutes since midnight, or None if the place
        cannot be visited.

    Runtime: O(1).
    """
    arrive = now + travel_minutes(curr_p, (place["lat"], place["lon"]))
    leave = arrive + place["visit_min"]
    if arrive < place["opens"]:
        return None # not a candidate, it is not open
    if leave > place["closes"]:
        return None # doesnt make sense to leave after a place is already closed
    home_time = leave + travel_minutes((place["lat"], place["lon"]), (0, 0)) #0, 0 for testing
    if home_time > day_end:
        return None
    return (arrive, leave)


def plan_day(day, places, visited):
    """Plans one day with the greedy rule.

    Repeatedly picks the place with the highest score / (leave - now)
    among the places this group has not visited that pass check_stop,
    moves there, and repeats until nothing fits. Ties go to the place
    that comes first in the file. Adds each chosen place's name to
    visited.

    Args:
        day: one day dictionary from load_days.
        places: the list from load_places.
        visited: set of place names this day's group has already seen.
            It is changed in place.

    Returns:
        A list of stops (name, arrive, leave, score), in order. The list
        is empty if nothing fits.

    Runtime: O(n^2) for n places, since each pass scans all n places and
    there are at most n passes.
    """
    pass


if __name__ == "__main__":
    days = load_days("test_days.csv")
    places = load_places("test_places.csv")
    print(places)
    last_place = places[0]
    places = {p["name"] : p for p in load_places("test_places.csv")}

    home = (0, 0)

    print(check_stop(places["Market"], 540, home, 1200)) # (560, 620)

    print(check_stop(places["Market"], 660, home, 1200)) # None

    print(check_stop(places["Museum"], 540, home, 1200)) # None

    print(check_stop(places["Museum"], 600, home, 1200)) # (624, 714)

    print(check_stop(places["Bar"], 540, home, 1200)) # None

    print(check_stop(places["Beach"], 540, home, 600)) # None