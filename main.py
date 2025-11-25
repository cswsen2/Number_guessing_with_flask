from flask import Flask
import random

random_int = random.randint(0,9)

app = Flask(__name__)

def check_number_decorator(func):
    def wrapper(*args,**kwargs):
        guess = kwargs.get("guessed_number")
        if guess == random_int:
            return ("<p style='color: red;'>You guessed right<p>"
                    "<img src='https://media.giphy.com/media/4T7e4DmcrP9du/giphy.gif'>")
        elif guess > random_int:
            return ("<p style='color: yellow;'>Too high try again<p>"
                    "<img src='https://media.giphy.com/media/3o6ZtaO9BZHcOjmErm/giphy.gif'>")
        elif guess < random_int:
            return ("<p style='color: blue;'>Too Low try again<p>"
                    "<img src='https://media.giphy.com/media/jD4DwBtqPXRXa/giphy.gif'>")
    return wrapper


@app.route("/")
def hello_world():
    return ("<h1>Guess a number between 0 and 9</h1>"
            "<img src='https://media.giphy.com/media/3o7aCSPqXE5C6T8tBC/giphy.gif'>")

@app.route("/<int:guessed_number>")
@check_number_decorator
def number(guessed_number):
    return f"{guessed_number}"

if __name__ == "__main__":
    app.run(debug=True)