**Dec 14, 2026 – Greedy itinerary planner concept**

I am building planner for my winter break. Three groups of visitors come back to back (my two friends, then one friend alone, then my boyfriend), and I want a day-by-day plan for showing them around Vitoria and Vila Velha. I have a list of places, each with a location, a visit time, opening hours, and two scores from 0 to 10: one for my friends and one for my boyfriend. He is visiting Brazil for the first time, so touristy places score higher for him.

The greedy rule: each day starts at Praia de Camburi, which is close enough to my home. From wherever I am, I look at every place that could still work and pick the one with the best ratio of score to time, where time = travel time + visit time. Then I go there, update the clock and my position, and repeat until nothing fits. I never go back and reconsider an earlier choice, which is what makes it greedy.

A place counts as "could still work" only if all of these are true:
- This group hasn't visited it yet. Each group has its own visited list, so a place my friends saw is still available for my boyfriend.
- It is open when I would arrive. I don't wait for places to open.
- I can finish the visit before it closes.
- After the visit I still have time to get back to Praia de Camburi before the day ends.

Why a ratio and not just the score: a place worth 9 points that takes 4 hours is worse per minute than a place worth 5 points that takes 30 minutes. The ratio favors places that give a lot of value for the time they use.

Details I decided:
- All times are stored as minutes since midnight, so comparing and adding times is plain arithmetic.
- Travel time is an estimate. I treat latitude and longitude as a flat grid (1 degree is about 111 km) and multiply the distance by 4.2 minutes per km to account for real streets and traffic. That gives about 3 minutes per km at 20 km/h in city traffic, times 1.4 because streets are longer than straight lines.

- Days are listed in a file, so Dec 31 and Jan 1 are just left out, and arrival days have later start times.

Limitation: greedy isn't guaranteed to find the best plan. A small early pick can use up the time a bigger one needed. Professor Brooks replied to my proposal email suspecting dynamic programming might be needed for the best total score. I plan to build a small example where greedy loses, and I will document why I think greedy is still reasonable here.

-Test data: I made a small fake world with six places around a pretend home at (0, 0), so I can predict every result by hand. Each place tests one rule: the Museum closes at 18:00, the Bar opens at 18:00 (so it's skipped if I arrive earlier), and the Market closes at 12:00 (so it only fits in the morning). Cafe and Market tie on the first pass, which tests that the first place in the file wins. The test days use two friends days in a row to check that the visited list carries over, and one boyfriend day with a late start to check that his list starts empty. A separate two-place file shows a case where greedy gives a worse plan than the best one.

**Dec 14, 2026 – Adding my real data**

-I created places.csv and days.csv, the two input files for the planner. places.csv has 19 places in Vitória and Vila Velha, including some of my own favorites and the classic tourist spots. Each place has coordinates, a visit time, opening and closing hours, and two scores from 0 to 10, one for my friends and one for my boyfriend. I gave the historic and touristy places a higher score for him since it's his first time in Brazil, and the beaches and seafood a higher score for my friends. days.csv has 14 days: six friends days (Dec 28 to 30 and Jan 2 to 4) and eight boyfriend days (Jan 5 to 12). I left out Dec 31 and Jan 1 because I have plans, and the two arrival days (Dec 28 and Jan 5) start later.

- I wrote the data before running any code, so I can't tune the scores to get a nicer-looking plan.

- What to expect: my friends share one visited list across six days, so they will probably run out of places after about three days. My boyfriend starts with an empty list, so he gets all 19 places again. If a day prints "nothing fits", that means the planner ran out of places, not that something is broken.

- Next I will load the files in Python and check that the times and scores come out as numbers.

**Dec 15, 2026, morning - Adding loaders and formtting time**
- Fixed test csv extension that I had wrong
- Storing times as minutes since midight to easily deal with integers 
- Time checked for three different formats and works

**Dec 15, 2026, morning - Adding travel time formula**
- Wrote the function to estimate traveling time and tested with test files
- The function uses ceiling so the estimate is never short and you don't risk being late
- A limitation is that roads are not straight lines so MINUTES_PER_KM is only an estimate
- Travel time is the straight-line distance between two points with the constants explained in previous entries. A flat grid is good enough inside one city, because things are only a few km apart, so Earth's curve changes by a negligible amount.

**Dec 15, 2026 – Adding check_stop**

- check_stop decides if I can visit a place from where I am right now. It returns None if any of these is true: I'd arrive before it opens, I'd leave after it closes, or I wouldn't have time to get back home before the day ends. Otherwise it returns (arrive, leave). There is no waiting a place that isn't open yet is just not a candidate at that moment.

- Bugs: first I got None for every place because I'd left HOME_LAT and HOME_LON set to Praia de Camburi while my test places are around (0, 0), so home was thousands of km away and the get-home check rejected everything. I set the home constants to 0 for testing and I'll switch them back for the real data.

- Tests: I tested each rejection reason separately and all matched my hand calculations: Market at 09:00 gives (560, 620), Market at 11:00 gives None (closes at 12:00), Museum at 09:00 gives None (opens at 10:00), Museum at 10:00 gives (624, 714), Bar at 09:00 gives None (opens at 18:00), and Beach with the day ending at 10:00 gives None (no time to get home).

- Next is the greedy loop in plan day.

**Dec 15, 2026, night – plan_day the main greedy loop**

- The function plans one day. It starts at the day's start time at home, then repeats: go through every place this group hasn't visited, ask check_stop if it works from where I am right now, compute score / (leave - now) for the ones that do, and pick the best. I record that stop, add it to the group's visited set, move the clock to its leave time and my position to the place, and repeat. When nothing passes check_stop the day ends. Ties go to the first place in the file because I use >.

- Bugs: I had the "pick the best / stop the day" block indented inside the for loop, so it ran after every single place instead of once after looking at all of them. I also  used append on a set, and used the loop variable (the last place in the file) instead of the winner when updating the time and position. The last two were using leave instead of best_leave, and putting the ratio in the stop instead of the score.

Expected results on the test data (home at 0,0):
- Dec 28 (friends): Cafe 09:10-09:40, Market 09:55-10:55, Museum 11:12-12:42, Beach 13:19-15:49, which in minutes is [('Cafe', 550, 580, 3), ('Market', 595, 655, 6), ('Museum', 672, 762, 5), ('Beach', 799, 949, 8)].
- Dec 29 (friends, same visited set): [] because everything the friends can reach is already visited and the Bar never fits.
- Jan 5 (boyfriend, new empty set): [('Museum', 924, 1014, 9), ('Cafe', 1028, 1058, 3), ('Bar', 1084, 1204, 4)].
- The Cafe and the Market tie at 0.075 on the first pass, and the Cafe wins because it comes first in the file.

What it printed: 
[('Cafe', 550, 580, 3), ('Market', 595, 655, 6), ('Museum', 672, 762, 5), ('Beach', 799, 949, 8)]
[]
[('Museum', 924, 1014, 9), ('Cafe', 1028, 1058, 3), ('Bar', 1084, 1204, 4)]

Next: main and printing the itinerary in HH:MM.