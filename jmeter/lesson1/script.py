# Lesson 1 script: (speaker, spoken text for TTS, on-screen caption)
import json
S = [
 # 0 hook
 [("rayan","Our app launched today. A thousand people logged in at once... and it froze.","Our app launched today. 1,000 people logged in at once... and it FROZE."),
  ("cyrukh","That's exactly what performance testing catches, before your users do.","That's exactly what performance testing catches, before your users do."),
  ("cyrukh","I'm Cy Rookh, this is Rayan, and this is Lesson one of J Meter from Zero.","I'm CyRukh, this is Rayan, and this is Lesson 1 of JMeter from Zero.")],
 # 1 open source
 [("cyrukh","Here's the best part. J Meter is completely free and open source, from the Apache Software Foundation.","Best part: JMeter is 100% FREE and OPEN SOURCE, from the Apache Software Foundation."),
  ("cyrukh","No license, no trial. Anyone can download it and learn, and this series takes you from zero, step by step.","No license, no trial. Anyone can learn it, and this series takes you from zero, step by step."),
  ("rayan","Even if I've never tested anything before?","Even if I've never tested anything before?"),
  ("cyrukh","Perfect. By the end of this lesson, J Meter will be running on your computer. And stay till the end: the last tip saves beginners from a big mistake.","Perfect. By the end, JMeter runs on your computer. Stay till the end: the last tip saves beginners from a BIG mistake.")],
 # 2 what is perf testing
 [("cyrukh","First, what is performance testing? Functional testing asks: does it work?","Functional testing asks: does it WORK?"),
  ("cyrukh","Performance testing asks: does it still work fast, when many people use it at the same time?","Performance testing asks: is it still FAST when many people use it at once?"),
  ("cyrukh","We measure three things. Response time: how long each request takes.","Response time: how long each request takes."),
  ("cyrukh","Throughput: how many requests the system handles every second.","Throughput: how many requests it handles per second."),
  ("cyrukh","And error rate: how many requests fail.","Error rate: how many requests fail.")],
 # 3 types
 [("rayan","Is it all just one kind of test?","Is it all just one kind of test?"),
  ("cyrukh","There are a few types. A load test uses the number of users you expect.","LOAD test: the number of users you expect."),
  ("cyrukh","A stress test keeps adding users until the system breaks, so you find its limit.","STRESS test: keep adding users until it breaks, to find the limit."),
  ("cyrukh","A spike test sends a sudden jump of users, like a flash sale.","SPIKE test: a sudden jump of users, like a flash sale."),
  ("cyrukh","And an endurance test, also called a soak test, runs a normal load for hours, to find slow problems like memory leaks.","ENDURANCE (soak) test: normal load for hours, to find slow problems like memory leaks.")],
 # 4 what jmeter does
 [("cyrukh","So how does J Meter do it? It creates virtual users. Each one is a thread on your computer, sending requests just like a real visitor.","JMeter creates VIRTUAL USERS. Each one is a thread that sends requests like a real visitor."),
  ("cyrukh","It can test websites, APIs, databases and more, and it runs on Windows, Mac and Linux, because it's built with Java.","It tests websites, APIs, databases and more, on Windows, Mac and Linux (it's built with Java)."),
  ("cyrukh","One important thing: J Meter is not a browser. It sends the requests, but it doesn't draw the page or run its JavaScript.","Important: JMeter is NOT a browser. It sends requests, but doesn't draw pages or run JavaScript.")],
 # 5 building blocks
 [("rayan","Okay, so what does a J Meter test actually look like?","So what does a JMeter test look like?"),
  ("cyrukh","Think of a restaurant. The Test Plan is the recipe book: everything in your test.","TEST PLAN = the recipe book: everything in your test."),
  ("cyrukh","The Thread Group is your guests: how many users, how fast they arrive, and how many times they repeat.","THREAD GROUP = the guests: how many users, how fast they arrive, how many times they repeat."),
  ("cyrukh","A Sampler is the order each guest places, like an H T T P request to your login page.","SAMPLER = the order each guest places, like an HTTP request to your login page."),
  ("cyrukh","And a Listener is the waiter with a notebook, writing down how long every order took, and which ones failed.","LISTENER = the waiter's notebook: how long each order took, and which ones failed.")],
 # 6 install 1-2
 [("cyrukh","Now let's install it. Step one: J Meter needs Java. Install a recent version. Java seventeen or newer is a safe choice.","Step 1: install Java. Java 17 or newer is a safe choice."),
  ("cyrukh","Open a terminal and type java, space, dash version. If you see a version number, you're ready.","Open a terminal and type:  java -version   See a version number? You're ready."),
  ("cyrukh","Step two: go to J meter dot apache dot org, open Download Releases, and under Binaries, download the zip file.","Step 2: go to jmeter.apache.org > Download Releases > Binaries > download the .zip"),
  ("rayan","Binaries, not source. Got it.","Binaries, not source. Got it!")],
 # 7 install 3-4
 [("cyrukh","Step three: unzip it into a simple folder, for example, J meter on your C drive. Avoid folder names with spaces.","Step 3: unzip it to a simple folder, like C:\\jmeter  (no spaces in the path)."),
  ("cyrukh","Step four: open the bin folder. On Windows, double click J meter dot bat. On Mac or Linux, run the J meter script from the terminal.","Step 4: open bin. Windows: double-click jmeter.bat.  Mac/Linux: run ./jmeter in a terminal."),
  ("rayan","It opened! There's a Test Plan on the left.","It opened! There's a Test Plan on the left."),
  ("cyrukh","That's your workspace. We'll fill it in, next lesson.","That's your workspace. We'll fill it in next lesson.")],
 # 8 last tip + ethics
 [("cyrukh","Now, the tip I promised. The J Meter window is only for building and debugging your test.","The tip: the JMeter window (GUI) is only for BUILDING and DEBUGGING your test."),
  ("cyrukh","For a real load test, run it in command line mode, without the window. The official J Meter guide says this clearly.","For a real load test, use CLI mode (no window). The official JMeter guide says so."),
  ("cyrukh","And one golden rule: only load test systems you own, or have written permission to test. Heavy traffic can take someone else's site down.","Golden rule: only load test systems you OWN or have WRITTEN PERMISSION to test.")],
 # 9 quiz
 [("cyrukh","Quick quiz! Which part decides how many virtual users run? Pause, and answer in your head.","QUICK QUIZ: which part decides how many virtual users run? Pause and answer!"),
  ("rayan","The Thread Group!","The Thread Group!"),
  ("cyrukh","Correct! And which part records the results?","Correct! And which part records the results?"),
  ("rayan","The Listener. The waiter's notebook!","The Listener: the waiter's notebook!")],
 # 10 recap
 [("rayan","So: performance testing checks speed under load, J Meter is free, and it's installed.","Recap: performance testing = speed under load. JMeter is free. And it's installed!"),
  ("cyrukh","Exactly. In Lesson two, we build your first test plan and run ten virtual users.","Next, Lesson 2: build your first test plan and run 10 virtual users."),
  ("cyrukh","Tell me in the comments: did J Meter open for you? Subscribe to Cy Rookh, and see you in Lesson two.","Did JMeter open for you? Tell me in the comments! Subscribe to CyRukh.")],
]
json.dump([[f"{w.capitalize()}: {sp}" for w, sp, c in sc] for sc in S], open("lines.json", "w"), indent=1)
json.dump([[c for w, sp, c in sc] for sc in S], open("captions.json", "w"), indent=1, ensure_ascii=False)
print(sum(len(sp.split()) for sc in S for w, sp, c in sc), "words")
