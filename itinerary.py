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
    pass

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
    pass

def format_time(minutes_since_midnight):
    """Turns minutes since midnight into text for printing.

    Args:
        minutes_since_midnight: whole minutes, for example 570.

    Returns:
        A string in HH:MM form, for example "09:30".

    Runtime: O(1).
    """
    pass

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
    pass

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
    pass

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
    pass 