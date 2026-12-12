import json
S = [
 [("rayan","My average response time is half a second. Great, right?","My AVERAGE response time is half a second. Great, right?"),
  ("cyrukh","Not so fast. One user waited three whole seconds, and the average hid it.","Not so fast. ONE user waited 3 SECONDS, and the average hid it.")],
 [("cyrukh","Ten response times: nine are fast, one takes three seconds. The average is five hundred sixteen milliseconds, and nobody actually waited that long.","AVERAGE = 516 ms... and NOBODY actually waited that long."),
  ("cyrukh","The median is the middle value, about two hundred forty. One slow request can't drag it up.","MEDIAN = the middle value, ~240 ms. One slow request can't drag it up."),
  ("cyrukh","The ninety five percent line shows your slowest users. Here, three thousand milliseconds.","95% LINE shows your SLOWEST users. Here: 3000 ms."),
  ("cyrukh","And check error percent first. Fast answers don't help if they fail.","And check ERROR % first. Fast answers don't help if they FAIL.")],
 [("rayan","So never report just the average!","So never report JUST the average!"),
  ("cyrukh","Exactly. Which numbers go in your test report? That's in the full Lesson three. The link is in the description.","Which numbers go in your REPORT? Full Lesson 3. Link in the description!"),
  ("cyrukh","Follow Cy Rookh for the whole J Meter from Zero series.","Follow CyRukh for the whole JMeter from Zero series!")],
]
json.dump([[f"{w.capitalize()}: {sp}" for w, sp, c in sc] for sc in S], open("lines.json", "w"), indent=1)
json.dump([[c for w, sp, c in sc] for sc in S], open("captions.json", "w"), indent=1, ensure_ascii=False)
