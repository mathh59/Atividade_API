async function login() {
    const email = document.getElementById("email").value;
    const senha = document.getElementById("senha").value;

    const resposta = await fetch("/auth/login_form", {
        method: "POST",
        headers: {
            "Content-Type": "application/x-www-form-urlencoded"
        },
        body: `username=${email}&password=${senha}`
    });

    const dados = await resposta.json();

    localStorage.setItem("token", dados.access_token);

    alert("Login realizado!");
}