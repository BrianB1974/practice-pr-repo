import os
import webbrowser


def greet(name):
    return "Hello, " + name + "!"


def open_greeting_page(name):
    html = "<html><body><h1>{}</h1></body></html>".format(greet(name))
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "greeting.html")
    with open(path, "w") as f:
        f.write(html)
    webbrowser.open("file://" + path)


if __name__ == "__main__":
    print(greet("world"))
    open_greeting_page("world")
