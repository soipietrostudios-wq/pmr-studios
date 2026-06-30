from flask import Flask

app = Flask(__name__)

@app.route("/")
def inicio():
    return """
<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8">
<title>PMR-STUDIOS</title>

<style>
body{
    background:black;
    color:white;
    font-family:Arial,sans-serif;
    text-align:center;
    padding-top:80px;
}

h1{
    color:red;
    font-size:50px;
}

button{
    background:red;
    color:white;
    border:none;
    padding:15px 35px;
    font-size:22px;
    border-radius:10px;
    cursor:pointer;
}
</style>

<script>
function iniciar(){

    let nome = prompt("Qual é o seu nome?");
    let idade = prompt("Qual é a sua idade?");
    let pais = prompt("Em qual país você mora?");
    let email = prompt("Qual é o seu e-mail?");

    if(
        nome === "soipietro" &&
        idade === "12" &&
        pais === "soilandia" &&
        email === "soipietro"
    ){
        alert("🔥 MODO ADMIN DESBLOQUEADO 🔥");
    } else {
        alert(
            "Nome: " + nome +
            "\\nIdade: " + idade +
            "\\nPaís: " + pais +
            "\\nE-mail: " + email +
            "\\n\\nAcesso normal liberado."
        );
    }
}
</script>

</head>

<body>

<h1>PMR-STUDIOS</h1>

<p>Bem-vindo ao meu site!</p>

<button onclick="iniciar()">
Começar
</button>

</body>
</html>
"""

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
