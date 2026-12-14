import json
S = [
 [("rayan","My J Meter test starts all ten users in the same second.","My test starts ALL 10 users in the SAME second."),
  ("cyrukh","Real people don't do that. Let's make your users realistic.","Real people don't do that. Make them REALISTIC!")],
 [("cyrukh","Ramp-up is how many seconds J Meter takes to start all users.","RAMP-UP = seconds to start ALL users."),
  ("cyrukh","Ten users, ten seconds: one new user every second.","10 users, 10 s = 1 new user EVERY second.")],
 [("cyrukh","By default, each user clicks nonstop. Real people pause to read.","By default each user clicks NONSTOP."),
  ("cyrukh","Add a timer for think time, like a Uniform Random Timer: one to three seconds.","Add a TIMER: Uniform Random = 1 to 3 s pause."),
  ("rayan","And timers in the same scope add up!","And timers in the same scope ADD UP!")],
 [("cyrukh","Every setting is in the full Lesson four. Link in the description.","Every setting: full Lesson 4. Link in description!"),
  ("cyrukh","Follow Cy Rookh, and comment J Meter for my free cheat sheet.","Follow + comment JMETER for my free cheat sheet!")],
]
json.dump([[f"{w.capitalize()}: {sp}" for w, sp, c in sc] for sc in S], open("lines.json", "w"), indent=1)
json.dump([[c for w, sp, c in sc] for sc in S], open("captions.json", "w"), indent=1, ensure_ascii=False)
