# app/models/enum.py

from enum import Enum

class Role(str, Enum):
    ADMIN = "ADMIN"
    DOCTOR = "DOCTOR"
    PATIENT = "PATIENT"

class Gender(str, Enum):
    MALE = "MALE"
    FEMALE = "FEMALE"
    OTHERS = "OTHERS"

class Specialty(str, Enum):
    GeneralPhysician = "GeneralPhysician"
    Gynecologist = "Gynecologist"
    Dermatologist = "Dermatologist"
    Pediatrician = "Pediatrician"
    Neurologist = "Neurologist"
    Gastroenterologist = "Gastroenterologist"
    Psychologist = "Psychologist"
    Cardiologist = "Cardiologist"
    OrthopedicSurgeon = "OrthopedicSurgeon"

class DayOfWeek(str, Enum):
    Monday = "Monday"
    Tuesday = "Tuesday"
    Wednesday = "Wednesday"
    Thursday = "Thursday"
    Friday = "Friday"
    Saturday = "Saturday"
    Sunday = "Sunday"
