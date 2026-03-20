import json

while(True):
    recipe_json = {}
    recipe_json["type"] = "create:crushing"
    recipe_json["ingredients"] = []
    recipe_json["processing_time"] = 350
    recipe_json["results"] = []

    ingredient_dict = {}
    ingredient = input("Ingredient ex. \"(item|tag) (id)\":\n")
    ingredient = ingredient.split(' ')
    ingredient_dict[ingredient[0]] = ingredient[1]
    recipe_json["ingredients"].append(ingredient_dict)

    results_string = input("Results comma separated ex. \"(id) [int|float]\":\n")
    results = results_string.split(',')
    for r in results:
        result_dict = {}
        result = r.split(' ')
        if len(result) > 1:
            try:
                num = int(result[1])
                result_dict["count"] = num
            except ValueError:
                num = float(result[1])
                result_dict["chance"] = num
        result_dict["id"] = result[0]
        recipe_json["results"].append(result_dict)
    
    recipe_id = ingredient[1].replace("create:", '')
    with open(f"./src/data/createrecycled/recipe/crushing/{recipe_id}.json", 'w') as file:
        json.dump(recipe_json, file, indent=4)

    print(f"{recipe_id.replace('_', ' ').title()} recipe created!\n\n\n\n\n")