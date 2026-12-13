# Lesson 4 script: (speaker, spoken text for TTS, on-screen caption)
import json
S = [
 # 0 hook
 [("rayan","In my last test, all ten users started at the same second, and fired requests nonstop. Real people don't do that, right?","In my test, all 10 users started at the SAME second and fired requests NONSTOP. Real people don't do that... right?"),
  ("cyrukh","Right. Real people arrive a few at a time, and they pause to read and type. Today we copy that.","Right. Real people arrive a few at a time, and PAUSE to read and type. Today we copy that."),
  ("cyrukh","I'm Cy Rookh, this is Rayan, and this is Lesson four of J Meter from Zero: realistic users.","I'm CyRukh, this is Rayan, and this is Lesson 4 of JMeter from Zero: REALISTIC users.")],
 # 1 plan + promise
 [("cyrukh","Three settings today: ramp-up, loops or duration, and think time with timers.","3 settings today: RAMP-UP, LOOPS or DURATION, and THINK TIME with timers."),
  ("cyrukh","Stay till the end: the last tip is a timer mistake that quietly makes your users wait much longer than you planned.","Stay till the end: the last tip = a TIMER MISTAKE that makes users wait much longer than you planned."),
  ("rayan","Same safe target?","Same safe target?"),
  ("cyrukh","Yes. Your own little server on localhost, port eight thousand. Only test what you own, or have permission to test.","Yes: your own server, localhost port 8000. Only test what you OWN or have permission to test.")],
 # 2 thread group fields
 [("cyrukh","Open your test plan from Lesson two, and click the Thread Group.","Open your test plan from Lesson 2 and click the THREAD GROUP."),
  ("cyrukh","Three fields matter today. Number of Threads: that's your virtual users. Ramp-up period, in seconds. And Loop Count.","3 fields: Number of Threads (= virtual users), Ramp-up period (seconds), Loop Count.")],
 # 3 ramp-up
 [("cyrukh","Ramp-up period is how many seconds J Meter takes to start all the users.","RAMP-UP = how many seconds JMeter takes to START all the users."),
  ("cyrukh","Ten users with a ramp-up of ten seconds: one new user starts every second.","10 users, ramp-up 10 s: one new user starts every SECOND."),
  ("rayan","And a ramp-up of zero?","And ramp-up = 0?"),
  ("cyrukh","Then all ten start at once, like a stampede. That's useful for a spike test, but not for normal traffic.","All 10 start at ONCE, like a stampede. Useful for a SPIKE test, not for normal traffic.")],
 # 4 ramp-up rule
 [("cyrukh","Here's the simple rule. Time between users equals ramp-up, divided by the number of threads.","Rule: time between users = RAMP-UP / THREADS"),
  ("cyrukh","One hundred users, with a ramp-up of two hundred seconds: a new user every two seconds.","100 users, ramp-up 200 s: a new user every 2 SECONDS."),
  ("rayan","So the load grows slowly, and I can see when the server starts to struggle.","So the load grows SLOWLY, and I can see when the server starts to struggle.")],
 # 5 loops
 [("cyrukh","Next, Loop Count: how many times each user repeats the steps in the Thread Group.","LOOP COUNT = how many times each user REPEATS the steps."),
  ("cyrukh","Ten users, loop count five, and one H T T P Request. That's fifty requests in total.","10 users x loop count 5 x 1 HTTP Request = 50 requests in total."),
  ("rayan","Threads, times loops, times requests. Easy!","Threads x Loops x Requests. Easy!")],
 # 6 duration
 [("cyrukh","For real tests, it's often better to run for a fixed time. Tick Infinite next to Loop Count.","Run for a fixed TIME: tick INFINITE next to Loop Count."),
  ("cyrukh","Then tick Specify Thread lifetime, and set Duration in seconds. Three hundred seconds is five minutes.","Then tick SPECIFY THREAD LIFETIME and set DURATION (seconds): 300 s = 5 minutes."),
  ("rayan","So the users keep going, and stop by themselves when the time is up.","So users keep going, and STOP by themselves when the time is up.")],
 # 7 think time
 [("cyrukh","Now think time. By default, a J Meter user runs its requests one after another, with no pause at all.","THINK TIME. By default, a JMeter user sends requests one after another, with NO PAUSE."),
  ("cyrukh","Real people read, scroll and type between clicks. That pause is called think time, and J Meter adds it with timers.","Real people read, scroll and type. That pause = THINK TIME. JMeter adds it with TIMERS."),
  ("rayan","So without pauses, my ten users hit the server much harder than ten real people would.","So without pauses, my 10 users hit the server much HARDER than 10 real people.")],
 # 8 constant timer
 [("cyrukh","Right click the Thread Group, Add, Timer, Constant Timer.","Right-click Thread Group > Add > Timer > Constant Timer"),
  ("cyrukh","Set Thread Delay to two thousand milliseconds. Now each user waits two seconds before every request.","Thread Delay = 2000 ms. Each user now waits 2 SECONDS before every request."),
  ("rayan","But real people don't all wait exactly two seconds.","But real people don't all wait EXACTLY 2 seconds.")],
 # 9 uniform random timer
 [("cyrukh","True. So use a Uniform Random Timer instead. Constant Delay Offset: one thousand. Random Delay Maximum: two thousand.","Use a UNIFORM RANDOM TIMER: Constant Delay Offset = 1000 ms, Random Delay Maximum = 2000 ms."),
  ("cyrukh","Each pause is the offset, plus a random part up to the maximum. So, anywhere between one and three seconds.","Pause = offset + a random part up to the maximum: anywhere from 1 to 3 SECONDS."),
  ("rayan","Different every time, just like real people!","Different every time, just like real people!"),
  ("cyrukh","And good news: timer pauses are not counted in a request's response time.","Good news: timer pauses are NOT counted in a request's response time.")],
 # 10 last tip
 [("cyrukh","Now the tip I promised. Timers in the same scope add up.","The tip: timers in the same scope ADD UP."),
  ("cyrukh","If you leave the Constant Timer of two seconds and add the Random Timer of one to three seconds, every request now waits three to five seconds.","Constant 2 s + Random 1 to 3 s = every request waits 3 to 5 SECONDS!"),
  ("cyrukh","And a timer directly under the Thread Group runs before every sampler in it, not just one.","A timer under the Thread Group runs before EVERY sampler in it, not just one."),
  ("rayan","So I keep one timer, and check where it sits in the tree.","So: keep ONE timer, and check WHERE it sits in the tree.")],
 # 11 quiz
 [("cyrukh","Quick quiz! Twenty users, ramp-up sixty seconds. How often does a new user start? Pause, and answer.","QUIZ: 20 users, ramp-up 60 s. How often does a new user start?"),
  ("rayan","Every three seconds!","Every 3 seconds!"),
  ("cyrukh","Correct! Next: ten users, loop count three, and two H T T P Requests. How many requests in total?","Correct! Next: 10 users, loop count 3, 2 HTTP Requests. How many requests in total?"),
  ("rayan","Ten times three times two. Sixty!","10 x 3 x 2 = 60!")],
 # 12 recap
 [("rayan","So: ramp-up starts users slowly. Loops or duration decide how long. And timers add think time.","Recap: RAMP-UP starts users slowly. LOOPS or DURATION = how long. TIMERS add think time."),
  ("cyrukh","Exactly. In Lesson five: assertions. Because a two hundred OK can still be the wrong page.","Next, Lesson 5: ASSERTIONS. Because a 200 OK can still be the WRONG page."),
  ("cyrukh","What ramp-up will you try first? Tell me in the comments. Subscribe to Cy Rookh, and see you in Lesson five.","What ramp-up will YOU try first? Tell me in the comments! Subscribe to CyRukh.")],
]
json.dump([[f"{w.capitalize()}: {sp}" for w, sp, c in sc] for sc in S], open("lines.json", "w"), indent=1)
json.dump([[c for w, sp, c in sc] for sc in S], open("captions.json", "w"), indent=1, ensure_ascii=False)
print(sum(len(sp.split()) for sc in S for w, sp, c in sc), "words")
