import json
S = [
 [("rayan","Our app froze with a thousand users. How do testers catch that before launch?","Our app FROZE with 1,000 users. How do testers catch that before launch?"),
  ("noor","With J Meter. It's free, open source, and anyone can learn it.","With JMeter. It's FREE, open source, and anyone can learn it.")],
 [("noor","Every J Meter test has four building blocks. The Test Plan is the recipe book.","4 building blocks. TEST PLAN = the recipe book."),
  ("noor","The Thread Group is the guests: how many users, and how fast they arrive.","THREAD GROUP = the guests: how many users, how fast they arrive."),
  ("noor","A Sampler is the order each guest places, like a request to your login page.","SAMPLER = the order, like a request to your login page."),
  ("noor","And a Listener is the waiter's notebook: how long each order took, and which ones failed.","LISTENER = the waiter's notebook: time taken, and failures.")],
 [("rayan","Okay, and how do I install it?","Okay, how do I install it?"),
  ("noor","Java, download, unzip, run. Every step is in the full Lesson one. The link is in the description.","Java, download, unzip, run. Full Lesson 1: link in the description!"),
  ("noor","Follow Cy Rookh for the whole J Meter from Zero series.","Follow CyRukh for the whole JMeter from Zero series!")],
]
json.dump([[f"{w.capitalize()}: {sp}" for w, sp, c in sc] for sc in S], open("lines.json", "w"), indent=1)
json.dump([[c for w, sp, c in sc] for sc in S], open("captions.json", "w"), indent=1, ensure_ascii=False)
