Experience parsing used the last number in a range and skipped eligible freshers.
City alias lookup and duplicate matching depended on letter case.
I used the lowest experience number and normalized city, company, and title for matching.
I added city and title filters and a FastAPI endpoint that returns the newest matches first.
I discarded repeated listings after the first matching company, title, and city.
