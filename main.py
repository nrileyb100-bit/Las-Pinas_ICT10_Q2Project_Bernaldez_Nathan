from pyscript import display, document
from js import window

def candidate_checker(e):
    club_members=["nathan bernaldez","max calata", "ethan deleon", "yujin kim", "antonio mago",  ]
    f_name = document.getElementById('first_name').value
    l_name = document.getElementById('last_name').value
    candidate = f_name + ' ' + l_name

    member_check = candidate.lower() in club_members
    if member_check:
        window.alert(f"Welcome, {candidate}!")
        window.location.href = "home.html"  
    else:
        document.getElementById('result').innerHTML = f'Sorry {candidate}, your name is not on the list'


local_offices = {
    "1": ("NCA-LO-1", "Warsaw"),
    "2": ("POL-LO-2", "Krakow"),
    "3": ("BLTC-LO-3","Vilnius"),
    "4": ("SAC-LO-4", "Kiev"),
    "5": ("FPN-LO-5", "St. Petersburg"),
    "6": ("RUS-LO-6", "Moscow"),
    "7": ("FT-LO-7", "Yekaterinburg"),
    "8": ("CA-LO-8", "Tashkent"),
    "9": ("NC-LO-9", "Tianjin"),
    "10": ("CC-LO-10", "Shanghai"),
    "11": ("SC-LO-11", "Guangzhou"),
    "12": ("SA-LO-12", "Dhaka"),
    "13": ("SEA-LO-13", "Ho Chi Minh City"),
    "14": ("IEA-LO-14", "Taipei"),
    "15": ("CA-LO-15", "Havana"),
    "16": ("NGA-LO-16", "New Orleans"),
    "17": ("SGA-LO-17", "Merida"),
    "18": ("LN-LO-18", "St. John's"),
    "19": ("NNAAC-LO-19", "New York City"),
    "20": ("SNAAC-LO-20", "Atlanta"),
    "21": ("ONTHUD-LO-21", "Toronto"),
    "22": ("AM-LO-22", "Chicago"),
    "23": ("CAY-LO-23", "Seattle"),
    "24": ("CAN-LO-24", "Los Angeles"),
    "25": ("MEX", "Cuidad hihuahua"),
    "26": ("SAGP", "Denver"),
    "27": ("ACA", "Guatemala City"),
    }  

def check_area(e):
    document.getElementById('result').innerHTML = ""
    area1 = document.getElementById('area').value.strip().title()

    info = local_offices.get(
        area1,
        ("Region not found","-","-")
    )
 
    document.getElementById('result').innerHTML = f"""
    <b>Region:</b> {area1} <br>
    <b>Designation:</b> {info[0]} <br>
    <b>City:</b> {info[1]} <br>
    """


    
