#sets are unique and unordered.
pilau_ingredients={"rice","beef","water","tomato paste","garlic","ginger","salt","onions"}
chicken_ingredients={"salt","water","ginger","oregano","black pepper","onions","soy sauce","water"}
print(chicken_ingredients)
print(chicken_ingredients.union(pilau_ingredients))
print(chicken_ingredients.intersection(pilau_ingredients))
print(chicken_ingredients.difference(pilau_ingredients))
print(chicken_ingredients.symmetric_difference(pilau_ingredients))

