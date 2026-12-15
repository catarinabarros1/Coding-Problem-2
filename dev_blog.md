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