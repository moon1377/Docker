from flask import Flask, render_template
import random

app = Flask(__name__)

# list of cat images
images = ["https://media.tenor.com/abdvZmOX64QAAAAj/cat-cat-meme.gif",
          "https://media.tenor.com/2xQlZTwZvLYAAAAj/soeshi-soeshi-dance.gif",
          "https://media.tenor.com/e1Clh0ipt5UAAAAj/guitarrista.gif",
          "https://media1.tenor.com/m/TL3jDy5vpHUAAAAd/burrito.gif",
          "https://media.tenor.com/FYsjyvi3C7kAAAAj/rupert-cat.gif",
          "https://media.tenor.com/QUSMUwP4DX4AAAAj/plink-cat-blink.gif"
   
    ]

@app.route('/')
def index():
    url = random.choice(images)
    return render_template('index.html', url=url)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)