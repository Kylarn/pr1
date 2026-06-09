from django.shortcuts import render

# Mock data since no database is required
RECIPES = {
    '1': {
        'id': '1',
        'title': 'Classic Spaghetti Carbonara',
        'description': 'A traditional Italian pasta dish made with eggs, cheese, pancetta, and pepper.',
        'ingredients': ['Spaghetti', 'Eggs', 'Pecorino Romano', 'Pancetta', 'Black Pepper'],
        'instructions': 'Boil pasta. Fry pancetta. Mix eggs and cheese. Combine all with a splash of pasta water.'
    },
    '2': {
        'id': '2',
        'title': 'Vegetarian Chickpea Curry',
        'description': 'A hearty and flavorful curry packed with protein and spices.',
        'ingredients': ['Chickpeas', 'Coconut Milk', 'Spinach', 'Curry Powder', 'Onion', 'Garlic'],
        'instructions': 'Sauté onions and garlic. Add spices and chickpeas. Pour in coconut milk and simmer. Stir in spinach.'
    },
    '3': {
        'id': '3',
        'title': 'Homemade Margherita Pizza',
        'description': 'Simple yet delicious pizza with fresh basil, mozzarella, and tomato sauce.',
        'ingredients': ['Pizza Dough', 'Tomato Sauce', 'Fresh Mozzarella', 'Fresh Basil', 'Olive Oil'],
        'instructions': 'Spread sauce on dough. Add mozzarella. Bake at high heat. Top with fresh basil and olive oil.'
    }
}

def home(request):
    return render(request, 'recipes/home.html')

def recipe_list(request):
    context = {'recipes': RECIPES.values()}
    return render(request, 'recipes/list.html', context)

def recipe_detail(request, recipe_id):
    recipe = RECIPES.get(str(recipe_id))
    context = {'recipe': recipe}
    return render(request, 'recipes/detail.html', context)
