# **************************************************************************** #
#                                                                              #
#                                                         :::      ::::::::    #
#    ft_plant_growth.py                                 :+:      :+:    :+:    #
#                                                     +:+ +:+         +:+      #
#    By: kmurched <kmurched@student.42.fr>          +#+  +:+       +#+         #
#                                                 +#+#+#+#+#+   +#+            #
#    Created: 2026/03/27 16:48:34 by kmurched          #+#    #+#              #
#    Updated: 2026/03/28 18:35:36 by kmurched         ###   ########.fr        #
#                                                                              #
# **************************************************************************** #

class Plant():
	def __init__(self, name:str, height, age ):
		self.name = name.capitalize()
		self.height = int(height) 
		self.age = int(age)
	def __str__(self):
		return f"{self.name}: {self.height}cm, {self.age} Days old"

def grow():
	
	for x in Plant:
		range()
	x = Plant()


day_1 + 1 = Day_2
day_2 + 1 = day_3


height_1 + 0.8 = height_2
height_2 + 0.8 = height_3




type coordinates = tuple[float, float]
type Path = list[coordinates]

path: Path = [(1.0, 2.0), (9.2, 3.4)]

print(path)
print(Plant)