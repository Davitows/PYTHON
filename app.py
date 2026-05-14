from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
 return """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Document</title>
</head>
<body style= "padding: 10px">
    <header style= "padding: 10px">
        <h1 style="font-size: 25px; color: red">DAVI COSTA DE OLIVEIRA</h1>
        <p>O mais aura da escola</p>
        <p>auradavi@gmail.trabalho.com</p>
        <p>(31)96767-6969</p>
    </header>
    <main style= "padding: 10px">
        <h1 style="font-size: 15px; color: red">Objetivos</h1>
        <p style= "padding: 10px">Meu atual objetivo é desempenhar as funções do meu cargo, contribuindo com minhas habilidades e desenvolvendo as competências necessárias</p>

        <h2 style="font-size: 15px; color: red">Mestre Super Ultra nessas areas</h2>

        <ul style= "padding: 10px">
            <li>SWIFT</li>
            <li>C#</li>
            <li>HTML</li>
            <li>PYTHON</li>
            <li>DART</li>
            <li>KOTLIN</li>
            <li>JAVA</li>
            <li>AURA DEMAIS</li>
        </ul>

        <h2 style= "padding: 10px"
        >linguas</h2>

        <ul style= "padding: 10px">
            <li>INGLES (NATURAL)</li>
            <li>PORTUGUES</li>
            <li>ITALIANO</li>
            <li>FRANCES</li>
            <li>ESPANHOL</li>
            <li>JAPONES</li>
            <li>MANDARIM</li>
            <li>ARABE</li>
            <li>TURCO</li>
            <li>DINAMARQUES</li>
            <li>HOLANDES</li>
        </ul>
    </main>
    
</body>
</html>

 """

app = Flask(__name__)

@app.route("/hello")
def homedois():
 return "hello world!"

if __name__ == '__main__':
 app.run(debug=True)