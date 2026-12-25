class Building:
    def __init__(self, square, cost_metre, number_people):
        self.square = square
        self.cost_metre = cost_metre
        self.number_people = number_people

    def total_cost(self):
        return self.cost_metre * self.square

    def __lt__(self, other):
        if type(self) is not type(other):
            raise TypeError("разных типов дома, нельзя сравнивать")
        return self.total_cost() < other.total_cost()


class Village_Building(Building):
    def __init__(self, square, cost_metre, number_people, has_sauna):
        super().__init__(square, cost_metre, number_people)
        self.has_sauna = has_sauna

    def cost_per_person(self):
        return self.total_cost() / self.number_people


class City_Building(Building):
    def __init__(self, square, cost_metre, number_people, floor):
        super().__init__(square, cost_metre, number_people)
        self.floor = floor

    def cost_per_person(self):
        return self.total_cost() / self.number_people

village1 = Village_Building(300, 10, 30, True)
village2 = Village_Building(500, 20, 20, False)

flat_house1 = City_Building(90, 300, 3, 21)
flat_house2 = City_Building(100, 60, 2, 13)

print('Проверка методов')
print("итоговая сумма в 1 деревне", village1.total_cost())
print("Соотношение стоимости к числу проживающих в 2 деревне", village2.cost_per_person())
print("Соотношение стоимости к числу проживающих в 1 квартирном доме", flat_house1.cost_per_person())
print('\n')

print('Проверка доп полей у потомков')
print("есть ли сауна у 2 деревни", village2.has_sauna)
print("какой этаж у 1 квартирного дома", flat_house1.floor)
print('\n')

print('Проверка "нового" оператора')
print("village1 < village2 ?", village1 < village2)
print("village2 < flat_house1 ?", village2 < flat_house1)
