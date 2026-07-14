import pandas as pd
from datetime import datetime, timedelta
from copy import deepcopy

class Course:
    
    def __init__(self, id_, name_):
        self.id = id_
        self.name = name_
        self.sections : list[Section] = []
        self.scheduled = 0
    
    def __str__(self):
        rtstr = f"\n\033[31m{self.id}: {self.name}\033[0m\n"
        for section in self.sections:
            days = ",".join(section.slot.days)
            rtstr += f"S{section.num}: {days} at {section.slot.start.strftime("%I:%M")}-{section.slot.end.strftime("%I:%M")}\n"
            if section.lab:
                lab_days = ",".join(section.lab_slot.days)
                rtstr += f"L{section.num}: {lab_days} at {section.lab_slot.start.strftime("%I:%M")}-{section.lab_slot.end.strftime("%I:%M")}\n"
        return rtstr
    
    def display(self, section_id):
        rtstr = f"\n\033[31m{self.id}: {self.name}\033[0m\n"
        section = self.sections[section_id]
        days = ",".join(section.slot.days)
        rtstr += f"S{section.num}: {days} at {section.slot.start.strftime("%I:%M")}-{section.slot.end.strftime("%I:%M")}\n"
        if section.lab:
            lab_days = ",".join(section.lab_slot.days)
            rtstr += f"L{section.num}: {lab_days} at {section.lab_slot.start.strftime("%I:%M")}-{section.lab_slot.end.strftime("%I:%M")}\n"
        print(rtstr)

class Section:
    
    def __init__(self, slot_, num_ = 1, lab_ = False, lab_slot_ = None):
        self.slot : Slot = slot_
        self.num = num_ 
        self.lab = lab_
        self.lab_slot = lab_slot_
    
    def clash(self, other: Section):
        lab_clash = False
        if self.lab and self.lab_slot is not None:
            lab_clash = self.lab_slot.clash(other.slot)
        if other.lab and other.lab_slot is not None:
            lab_clash = lab_clash or self.slot.clash(other.lab_slot)
        if self.lab and other.lab and self.lab_slot is not None and other.lab_slot is not None:
            lab_clash = lab_clash or self.lab_slot.clash(other.lab_slot)
        return self.slot.clash(other.slot) or lab_clash

class Slot:
    
    def __init__(self, days_, start_, end_, threshold_ = 0):
        self.days = days_
        self.start = start_
        self.end = end_
        self.threshold = threshold_
    
    def clash(self, other: Slot):
        thresh = max(self.threshold, other.threshold)
        if self.start >= other.end-timedelta(minutes=thresh) or other.start >= self.end-timedelta(minutes=thresh):
            return False
        for day in self.days:
            if day in other.days:
                return True
        return False

class Schedule:
    
    def __init__(self):
        self.classes :list[Course] = []

    def enroll(self, course: Course, section):
        course.scheduled = section
        self.classes.append(course)
    
    def clashes(self, section):
        for c in self.classes:
            if c.sections[c.scheduled].clash(section):
                return True
        return False
    
    def display(self):
        for c in self.classes:
            c.display(c.scheduled)
    
    def has_all(self, codes):
        for code in codes:
            thiscode = False
            for c in self.classes:
                if c.id==code:
                    thiscode = True
            if thiscode==False:
                return False
        return True