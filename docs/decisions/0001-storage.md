1. Context: two or three sentences. What problem are you solving (stock lost on exit), and what constraints matter (offline, a non-technical pharmacist in a remote town, easy to install, billing coming later)? 
    - I am trying to solve the persistance problem the data should be added once and persist all uses exit and all, keep things offline matters a lot to me as I want this system to be at the remote locations of india where the people might not have internet and don't want to send the data over, easy addition and deletion and a atomic entry, in power cut the data should not get entered and the db remains same ig no loss of data, to search for that we need to check for expiry map, and a duplicacy stopping is very difficult we need to put additional checks while putting the data
2. Options considered: JSON file, SQLite, and a server database like Postgres. For each one, write one line on what's good and one on what's bad for your constraints. Judge against your requirements, not in general.
    - for JSON file it is easy to persist and read and easily adaptable in many languages but a larger unstructured dataset is very difficult to observe in json format
    - SQLite is a light weight offline software which provides power to write sql and able to provide all the rules of it, but it is not safe as database can be deleted by the user by mistake which leads to loss of time and money
    - Postgres is a online software provides power of SQL and database is sequred in cloud so no tampring by mistake but online is a big challenge in indian towns till date and I want first version to be offline
3. Decision: SQLite, and the two or three reasons in your own words.
    - provides offline support
    - easy to view with the table format of data
    - runs on SQL standards
4. Consequences and open questions: what this choice makes easy, what it makes harder, and the questions you're deliberately leaving for PHARM-38. These are the ones from earlier:
    1. Should the database enforce "medicine plus batch number identifies a batch", or should your Inventory class keep doing it? Your duplicate-insert experiment is evidence here.
        - I think the database should not enforce anything but everything that got stored in database should be rule followed.
    2. How will the expiry date be stored, given your last-day-of-month rule?
        - stored after parsing
    3. Names and batch numbers are already normalised in your dataclasses, so does the database trust that?
        - yes
The storage layer should sit beneath Inventory so your existing tests keep working.

