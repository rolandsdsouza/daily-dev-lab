import datetime
from pathlib import Path
notes = [["python","Python lists and tuples","Lists are mutable; tuples are immutable sequences. Use lists for changing collections and tuples for fixed records.\n\n```python\nitems = [1, 2]\nitems.append(3)\npoint = (10, 20)\n```"],["linux","Linux file permissions","Read, write and execute permissions apply to owner, group and others. `chmod 600 file` grants only the owner read and write access.\n\n```bash\nls -l\nchmod 600 example.txt\n```"],["networking","DNS resolution","DNS translates domain names into records such as IPv4 (A) and IPv6 (AAAA). Recursive resolvers cache answers according to TTL.\n\n```bash\nnslookup example.com\n```"],["ai","Precision and recall","Precision = TP / (TP + FP). Recall = TP / (TP + FN). Precision measures correctness of positive predictions; recall measures coverage of actual positives."],["security","Password hashing","Store passwords using a dedicated password hashing function such as Argon2id with a unique salt. Fast general-purpose hashes alone are unsuitable for password storage."],["git","Git branches","A branch is a movable reference to a commit. Use a separate branch to develop changes before merging.\n\n```bash\ngit switch -c practice\n git status\n```"],["databases","SQL indexes","Indexes can speed up lookups but consume storage and add write overhead. Use EXPLAIN to inspect a query plan.\n\n```sql\nCREATE INDEX idx_users_email ON users(email);\n```"]]
start = datetime.date(2026,12,17)
day = datetime.date.today()
i = (day-start).days
if 0 <= i < len(notes):
    category,title,body = notes[i]
    path = Path('notes') / category / (title.lower().replace(' ','-')+'.md')
    path.parent.mkdir(parents=True,exist_ok=True)
    if not path.exists():
        path.write_text('# '+title+'\n\n'+body+'\n',encoding='utf-8')
