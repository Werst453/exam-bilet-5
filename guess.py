def guess_game(secret, guess):
    if guess < secret:
        return "Загаданное число больше"
    elif guess > secret:
        return "Загаданное число меньше"
    else:
        return "Угадал!"


secret_number = 50

while True:
    user_guess = int(input("Введите число: "))
    result = guess_game(secret_number, user_guess)
    print(result)
    if user_guess == secret_number:
        break
