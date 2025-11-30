"""
You are given a list of dictionaries. Each dictionary represents a bank customer
with the following fields:

    - "name": full name of the customer (string)
    - "address": street address (string)
    - "dob": date of birth in the format "YYYY-MM-DD" (string)
    - "balance": current account balance (flaot)
    - "credit_score": credit score as an integer (300-850)

Your tasks:

1. Print the full name of every customer whose balance is negative.
   Format: "ALERT: <NAME> has a negative balance of <BALANCE>"

2. Create a new list containing only customers with a credit score
   of at least 700. Print out how many customers qualify.

3. For each customer, extract the birth year from the "dob" string
   and add it to the dictionary under a new key: "birth_year".

4. Create and print a dictionary that maps each customer's LAST name
   to their current balance. 
   (Hint: last name = the final word in the "name" string.)

5. Create a nicely formatted address label for each customer in the form:
       "<NAME>\n<ADDRESS>"
   Store these in a new list called 'labels'.
"""

customers = [
    {
        "name": "SpongeBob SquarePants",
        "address": "124 Conch Street, Bikini Bottom",
        "dob": "1986-07-14",
        "balance": 3.50,
        "credit_score": 690
    },
    {
        "name": "Patrick Star",
        "address": "120 Conch Street, Bikini Bottom",
        "dob": "1984-02-26",
        "balance": -12.75,
        "credit_score": 580
    },
    {
        "name": "Sandy Cheeks",
        "address": "Tree Dome, Bikini Bottom",
        "dob": "1993-05-12",
        "balance": 983.40,
        "credit_score": 780
    },
    {
        "name": "Homer Simpson",
        "address": "742 Evergreen Terrace, Springfield",
        "dob": "1956-05-12",
        "balance": 150.25,
        "credit_score": 610
    },
    {
        "name": "Rick Sanchez",
        "address": "321 C-137 Way, Multiverse Estates",
        "dob": "1946-01-26",
        "balance": -5000.00,
        "credit_score": 520
    },
    {
        "name": "Morty Smith",
        "address": "321 C-137 Way, Multiverse Estates",
        "dob": "2002-07-09",
        "balance": 120.00,
        "credit_score": 690
    },
    {
        "name": "Finn Mertens",
        "address": "Tree Fort, Land of Ooo",
        "dob": "2000-03-14",
        "balance": 43.00,
        "credit_score": 655
    },
    {
        "name": "Jake The Dog",
        "address": "Tree Fort, Land of Ooo",
        "dob": "1977-04-09",
        "balance": 780.00,
        "credit_score": 700
    }
]

# Write your code here: