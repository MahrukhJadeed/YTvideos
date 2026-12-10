import json
S = [
 [("rayan","I installed J Meter. Now what?","I installed JMeter... now what?"),
  ("cyrukh","Now you run your first real test: ten virtual users, in four steps.","Now: your FIRST real test. 10 virtual users, 4 steps.")],
 [("cyrukh","Step one: add a Thread Group. Ten threads, ramp-up ten seconds, loop count one.","STEP 1: Thread Group. 10 threads, ramp-up 10 s, loop count 1."),
  ("cyrukh","Step two: an H T T P Request to a server you own, like a tiny server on your own computer, port eight thousand.","STEP 2: HTTP Request to a server YOU own, like localhost, port 8000."),
  ("cyrukh","Step three: add two listeners, View Results Tree and Summary Report.","STEP 3: listeners: View Results Tree + Summary Report."),
  ("cyrukh","Step four: save it as a dot J M X file, and press Start.","STEP 4: save it as a .jmx file, and press START.")],
 [("rayan","Ten out of ten, all green!","10 out of 10, all GREEN!"),
  ("cyrukh","Green means success. Every step, and how to read the results, is in the full Lesson two. The link is in the description.","Every step + how to read results: full Lesson 2. Link in the description!"),
  ("cyrukh","Follow Cy Rookh for the whole J Meter from Zero series.","Follow CyRukh for the whole JMeter from Zero series!")],
]
json.dump([[f"{w.capitalize()}: {sp}" for w, sp, c in sc] for sc in S], open("lines.json", "w"), indent=1)
json.dump([[c for w, sp, c in sc] for sc in S], open("captions.json", "w"), indent=1, ensure_ascii=False)
