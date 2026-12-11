# Lesson 3 script: (speaker, spoken text for TTS, on-screen caption)
import json
S = [
 # 0 hook
 [("rayan","My test says the average response time is half a second. That's great, right?","My test says: AVERAGE response time = half a second. Great, right?"),
  ("cyrukh","Not so fast. Nine users got about a quarter of a second, and one user waited three whole seconds. The average hides that.","Not so fast. 9 users got ~0.25 s, and 1 user waited 3 SECONDS. The average hides that."),
  ("cyrukh","I'm Cy Rookh, this is Rayan, and this is Lesson three of J Meter from Zero: read your results like a pro.","I'm CyRukh, this is Rayan, and this is Lesson 3 of JMeter from Zero: read results like a PRO.")],
 # 1 plan + promise
 [("cyrukh","Today: two reports, the Summary Report and the Aggregate Report. Then average, median, percentiles, throughput and errors.","Today: Summary Report + Aggregate Report. Then average, median, percentiles, throughput, errors."),
  ("cyrukh","And stay till the end: the last tip tells you which numbers to put in your test report.","Stay till the end: the last tip = which numbers to put in your test REPORT."),
  ("rayan","Same safe target as last time?","Same safe target as last time?"),
  ("cyrukh","Yes. Your own little server on localhost, port eight thousand. Only test what you own, or have permission to test.","Yes: your own server, localhost port 8000. Only test what you OWN or have permission to test.")],
 # 2 summary report
 [("cyrukh","First, the Summary Report you added in Lesson two. It shows one row for each request name.","Summary Report (from Lesson 2): one row per request name."),
  ("cyrukh","Samples is how many requests ran. Average, Min and Max are response times, in milliseconds.","# Samples = how many requests ran.  Average / Min / Max = response times in ms."),
  ("cyrukh","Standard deviation shows how spread out the times are. Error percent is the share of requests that failed. And Throughput is requests per second, or per minute.","Std. Dev. = how spread out.  Error % = share that failed.  Throughput = requests per second (or minute).")],
 # 3 aggregate report
 [("cyrukh","Now add an Aggregate Report. Right click the Thread Group, Add, Listener, Aggregate Report.","Right-click Thread Group > Add > Listener > Aggregate Report"),
  ("cyrukh","It shows the same kind of totals, plus the median, and the ninety, ninety five and ninety nine percent lines.","Same totals, PLUS: Median, 90% Line, 95% Line, 99% Line."),
  ("rayan","More columns. Okay, what do they actually mean?","More columns... what do they actually MEAN?")],
 # 4 the example
 [("cyrukh","Let's use ten simple response times. Nine requests take between two hundred and two hundred eighty milliseconds.","Example: 10 response times. 9 requests take 200 to 280 ms."),
  ("cyrukh","And one request takes three thousand milliseconds. That's three seconds.","And 1 request takes 3000 ms. That's 3 SECONDS."),
  ("rayan","So, one slow user.","So: ONE slow user.")],
 # 5 average
 [("cyrukh","Average: add them all up, and divide by ten. Five hundred sixteen milliseconds.","AVERAGE: add them all, divide by 10 = 516 ms."),
  ("cyrukh","But look. Not one single user waited five hundred sixteen milliseconds. Nine were much faster, and one was much slower.","But NOBODY waited 516 ms. 9 were much faster, 1 was much slower."),
  ("rayan","So the average describes nobody!","So the average describes NOBODY!")],
 # 6 median
 [("cyrukh","Median: sort the times from fast to slow, and take the middle one. Here, about two hundred forty milliseconds.","MEDIAN: sort fast to slow, take the MIDDLE. Here: about 240 ms."),
  ("cyrukh","Half the requests were faster, half were slower. One very slow request can't drag it up.","Half were faster, half slower. One very slow request can't drag it up.")],
 # 7 percentiles
 [("cyrukh","The ninety percent line: ninety percent of the requests took no more than this time. Here, two hundred eighty milliseconds.","90% LINE: 90% of requests took NO MORE than this. Here: 280 ms."),
  ("cyrukh","The ninety five and ninety nine percent lines show your slowest users. Here, both are three thousand.","95% and 99% lines show your SLOWEST users. Here: both 3000 ms."),
  ("rayan","So one user in ten waited three seconds. The average never told me that!","So 1 user in 10 waited 3 seconds. The average never told me that!")],
 # 8 throughput + errors
 [("cyrukh","Throughput is how many requests per second your server handled during the test.","THROUGHPUT = requests per second your server handled during the test."),
  ("cyrukh","Error percent is how many failed. Fast answers don't help if they're errors.","ERROR % = how many failed. Fast answers don't help if they're errors!"),
  ("rayan","So check errors first, then the times.","So: check ERRORS first, then the times."),
  ("cyrukh","Exactly. And don't judge a server by ten requests. Run a longer test, with more samples, before you decide.","Exactly. And don't judge by 10 requests: run longer, with more samples, before you decide.")],
 # 9 last tip
 [("cyrukh","Now the tip I promised. In your report, don't write just the average.","The tip: in your report, DON'T write just the average."),
  ("cyrukh","Write the ninety or ninety five percent line, the error percent, and the throughput, for a stated number of users.","Write: 90% or 95% line + Error % + Throughput, for a stated number of users."),
  ("cyrukh","For example: with ten users, ninety five percent of requests took under one second, with zero errors.","Example: \"With 10 users, 95% of requests took under 1 second, with 0% errors.\""),
  ("rayan","That's a sentence my manager understands!","That's a sentence my manager understands!")],
 # 10 quiz
 [("cyrukh","Quick quiz! Nine requests take two hundred milliseconds, and one takes three seconds. Which number shows that slow user: the median, or the ninety nine percent line? Pause, and answer.","QUIZ: 9 requests take 200 ms, 1 takes 3 s. Which shows the slow user: Median or 99% Line?"),
  ("rayan","The ninety nine percent line!","The 99% Line!"),
  ("cyrukh","Correct! Next: Error percent says five. Is that good news?","Correct! Next: Error % = 5. Good news?"),
  ("rayan","No! Five out of every hundred requests failed.","No! 5 out of every 100 requests FAILED.")],
 # 11 recap
 [("rayan","So: averages hide slow users. The median is the middle. Percentiles show the slow ones. And always check errors.","Recap: averages hide slow users. Median = middle. Percentiles = the slow ones. Check ERRORS."),
  ("cyrukh","Exactly. In Lesson four, we make users more realistic, with ramp-up, loops and think time.","Next, Lesson 4: realistic users. Ramp-up, loops and THINK TIME."),
  ("cyrukh","What was your ninety percent line? Tell me in the comments. Subscribe to Cy Rookh, and see you in Lesson four.","What was YOUR 90% line? Tell me in the comments! Subscribe to CyRukh.")],
]
json.dump([[f"{w.capitalize()}: {sp}" for w, sp, c in sc] for sc in S], open("lines.json", "w"), indent=1)
json.dump([[c for w, sp, c in sc] for sc in S], open("captions.json", "w"), indent=1, ensure_ascii=False)
print(sum(len(sp.split()) for sc in S for w, sp, c in sc), "words")
