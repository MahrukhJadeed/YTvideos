# Lesson 2 script: (speaker, spoken text for TTS, on-screen caption)
import json
S = [
 # 0 hook
 [("rayan","I installed J Meter... and now I'm staring at an empty Test Plan. What do I even click?","I installed JMeter... and now I'm staring at an EMPTY Test Plan. What do I click?"),
  ("cyrukh","Today you build your first real test, and run ten virtual users. Step by step.","Today you build your FIRST real test and run 10 virtual users. Step by step."),
  ("cyrukh","I'm Cy Rookh, this is Rayan, and this is Lesson two of J Meter from Zero.","I'm CyRukh, this is Rayan, and this is Lesson 2 of JMeter from Zero.")],
 # 1 plan + promise
 [("cyrukh","Here's the plan. Add a Thread Group. Add an H T T P Request. Add two listeners. Save. And run.","The plan: Thread Group > HTTP Request > 2 Listeners > Save > Run."),
  ("cyrukh","And stay till the end: the last tip stops J Meter from freezing on you.","Stay till the end: the last tip stops JMeter from FREEZING on you."),
  ("rayan","But which website do I test?","But which website do I test?"),
  ("cyrukh","Only one you own, or have permission to test. The easiest is a tiny web server on your own computer.","Only one you OWN or have permission to test. Easiest: a tiny server on YOUR computer.")],
 # 2 local server
 [("cyrukh","If you have Python, open a terminal and type: python, dash m, h t t p dot server, eight thousand.","Got Python? In a terminal type:  python -m http.server 8000"),
  ("cyrukh","On Mac or Linux, you may need to type python three instead.","Mac / Linux: you may need  python3 -m http.server 8000"),
  ("cyrukh","Now a small web server is running on your computer, at localhost, port eight thousand. It's yours, so it's safe to test.","A small web server now runs at localhost, port 8000. It's YOURS, so it's safe to test."),
  ("rayan","Testing my own computer. Nobody else gets hurt!","Testing my own computer. Nobody else gets hurt!")],
 # 3 thread group
 [("cyrukh","Step one. Right click Test Plan, choose Add, then Threads, Users, then Thread Group.","Step 1: right-click Test Plan > Add > Threads (Users) > Thread Group"),
  ("cyrukh","Set Number of Threads to ten. That's ten virtual users.","Number of Threads (users): 10. That's 10 virtual users."),
  ("cyrukh","Ramp-up period: ten seconds. J Meter starts them gradually, about one new user every second.","Ramp-up period: 10 seconds. JMeter starts about 1 new user every second."),
  ("cyrukh","Loop Count: one. Each user runs the steps once.","Loop Count: 1. Each user runs the steps once."),
  ("rayan","So ten guests, arriving one per second, each ordering once.","So: 10 guests, arriving 1 per second, each ordering once!")],
 # 4 http request
 [("cyrukh","Step two. Right click the Thread Group, Add, Sampler, H T T P Request.","Step 2: right-click Thread Group > Add > Sampler > HTTP Request"),
  ("cyrukh","Protocol: h t t p. Server Name: localhost. Just the name, without h t t p colon slash slash.","Protocol: http.  Server Name: localhost  (just the name, no http://)"),
  ("cyrukh","Port Number: eight thousand. Method: GET. And Path: a single slash, for the home page.","Port Number: 8000.  Method: GET.  Path: /  (the home page)"),
  ("rayan","That's the order every guest places.","That's the ORDER every guest places.")],
 # 5 listeners
 [("cyrukh","Step three: the listeners, our waiter's notebook. Right click the Thread Group, Add, Listener, View Results Tree.","Step 3: right-click Thread Group > Add > Listener > View Results Tree"),
  ("cyrukh","Then add a Summary Report the same way.","Then add a Summary Report the same way."),
  ("cyrukh","View Results Tree shows every single request. Summary Report shows the totals.","View Results Tree = every single request.  Summary Report = the totals.")],
 # 6 save + run
 [("cyrukh","Step four: save. Click File, Save Test Plan as, and name it first test dot j m x.","Step 4: File > Save Test Plan as > first-test.jmx"),
  ("cyrukh","J M X is J Meter's test plan file. Save often.",".jmx = JMeter's test plan file. Save often!"),
  ("cyrukh","Now, press the green Start button.","Now press the green START button."),
  ("rayan","It's running! The counter at the top right shows how many threads are active.","It's running! The counter at the top right shows active threads.")],
 # 7 view results tree
 [("cyrukh","Open View Results Tree. A green icon means success. A red one means it failed.","View Results Tree:  GREEN = success,  RED = failed."),
  ("cyrukh","Click a request. Sampler result shows the response code. Two hundred means OK. And the load time, in milliseconds.","Sampler result: response code 200 = OK, plus load time in milliseconds."),
  ("cyrukh","The Response data tab shows exactly what the server sent back.","Response data tab = exactly what the server sent back."),
  ("rayan","All ten are green!","All 10 are GREEN!")],
 # 8 summary report
 [("cyrukh","Now open Summary Report. Samples: ten, one request from each user.","Summary Report: # Samples = 10 (1 request per user)."),
  ("cyrukh","Average, Min and Max: the response times in milliseconds. Error percent: zero. Throughput: requests per second.","Average / Min / Max = response times (ms).  Error % = 0.  Throughput = requests per second."),
  ("rayan","And if I see red?","And if I see RED?"),
  ("cyrukh","Check the server name and port, and make sure your little server is still running.","Check Server Name + Port, and make sure your server is still running.")],
 # 9 last tip
 [("cyrukh","Now the tip I promised. View Results Tree keeps every request and response in memory.","The tip: View Results Tree keeps EVERY request and response in memory."),
  ("cyrukh","That's great for checking your test with a few users. But the official J Meter guide says: don't use it during a real load test. It can slow down or freeze J Meter.","Great for checking with a few users. The official guide: DON'T use it during a real load test."),
  ("cyrukh","So: check your script with it, then disable it, and run big tests in command line mode.","Check with it > disable it > run big tests in CLI mode.")],
 # 10 quiz
 [("cyrukh","Quick quiz! Ten threads with a ramp-up of ten seconds. How fast do the users start? Pause, and answer.","QUICK QUIZ: 10 threads, ramp-up 10 seconds. How fast do users start?"),
  ("rayan","About one new user every second!","About 1 new user every second!"),
  ("cyrukh","Correct! Next: in Server Name, do you type localhost, or h t t p colon slash slash localhost?","Correct! In Server Name: localhost or http://localhost ?"),
  ("rayan","Just localhost. The protocol has its own box!","Just localhost. The protocol has its own box!")],
 # 11 recap
 [("rayan","So: Thread Group, H T T P Request, two listeners, save, run. My first test!","Recap: Thread Group, HTTP Request, 2 Listeners, Save, Run. My FIRST test!"),
  ("cyrukh","Exactly. In Lesson three, we read results like a pro: median, percentiles, and why averages lie.","Next, Lesson 3: read results like a pro. Median, percentiles, and why averages LIE."),
  ("cyrukh","Did your first test go green? Tell me in the comments. Subscribe to Cy Rookh, and see you in Lesson three.","Did your first test go green? Tell me in the comments! Subscribe to CyRukh.")],
]
json.dump([[f"{w.capitalize()}: {sp}" for w, sp, c in sc] for sc in S], open("lines.json", "w"), indent=1)
json.dump([[c for w, sp, c in sc] for sc in S], open("captions.json", "w"), indent=1, ensure_ascii=False)
print(sum(len(sp.split()) for sc in S for w, sp, c in sc), "words")
