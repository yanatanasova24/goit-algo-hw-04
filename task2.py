import turtle

def koch_curve(t, order, size):
    if order == 0:
        t.forward(size)
    else:
        for angle in [60, -120, 60, 0]:
            koch_curve(t, order - 1, size / 3)
            t.left(angle)

def draw_koch_snowflake(order, size=300):
    window = turtle.Screen()
    window.bgcolor("white")

    t = turtle.Turtle()
    t.speed(0)

    # початкове позиціювання
    t.penup()
    t.goto(-size / 2, size / 3)
    t.pendown()

    # 3 сторони сніжинки
    for _ in range(3):
        koch_curve(t, order, size)
        t.right(120)

    window.mainloop()

if __name__ == "__main__":
    try:
        level = int(input("Введіть рівень рекурсії (наприклад, 0–6): "))
        if level < 0:
            print("Недопустиме значення! Використовую рівень 3.")
            level = 3

    except ValueError:
        print("Некоректне значення! Використовую рівень 3.")
        level = 3

    draw_koch_snowflake(level)