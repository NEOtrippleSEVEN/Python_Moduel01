# **************************************************************************** #
#                                                                              #
#                                                         :::      ::::::::    #
#    ft_garden_data.py                                  :+:      :+:    :+:    #
#                                                     +:+ +:+         +:+      #
#    By: kmurched <kmurched@student.42.fr>          +#+  +:+       +#+         #
#                                                 +#+#+#+#+#+   +#+            #
#    Created: 2026/03/23 22:58:59 by kmurched          #+#    #+#              #
#    Updated: 2026/03/27 16:48:02 by kmurched         ###   ########.fr        #
#                                                                              #
# **************************************************************************** #


class Plant():
	def __init__(self, name:str, height, age ):
		self.name = name.capitalize()
		self.height = f"{height}cm" 
		self.age = f"{age} days old"
	def __str__(self):
		return f"{self.name}, {self.height}, {self.age}"

if __name__ == "__main__":
	print("\n === garden plant Registery === \n")
	data = [ 
		('rose', 25, 30),
		('sunflower', 80, 45),
		('cactus', 15, 120),
	]
	Plants = [Plant(*item) for item in data]
	for item in Plants:
		print(item)
