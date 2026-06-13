cities = [
    {'name':'Delhi', 'population':19000000},
    {'name':'Mumbai', 'population':20000000},
    {'name':'Jaipur', 'population':4000000},
    {'name':'Shillong', 'population':500000},
    {'name':'Chennai', 'population':11000000}
]


print('Population Analyzer')
print('--------------------')

highest_population = cities[0]['population']
highest_population_city = cities[0]['name']
lowest_population = cities[0]['population']
lowest_population_city = cities[0]['name']  

for city in cities:
  if city['population'] > highest_population:
    highest_population = city['population']
    highest_population_city = city['name']


  if city['population'] < lowest_population:
    lowest_population = city['population']
    lowest_population_city = city['name'] 
print('highest population:', highest_population)
print('highest population city:', highest_population_city)
print('lowest population:', lowest_population)
print('lowest population city:', lowest_population_city)