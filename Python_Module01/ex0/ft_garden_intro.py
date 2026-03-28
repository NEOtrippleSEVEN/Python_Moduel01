# **************************************************************************** #
#                                                                              #
#                                                         :::      ::::::::    #
#    ft_garden_intro.py                                 :+:      :+:    :+:    #
#                                                     +:+ +:+         +:+      #
#    By: kmurched <kmurched@student.42.fr>          +#+  +:+       +#+         #
#                                                 +#+#+#+#+#+   +#+            #
#    Created: 2026/03/23 17:07:29 by kmurched          #+#    #+#              #
#    Updated: 2026/03/26 16:47:24 by kmurched         ###   ########.fr        #
#                                                                              #
# **************************************************************************** #

class Plant():
	def __init__(self, name, height, age):
		self.name = name.capitalize()
		self.height = height 
		self.age = age
	def __str__(self):
		plant = f" Plant: {self.name}\n Height: {self.height}cm\n Age: {self.age}\n"
		return plant

if __name__ == "__main__":
	print("\n === Welcome to My Garden ===\n")
	plants = Plant('rose', 25, 30)
	print(plants)

	print("\n === End Program ===")
