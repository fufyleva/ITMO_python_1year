import json
import functions

def main_all(items: list, size: tuple, cur_points: int):
    area, value = functions.get_area_value(items)
    result = []  # где храним все варианты с положительными значениями очков выживания
    n = len(value) # всего предметов

    def find_all_solutions(i: int, valid_area: int, taken_points: int, chosen: dict):
        if i == n:  # завершение рекурсии (перебрали все)
            if taken_points > 0:
                result.append([chosen, taken_points])
            return
        elif area[i] <= valid_area: # берем предмет
            find_all_solutions(i + 1, valid_area - area[i], taken_points + value[i] * 2,
                               chosen | {items[i].get('name'): area[i]})
        find_all_solutions(i + 1, valid_area, taken_points, chosen)  # не берем предмет
    find_all_solutions(0, size[0] * size[1], cur_points - sum(value), {})
    result.sort(key=lambda x: -x[1])
    for i in range(len(result)):
        print(f'\n-------- вариант {i + 1} --------')
        functions.appearance(size, result[i][0], result[i][1])  # рисуем предметы


all_items = json.load(open('all_items.json'))
main_all(all_items, (2, 4), 15)
