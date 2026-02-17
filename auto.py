from datetime import datetime
import os

time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

with open("log.txt", "a") as f:
    f.write("\nUpdate at " + time)

os.system("git add .")
os.system(f'git commit -m "Daily update {time}"')
os.system("git push")
