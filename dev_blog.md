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



**Dec 16, 2026, night – main and result**
- Program now runs until the end. The command I ran was: python itinerary.py places.csv days.csv
- I decided to use visited as a dict of sets because my friends and my boyfriend each have their own list of places seen. All the friends days share one set, so a place is not repeated for them, and my boyfriend's set starts empty so he can still see places my friends already saw.
- Bug: days with no stops printed only the date and never said "nothing fits". I had put the "nothing fits" check inside the loop over the stops, so a day with no stops never reached it. I moved the check before the loop (if not stops) so empty days print it.
- Result: every day in days.csv now prints. Days that come after the places run out say "nothing fits", which is expected, since each group can only see each place once and I only have 19 places. The friends run out of places on their fourth day, and my boyfriend on his fourth.
- Something I didn't think about: when I wrote places.csv I gave every park and beach opening hours of 0 to 24 mechanically, without asking whether that was reasonable. A place being open 24 hours means the planner would happily send us to a beach at 3 a.m. I changed the parks and beaches to realistic hours (about 5:00 or 6:00 to 22:00).
- Checking the result: I went through the printed itinerary by hand. For every day I checked that the stops are in time order, that nothing starts before the day's start or ends after its end, and that no place shows up twice for the same group. All three passed.
- I also checked opening hours stop by stop against places.csv. For example, the Palácio Anchieta visit (11:42-12:42) falls inside its 9-17 hours, and the beaches and parks fall inside their 5/6-22 hours.
- I spot-checked two travel gaps by hand with the formula: home to Curva da Jurema is about 14 minutes (so arriving at 13:14 on Dec 28 matches), and Praia da Costa to Mercado da Vila Rubim is 28 minutes (12:28 to 12:56). Both matched the program.
- Every place was used exactly once per group (19 for the friends, 19 for my boyfriend), which is why the later days print "nothing fits". 
- Greedy showed up in my real data: on Jan 5 my boyfriend's highest-scored place, the Convento da Penha (10), could have fit on its own (it closes at 17:00 and I'd be there around 15:26). But the Paneleiras has a better ratio (9 / 73 minutes vs 10 / 116), so greedy took it first, and after that the Convento no longer fit before closing. It ended up on Jan 6, so nothing was lost, but it's an example of an early choice using up time that a better place needed.
- Daju Bistro and Ladolina are basically at the same spot, so the 0-minute travel between them is realistic, not a data error.

What it printed:

2026-12-28 friends
  13:14-13:59 Curva da Jurema (score 5)
  14:01-15:01 Fuscafe (score 6)
  15:06-15:46 Praca do Papa (score 4)
  15:51-17:21 Daju Bistro (score 8)
  17:21-18:51 Ladolina (score 7)
  18:57-20:12 Parque Pedra da Cebola (score 6)
2026-12-29 friends
  09:11-10:41 Praia da Ilha do Frade (score 7)
  10:58-12:28 Praia da Costa (score 8)
  12:56-13:56 Mercado da Vila Rubim (score 6)
  13:57-14:27 Escadaria de Sao Diogo (score 3)
  14:30-15:00 Catedral Metropolitana de Vitoria (score 3)
  15:04-15:49 Parque Moscoso (score 4)
  16:07-17:37 Ilha das Caieiras (score 8)
  18:21-19:51 Praia de Itapua (score 6)
2026-12-30 friends
  09:13-10:13 Paneleiras de Goiabeiras (score 5)
  10:39-12:09 Convento da Penha (score 6)
  12:11-13:11 Parque da Prainha (score 4)
  13:36-14:36 Palacio Anchieta (score 4)
  14:38-15:38 Parque Gruta da Onca (score 3)
2027-01-02 friends
  nothing fits
2027-01-03 friends
  nothing fits
2027-01-04 friends
  nothing fits
2027-01-05 bf
  15:13-16:13 Paneleiras de Goiabeiras (score 9)
  16:29-17:09 Praca do Papa (score 7)
  17:19-18:19 Parque da Prainha (score 7)
  18:33-19:18 Curva da Jurema (score 5)
  19:38-20:23 Parque Moscoso (score 5)
2027-01-06 bf
  09:35-10:05 Catedral Metropolitana de Vitoria (score 6)
  10:08-10:38 Escadaria de Sao Diogo (score 6)
  10:39-11:39 Mercado da Vila Rubim (score 8)
  11:42-12:42 Palacio Anchieta (score 8)
  13:06-14:36 Convento da Penha (score 10)
  14:39-16:09 Praia da Costa (score 6)
  16:32-17:47 Parque Pedra da Cebola (score 6)
  18:03-19:33 Ilha das Caieiras (score 7)
2027-01-07 bf
  09:14-10:14 Fuscafe (score 4)
  10:36-11:36 Parque Gruta da Onca (score 5)
  12:04-13:34 Praia da Ilha do Frade (score 5)
  13:41-15:11 Daju Bistro (score 6)
  15:11-16:41 Ladolina (score 5)
  17:10-18:40 Praia de Itapua (score 5)
2027-01-08 bf
  nothing fits
2027-01-09 bf
  nothing fits
2027-01-10 bf
  nothing fits
2027-01-11 bf
  nothing fits
2027-01-12 bf
  nothing fits

- Next: greedy failure

**Dec 16, 2026 – Greedy failure experiment and runtime** 

- I made a two-place test where greedy should lose. The day runs from 09:00 to 13:00 and home is at (0, 0). The Cafe is close and quick (30 minute visit, score 3). The Museum is farther and takes much longer (180 minute visit, score 10).

- Expected: greedy compares ratios. The Cafe is 3 / 40 = 0.075 and the Museum is 10 / 204 = 0.049, so it picks the Cafe and leaves at 09:40. From there the Museum would end at 12:54 and getting home would take until 13:18, after the 13:00 end, so it no longer fits. The plan is just the Cafe, with score 3. Going straight to the Museum instead would arrive at 09:24, leave at 12:24, and be home at 12:48, for a score of 10.

- Running python itinerary.py fail_places.csv fail_day.csv gave 2026-12-28 friends, 09:10-09:40 Cafe (score 3). It matches the expected result: only the Cafe, and no Museum.

- Professor Brooks suspected that maximizing the total score might need dynamic programming, and this test shows he was right to suspect it. Greedy only looks at the best ratio right now and never reconsiders. In this example that made it pick the Cafe (score 3) and then lose the Museum (score 10), because after the Cafe there was no longer time to visit the Museum and get home. A better plan existed (go straight to the Museum for 10), and greedy missed it. So my rule is not an optimal algorithm, and I am not claiming otherwise. To find the best total score you would have to compare whole plans, not single next steps. That is what dynamic programming (over sets of visited places) could do, but its number of states doubles with every extra place, and the general problem is hard, so it is outside this exercise. 

- I kept greedy because it is simple, fast, and gives a good plan for a trip, and I document where it fails. I saw the same effect in my real data: on Jan 5 the Convento da Penha would have fit by itself, but the Paneleiras had a better ratio, so greedy took it first and the Convento no longer fit before it closed. It ended up on Jan 6, so nothing was lost.


- Runtime: n places and d days: check stop and travel minutes take constant time. Each pass of plan day looks at all n places, and there are at most n passes, so plan day is O(n²). main calls it once per day, so the program is O(d · n²).