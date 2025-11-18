from pyscript import display, document

def general_weighted_average(e):
    math = float(document.getElementById("mathgr").value)
    science = float(document.getElementById("scigr").value)
    english = float(document.getElementById("enggr").value)
    filipino = float(document.getElementById("filgr").value)
    ICT = float(document.getElementById("ictgr").value)
    pe = float(document.getElementById("pegr").value)
    first_name = document.getElementById("first_name").value
    last_name = document.getElementById("last_name").value

    subjects = ["math", "science", "english", "filipino", "ICT", "pe"]
    units_subject = (5, 3, 2, 1)
    
    weighted_sum = (math * 5 + science * 5 + english * 5 + filipino * 3 + ICT * 2 + pe * 1)
    total_units = (5 * 3) + 3 + 2 + 1
    gwa = weighted_sum / total_units


    summary = f"""{subjects[0]}: {math :.0f}
    {subjects[1]}: {science :.0f}
    {subjects[2]}: {english :.0f}
    {subjects[3]}: {filipino :.0f}
    {subjects[4]}: {ICT :.0f}
    {subjects[5]}: {pe :.0f}
    """

    display(f'Name: {first_name} {last_name}', target="student_info")
    display(summary, target='summary')
    display(f'Your general weighted average is {gwa :.2f}', target='output')
