# Lesson 5 script: (speaker, spoken text for TTS, on-screen caption)
import json
S = [
 # 0 hook
 [("rayan","My test was all green. Every request said two hundred, OK. But the app was showing an error page the whole time!","My test was ALL GREEN: every request said 200 OK. But the app showed an ERROR PAGE the whole time!"),
  ("cyrukh","Stop trusting two hundred OK. Add one assertion instead. A two hundred OK only means the server answered, not that the answer is right.","Stop trusting 200 OK. Add one ASSERTION. 200 OK only means the server ANSWERED, not that the answer is RIGHT."),
  ("cyrukh","I'm Cy Rookh, this is Rayan, and this is Lesson five of J Meter from Zero: is the answer correct?","I'm CyRukh, this is Rayan, and this is Lesson 5 of JMeter from Zero: is the answer CORRECT?")],
 # 1 plan + promise
 [("cyrukh","Today: three assertions that check the answer. Then test data, so every user logs in with a different account.","Today: 3 ASSERTIONS that check the answer + TEST DATA, so every user logs in with a DIFFERENT account."),
  ("cyrukh","Stay till the end: the last tip is a C S V mistake that turns your header line into a fake user.","Stay till the end: the last tip = a CSV MISTAKE that turns your header line into a FAKE user."),
  ("rayan","Same safe target?","Same safe target?"),
  ("cyrukh","Yes. Your own test app, on localhost. Only test what you own, or have permission to test.","Yes: your own test app on localhost. Only test what you OWN or have permission to test.")],
 # 2 what is an assertion
 [("cyrukh","An assertion is a check that J Meter runs on a response. If the check fails, the request turns red, even with a two hundred OK.","An ASSERTION = a check JMeter runs on a response. Check fails = request turns RED, even with 200 OK."),
  ("rayan","Like a teacher who reads my answer, not just checks that I handed in the paper!","Like a teacher who READS my answer, not just checks I handed it in!"),
  ("cyrukh","Exactly. Right click the H T T P Request, Add, Assertions, Response Assertion.","Right-click HTTP Request > Add > Assertions > Response Assertion")],
 # 3 response assertion setup
 [("cyrukh","Field to Test: Text Response. Pattern Matching Rules: Contains.","Field to Test: TEXT RESPONSE. Pattern Matching Rules: CONTAINS."),
  ("cyrukh","Then click Add, and type a word that only the right page has. For example: Welcome.","Click ADD and type a word only the RIGHT page has, e.g. Welcome"),
  ("cyrukh","If the response doesn't contain Welcome, J Meter marks that request as failed.","No 'Welcome' in the response = request marked FAILED."),
  ("rayan","So my error page would finally turn red!","So my error page would finally turn RED!")],
 # 4 run result
 [("cyrukh","Run it again. In View Results Tree, the failed requests are red, and the Sampler result shows the assertion failure message.","Run again: failed requests are RED. Sampler result shows the ASSERTION FAILURE MESSAGE."),
  ("cyrukh","You can also add the Assertion Results listener, to see every failure in one list.","Tip: the ASSERTION RESULTS listener shows every failure in one list."),
  ("rayan","Now green really means correct.","Now GREEN really means CORRECT.")],
 # 5 scope
 [("cyrukh","Where you put it matters. Under one H T T P Request, it checks only that request.","Under ONE HTTP Request: it checks only THAT request."),
  ("cyrukh","Under the Thread Group, it checks every request in it.","Under the THREAD GROUP: it checks EVERY request in it."),
  ("rayan","So the Welcome check goes under the login request only.","So the 'Welcome' check goes under the LOGIN request only.")],
 # 6 duration
 [("cyrukh","Assertion two: the Duration Assertion. It fails a request that is too slow.","Assertion 2: DURATION ASSERTION = fails a request that is TOO SLOW."),
  ("cyrukh","Set Duration in milliseconds to two thousand. Any response slower than two seconds turns red.","Duration (ms) = 2000. Slower than 2 SECONDS = RED."),
  ("rayan","Correct, but too slow, is still a fail. I like that!","Correct but TOO SLOW = still a fail. I like that!")],
 # 7 json
 [("cyrukh","Assertion three, for A P Is that answer in JSON: the JSON Assertion.","Assertion 3, for APIs that answer in JSON: the JSON ASSERTION."),
  ("cyrukh","Assert JSON Path exists: dollar dot status. Tick Additionally assert value, and set Expected Value to ok.","JSON Path: $.status  · tick 'Additionally assert value' · Expected Value: ok"),
  ("rayan","So it reads the JSON, and checks that status is really ok.","So it READS the JSON and checks status is really 'ok'.")],
 # 8 test data problem
 [("rayan","Now my login test. All ten users log in as the same test user. Is that a problem?","Now my login test: all 10 users log in as the SAME test user. Is that a problem?"),
  ("cyrukh","Yes. Real users are all different. One shared account can make your results look nothing like real traffic.","YES. Real users are all DIFFERENT. One shared account = results that don't look like real traffic."),
  ("cyrukh","The fix: a C S V file with one test user per line.","The fix: a CSV FILE with one test user per line.")],
 # 9 csv
 [("cyrukh","Make a file called users dot C S V: a username, a comma, and a password, on every line.","users.csv: username,password on every line"),
  ("cyrukh","Then right click the Thread Group, Add, Config Element, C S V Data Set Config.","Right-click Thread Group > Add > Config Element > CSV Data Set Config"),
  ("cyrukh","Filename: users dot C S V. Variable Names: username, comma, password.","Filename: users.csv · Variable Names: username,password")],
 # 10 variables
 [("cyrukh","Now in the login request, replace the fixed values with dollar, curly brace, username, and dollar, curly brace, password.","In the login request use ${username} and ${password} instead of fixed values."),
  ("cyrukh","Each user reads the next line of the file, on every loop. When the file ends, by default it starts again from the top.","Each user reads the NEXT line, every loop. At the end of the file it starts again from the top (default)."),
  ("rayan","So ten users, ten different logins!","10 users = 10 DIFFERENT logins!")],
 # 11 last tip
 [("cyrukh","Now the tip I promised. If your file starts with a header line, like username comma password, tick Ignore first line.","The tip: file starts with a HEADER line? Tick IGNORE FIRST LINE."),
  ("cyrukh","Otherwise, the header is used as a real user. That login fails, and you blame the server.","Otherwise the header is used as a REAL user. That login fails, and you blame the server."),
  ("rayan","Header line, ignore first line. Got it!","Header line = Ignore first line. Got it!")],
 # 12 quiz
 [("cyrukh","Quick quiz! A page returns two hundred OK, but it shows an error. With no assertion, is it green or red? Pause, and answer.","QUIZ: 200 OK, but the page shows an ERROR. No assertion: GREEN or RED?"),
  ("rayan","Green! That's why I need an assertion.","GREEN! That's why I need an assertion."),
  ("cyrukh","Correct! Next: every response must be faster than one and a half seconds. Which assertion, and what value?","Correct! Next: every response must be faster than 1.5 s. Which assertion, what value?"),
  ("rayan","A Duration Assertion, with one thousand five hundred milliseconds!","Duration Assertion: 1500 ms!")],
 # 13 recap
 [("rayan","So: assertions check the answer, not just the status. And a C S V file gives every user their own login.","Recap: ASSERTIONS check the answer, not just the status. A CSV file gives every user their OWN login."),
  ("cyrukh","Exactly. In Lesson six, we record a real user in the browser, and handle the tokens that change every time.","Next, Lesson 6: RECORD a real user + handle tokens that CHANGE every time."),
  ("cyrukh","What word will your first assertion check for? Tell me in the comments. Subscribe to Cy Rookh, and see you in Lesson six.","What word will YOUR first assertion check for? Tell me in the comments! Subscribe to CyRukh.")],
]
json.dump([[f"{w.capitalize()}: {sp}" for w, sp, c in sc] for sc in S], open("lines.json", "w"), indent=1)
json.dump([[c for w, sp, c in sc] for sc in S], open("captions.json", "w"), indent=1, ensure_ascii=False)
print(sum(len(sp.split()) for sc in S for w, sp, c in sc), "words")
