async function carregarCarros() {

    const resposta = await fetch("/carros/listar");

    const carros = await resposta.json();

    let html = "";

    carros.forEach(carro => {
        html += `
            <div class="card">
                <div class="card-content">
                    <img src="${carro.imagem}" alt="${carro.modelo}">
                    <h3>${carro.marca} ${carro.modelo}</h3>
                    <p>${carro.ano} • ${carro.cor}</p>
                    <div class="preco">
                        R$ ${carro.preco}
                    </div>
                </div>
            </div>
        `;
    });

    document.getElementById("lista-carros").innerHTML = html;
}

carregarCarros();