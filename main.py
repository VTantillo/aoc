import math


def main():
    with open("./input/day-1.txt", "r") as f:
        ids = [int(id) for id in f]
        print(ids)

        id_set: dict[int, int] = {}

        for i in ids:
            id = id_set.get(i)
            id_set[i] = id + 1 if id is not None else 1

        sorted_dict = dict(
            sorted(id_set.items(), key=lambda item: item[1], reverse=True)
        )

        vals = []
        for k in sorted_dict:
            if len(vals) < 3:
                vals.append(k)

        print(vals)
        answer = math.prod(vals)
        print(answer)


if __name__ == "__main__":
    main()
