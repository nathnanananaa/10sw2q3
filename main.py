from pyscript import document

def check_team(e):
    registered = document.getElementById("registered").value
    registered2 = document.getElementById("registered").value
    medical = document.getElementById("medical").value
    medical2 = document.getElementById("medical").value
    grade = document.getElementById("grade").value
    section = document.getElementById("section").value
    result = document.getElementById("result")

    #checks if they are registered
    if registered2 == "no":
        result.innerHTML = "You must be registered online."
        return
    
    if registered != "no":
        result.innerHTML = "You must be registered online."
        return

    #checks for confirmation of medical check
    if medical != "no":
        result.innerHTML = "Medical clearance required."
        return
    
    if medical2 == "no":
        result.innerHTML = "Medical clearance required."
        return

    #checks grade
    if not grade.isdigit() or int(grade) < 7 or int(grade) > 10:
        result.innerHTML = "Grade must be between 7 and 10."
        return

    #checks if they picked a section
    if section == "":
        result.innerHTML = "Please select a section."
        return

    #picks team
    if section == "Ruby":
        team = "Green Hornets"
    elif section == "Emerald":
        team = "Red Bulldogs"
    elif section == "Sapphire":
        team = "Yellow Tigers"
    elif section == "Topaz":
        team = "Blue Bears"

    result.innerHTML = f"Congrats! You are in Grade {grade} - {section}<br>And you are in Team: {team}"
