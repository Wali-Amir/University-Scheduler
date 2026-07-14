from classes import *

days_dict = {"Mo": ["Monday"], "Tu": ["Tuesday"], "We": ["Wednesday"], "Th": ["Thursday"], "Fr": ["Friday"], "MoWe": ["Monday", "Wednesday"], "TuTh": ["Tuesday", "Thursday"]}

def parse(filename):
    df  = pd.read_csv(filename)
    df = df.fillna("None")
    ids = df["code"].to_list()

    i = 0
    courses = []
    
    while i<df.shape[0]:
        current = df.iloc[i, :]
        this_course = Course(current["code"],current["title"])
        alternates = current["alternate"]
        
        for j in range(alternates):
            current = df.iloc[i, :]
            times = current["time"]
            start_ = datetime.strptime(times[:5], "%H:%M")
            end_ = datetime.strptime(times[6:], "%H:%M")
            thresh = int(current["threshold"])
            slot = Slot(days_dict[current["days"]], start_, end_, thresh)
            has_lab = True if current["lab_days"]!="None" else False
            lab_slot = None
            if has_lab:
                times = current["labtime"]
                start_ = datetime.strptime(times[:5], "%H:%M")
                end_ = datetime.strptime(times[6:], "%H:%M")
                lab_slot = Slot(days_dict[current["lab_days"]], start_, end_, thresh)
            
            this_course.sections.append(Section(slot, current["section"], has_lab, lab_slot))
            i += 1
        
        courses.append(this_course)
    
    return courses, ids


def make_schedules(courses: list[Course], schedule: Schedule = Schedule(), index = 0, section = 0):
    if index>=len(courses):
        return [schedule]
    if section >= len(courses[index].sections):
        return []
    
    current = courses[index].sections[section]
    if not schedule.clashes(current):
        copy_sched = deepcopy(schedule)
        copy_sched.enroll(deepcopy(courses[index]),section)
        return make_schedules(courses, copy_sched, index+1, 0) + make_schedules(courses, schedule, index, section+1)
    else:
        return make_schedules(courses, schedule, index, section+1)