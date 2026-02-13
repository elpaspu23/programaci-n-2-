from flask import Flask, render_template_string

app = Flask(__name__)

@app.route('/clase_1')
def hola_mundo():
    contenido_html="<h1>Hola mundo</h1>"

    return render_template_string(contenido_html)

if __name__ == '__main__':
    app.run(debug=True)
