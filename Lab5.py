mission = ''
mission_log = []
while mission != 'y':
    planet_input = input("Enter a planet name: ")
    mission_log.append(planet_input)
    mission = input('Is the mission over? (y/n): ')
    mission = mission.lower()
planet = input('Which planet do you want the neighbors for?: ')
position = mission_log.index(planet)
print('Planets neighboring ' + str(planet) + ':')
if len(mission_log) != (position + 1) and position != 0:
    print(mission_log[position - 1])
    print(mission_log[position + 1])
elif position == 0 and len(mission_log) > 1:
    print(mission_log[position + 1])
elif len(mission_log) == (position + 1) and len(mission_log) > 1:
    print(mission_log[position - 1])
elif len(mission_log) == 1:
    print('No neighboring planets')
    
print('Program ending...')

