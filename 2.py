"""
You will create a small recipe program using dictionaries.

Below is a dictionary called `menu` where each key is the name of a dish
and each value is another dictionary containing:

    - "servings": how many people it feeds
    - "ingredients": another dictionary (ingredient → amount)
    - "steps": a list of instructions for making the recipe

Your tasks:

1. Print a nice menu for the user that lists all available dishes.
   Example:
       Available recipes:
       1. Blueberry Pancakes
       2. Spaghetti Bolognese
       3. Garden Salad

2. Ask the user to type the index of the dish they want to make.

3. If the user enters something that is not on the menu,
   show an error message and ask again until they give a valid choice.

4. When they choose a valid recipe, print:
       "You chose <RECIPE>. It serves <SERVINGS> people."

5. Then print the ingredients in a readable way.
   Example:
       Ingredients:
       - flour: 2 cups
       - milk: 1.5 cups
       - eggs: 2

6. Finally, print the steps one at a time, numbered:
       Step 1: Mix dry ingredients.
       Step 2: Whisk wet ingredients.
       ...

"""

menu = {
    "Blueberry Pancakes": {
        "servings": 4,
        "ingredients": {
            "flour": "2 cups",
            "milk": "1.5 cups",
            "blueberries": "1 cup",
            "eggs": 2,
            "vanilla": "1 tsp"
        },
        "steps": [
            "Mix dry ingredients together.",
            "Whisk milk, eggs, and vanilla.",
            "Combine wet and dry ingredients.",
            "Fold in the blueberries gently.",
            "Cook on a hot skillet until golden."
        ]
    },
    "Spaghetti Bolognese": {
        "servings": 3,
        "ingredients": {
            "spaghetti": "250g",
            "ground beef": "300g",
            "tomato sauce": "1 cup",
            "onion": "1 chopped",
            "garlic": "2 cloves"
        },
        "steps": [
            "Boil water and cook spaghetti.",
            "Sauté onion and garlic.",
            "Add ground beef and cook thoroughly.",
            "Pour in tomato sauce and simmer.",
            "Serve sauce over spaghetti."
        ]
    },
    "Garden Salad": {
        "servings": 2,
        "ingredients": {
            "lettuce": "1 head",
            "tomato": "1 large",
            "cucumber": "1",
            "olive oil": "2 tbsp",
            "lemon juice": "1 tbsp"
        },
        "steps": [
            "Chop the lettuce, tomato, and cucumber.",
            "Mix vegetables in a large bowl.",
            "Whisk olive oil and lemon juice.",
            "Pour dressing over veggies and toss."
        ]
    }
}

# Write your solution here