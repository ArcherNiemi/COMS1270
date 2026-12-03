# Archer Niemi 12-3-2026

def rotate_seats1(seats, positions):
    new_seats = []
    for i in range(len(seats)):
        seat_index = (i - positions) % len(seats)
        new_seats.append(seats[seat_index])
    return new_seats

def rotate_seats2(seats, positions):
    seat_dict = {}
    for index,seat in enumerate(seats):
        seat_dict[seat] = (index + positions) % len(seats)
    sorted_seats = dict(sorted(seat_dict.items(), key=lambda x: x[1]))
    return  list(sorted_seats.keys())

def rotate_seats3(seats, positions):
    relative_position = positions % len(seats)
    return seats[-relative_position:] + seats[:-relative_position]

def rotate_seats4(seats, positions):
    new_seats = seats.copy()
    for i in range(len(seats)):
        new_seats[(i+positions) % len(seats)] = seats[i]
    return new_seats

def main():
    print(rotate_seats4(["FOX", "WOLF", "BUNNY", "BEAR","CAT"], 2))

if __name__ == "__main__":
    main()