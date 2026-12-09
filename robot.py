"""ОТС, ЛР1, вариант 1. Абдулжелилов Мурад Магомедович, ИВТИИбд-11.
Квадратная спираль из центра наружу. Запуск: python robot.py
Проверка без окна: python robot.py --headless --turns 5
"""
import argparse
import json
from pathlib import Path

def simulate(num_turns=5):
    if not isinstance(num_turns, int) or num_turns < 1:
        raise ValueError("Количество витков должно быть положительным целым")
    model = json.loads(Path(__file__).with_name("model.json").read_text(encoding="utf-8"))
    x = y = 0
    turn, state = 1, "INIT"
    points = [(x, y)]
    log = []
    heading = 90
    vectors = {90: (0, 1), 180: (-1, 0), 270: (0, -1), 0: (1, 0)}
    guards = {"True": lambda: True, "turn > num_turns": lambda: turn > num_turns,
              "y >= turn": lambda: y >= turn, "x <= -turn": lambda: x <= -turn,
              "y <= -turn": lambda: y <= -turn, "x >= turn": lambda: x >= turn}
    headings = {"t.setheading(90)": 90, "t.setheading(180)": 180,
                "t.setheading(270)": 270, "t.setheading(0)": 0}
    # Условия и действия сопоставлены с функциями, произвольный eval не нужен.
    while state != "STOP":
        transition = next((r for r in model["transitions"]
                           if r["from"] == state and guards[r["condition"]]()), None)
        if transition:
            previous = state
            for action in transition["actions"]:
                if action in headings:
                    heading = headings[action]
                elif action == "turn = turn + 1":
                    turn += 1
                else:
                    raise ValueError("Неизвестное действие модели: " + action)
            state = transition["to"]
            log.append({"from": previous, "to": state, "x": x, "y": y, "turn": turn})
            continue
        if state not in model["process_assignments"]:
            raise RuntimeError("У состояния нет процесса и разрешённого перехода")
        dx, dy = vectors[heading]
        x, y = x + dx, y + dy
        points.append((x, y))
    return points, log

def main():
    parser = argparse.ArgumentParser(description="Квадратная спираль: вариант 1")
    parser.add_argument("--turns", type=int, default=5)
    parser.add_argument("--headless", action="store_true")
    args = parser.parse_args()
    try:
        points, log = simulate(args.turns)
    except ValueError as exc:
        parser.error(str(exc))
    if args.headless:
        print(json.dumps({"turns": args.turns, "steps": len(points)-1,
                          "final": points[-1], "state": log[-1]["to"],
                          "transitions": log}, ensure_ascii=False, indent=2))
        return
    import turtle
    screen = turtle.Screen()
    screen.title("ОТС, ЛР1, вариант 1 — спираль наружу")
    bound = max(6, args.turns + 1) * 10
    screen.setworldcoordinates(-bound, -bound, bound, bound)
    t = turtle.Turtle()
    t.shape("turtle")
    t.pencolor("#244e78")
    t.pensize(2)
    t.speed(5)
    for (x0, y0), (x1, y1) in zip(points, points[1:]):
        dx, dy = x1-x0, y1-y0
        t.setheading({(0, 1):90, (-1, 0):180, (0, -1):270, (1, 0):0}[(dx,dy)])
        t.forward(10)
    t.setheading(90)
    screen.exitonclick()

if __name__ == "__main__":
    main()
