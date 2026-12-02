#Periodic Table Information Finder
from pyscript import display, document


# python dictionary with non-metal element info
non_metals = {
    "H": {
        "name": "Hydrogen",
        "atomic_number": 1,
        "atomic_mass": 1.008
    },
    "C": {
        "name": "Carbon",
        "atomic_number": 6,
        "atomic_mass": 12.011
    },
    "N": {
        "name": "Nitrogen",
        "atomic_number": 7,
        "atomic_mass": 14.007
    },
    "O": {
        "name": "Oxygen",
        "atomic_number": 8,
        "atomic_mass": 15.999
    },
    "F": {
        "name": "Fluorine",
        "atomic_number": 9,
        "atomic_mass": 18.998
    },
    "P": {
        "name": "Phosphorus",
        "atomic_number": 15,
        "atomic_mass": 30.974
    },
    "S": {
        "name": "Sulfur",
        "atomic_number": 16,
        "atomic_mass": 32.06
    },
    "Cl": {
        "name": "Chlorine",
        "atomic_number": 17,
        "atomic_mass": 35.45
    },
    "Se": {
        "name": "Selenium",
        "atomic_number": 34,
        "atomic_mass": 78.971
    },
    "Br": {
        "name": "Bromine",
        "atomic_number": 35,
        "atomic_mass": 79.904
    },
    "I": {
        "name": "Iodine",
        "atomic_number": 53,
        "atomic_mass": 126.904
    },
    "At": {
        "name": "Astatine",
        "atomic_number": 85,
        "atomic_mass": 210
    },
    "Ts": {
        "name": "Tennessine",
        "atomic_number": 117,
        "atomic_mass": 294
    },
    "He": {
        "name": "Helium",
        "atomic_number": 2,
        "atomic_mass": 4.003
    },
    "Ne": {
        "name": "Neon",
        "atomic_number": 10,
        "atomic_mass": 20.180
    },
    "Ar": {
        "name": "Argon",
        "atomic_number": 18,
        "atomic_mass": 39.948
    },
    "Kr": {
        "name": "Krypton",
        "atomic_number": 36,
        "atomic_mass": 83.798
    },
    "Xe": {
        "name": "Xenon",
        "atomic_number": 54,
        "atomic_mass": 131.293
    },
    "Rn": {
        "name": "Radon",
        "atomic_number": 86,
        "atomic_mass": 222
    }
}

def see_details(e):
    symbol = document.getElementById("symbol").value.strip().capitalize() # getting the symbol entered by the user

    data = non_metals.get(symbol) # finding the element in the dictionary

    display_message = (
        # message for if the element is not found
        f"The symbol <b>'{symbol}'</b> does not exist in the non-metals list.",

        # details of the found element
        f"""
        <b>Symbol:</b> {symbol}<br>
        <b>Element:</b> {data.get('name', '')}<br>
        <b>Atomic Number:</b> {data.get('atomic_number', '')}<br>
        <b>Atomic Mass:</b> {data.get('atomic_mass', '')}
        """
    )

    result_html = display_message[bool(data)] # check if the element exists and select the corresponding message

    document.getElementById("display").innerHTML = result_html #display the results