from functions import *

batch, codes = parse("fall26.csv")
start_sched = Schedule()
scheds = make_schedules(batch, start_sched)
print(f"Valid Schedules: {len(scheds)}\n")

for sched in scheds:
    sched.display()
    print("\033[34m-----------------------\033[0m")

