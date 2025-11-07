from triage_system import *

def main():
    triage = TriageSystem()

    triage.add_patient("Sofia", 5)
    triage.add_patient("Bob", 2)
    triage.add_patient("Charlie", 4)
    triage.add_patient("Diana", 3)
    triage.add_patient("Eli", 1)
    triage.add_patient("Tom", 4)
    triage.add_patient("Alice", 5)
    triage.add_patient("Rachel", 4)
    
    print("Processing patients:")
    while not triage.is_empty():
        patient = triage.process_next()
        if patient is not None:
            name, severity = patient
            print(f"Now treating: {name} (Severity {severity})")

if __name__ == "__main__":
    main()