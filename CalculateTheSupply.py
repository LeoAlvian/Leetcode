"""
How It Works

1. Why Kahn’s Algorithm?

A burger requires a sandwich and bread, while a sandwich also requires bread. If you calculate bread before knowing how many sandwiches and burgers need it, your bread count will be wrong.
Kahn's Algorithm orders the recipes so that high-level recipes are resolved before the base recipes they depend on.

2. Step-by-Step Execution

• Graph Direction & In-Degrees: We draw a directed edge from a sub-recipe to a parent recipe (e.g., bread -> sandwich). However, to break things down from top to bottom, we count how many parent recipes use each item, or more cleanly, we reverse the dependency direction (parent -> sub_recipe) so that top-level items have an in-degree of 0:
	• burger: 0 recipes depend on it (in_degree = 0)
	• sandwich: burger depends on it (in_degree = 1)
	• bread: sandwich and burger depend on it (in_degree = 2)

(Note: In the code above, graph[item].append(parent) maps sub-recipes to parents, wait—let's verify the direction!)
Important Note on Edge Direction: In the code above, in_degree actually counts how many sub-recipes a parent needs (bread = 0, sandwich = 1, burger = 2), which processes bread first. To accumulate quantities downward properly, top-level recipes must be processed first (burger → sandwich → bread).

"""


from collections import deque, defaultdict

def calculate_supplies(recipes, ingredients, supplies):
    # 1. Pair recipe names with their required ingredients
    recipe_ingredients = dict(zip(recipes, ingredients))
    # recipe_ingredients = {
    # 'bread': {'yeast': 3, 'flour': 1}, 
    # 'sandwich': {'bread': 2, 'meat': 2}, 
    # 'burger': {'sandwich': 1, 'meat': 1, 'bread': 1}}

    # 2. Build the dependency graph and count in-degrees
    # Edge: sub_recipe -> parent_recipe (parent depends on sub_recipe)
    graph = defaultdict(list)
    in_degree = {name: 0 for name in recipes}
    # in_degree = {
    # 'bread': 0, 
    # 'sandwich': 0, 
    # 'burger': 0}


    for parent, reqs in recipe_ingredients.items():
        for item in reqs:
            if item in recipes:  # Only add dependency edges for sub-recipes
                graph[parent].append(item)
                in_degree[item] += 1

    # graph = {
    # 'sandwich': ['bread'], 
    # 'burger': ['sandwich', 'bread']}

    # in_degree = {
    # 'bread': 2, 
    # 'sandwich': 1, 
    # 'burger': 0}

    # 3. Initialize Kahn's queue with recipes that have 0 sub-recipe dependencies
    queue = deque([r for r, deg in in_degree.items() if deg == 0])
    # deque(['burger'])

    # Track total quantities needed for every item (recipes + supplies)
    needed = defaultdict(int, recipes)
    # needed = {'bread': 8, 'sandwich': 3, 'burger': 2}

    # 4. Process recipes in topological order (bottom-up)
    while queue:
        curr_recipe = queue.popleft()
        curr_qty = needed[curr_recipe]
        
        # Multiply required sub-ingredients by how many of curr_recipe we need
        for item, qty_per_unit in recipe_ingredients[curr_recipe].items():
            needed[item] += curr_qty * qty_per_unit
            
        # Reduce in-degree for recipes that depend on curr_recipe
        for parent in graph[curr_recipe]:
            in_degree[parent] -= 1
            if in_degree[parent] == 0:
                queue.append(parent)

    # The math of 4. step is this
    # 1. Start (needed = {'burger': 2, 'sandwich': 3, 'bread': 8}):
    #     • burger has in_degree = 0. Pop burger (need 2):
    #         • Adds 2 × 1 = 2 sandwich (total: 3 + 2 = 5)
    #         • Adds 2 × 1 = 2 meat (total: 2)
    #         • Adds 2 × 1 = 2 bread (total: 8 + 2 = 10)
    # 2. Next (in_degree['sandwich'] becomes 0):
    #     • Pop sandwich (need 5):
    #         • Adds 5 × 2 = 10 bread (total: 10 + 10 = 20)
    #         • Adds 5 × 2 = 10 meat (total: 2 + 10 = 12)
    # 3. Next (in_degree['bread'] becomes 0):
    #     • Pop bread (need 20):
    #         • Adds 20 × 3 = 60 yeast (total: 60)
    #         • Adds 20 × 1 = 20 flour (total: 20)
    # 4. Final Result:
	#     • yeast: 60, flour: 20, meat: 12

        

    # 5. Extract only the raw supplies from the final totals
    return {supply: needed[supply] for supply in supplies}

# --- Input Data ---
recipes = {"bread": 8, "sandwich": 3, "burger": 2}
ingredients = [
    {"yeast": 3, "flour": 1},                # bread
    {"bread": 2, "meat": 2},                 # sandwich
    {"sandwich": 1, "meat": 1, "bread": 1}   # burger
]
supplies = {"yeast", "flour", "meat"}

# --- Output ---
total_supplies = calculate_supplies(recipes, ingredients, supplies)
print(total_supplies)