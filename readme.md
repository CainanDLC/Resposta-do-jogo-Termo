# Resposta do jogo Termo

O **Termo** é um jogo de navegador onde o objetivo é adivinhar a palavra do dia com base no feedback das letras (posição correta, letra existente, etc.).

Este projeto automatiza esse processo, revelando:

* a palavra do dia atual
* e/ou a palavra do dia seguinte

O código utiliza a lista de palavras obtida diretamente do site do jogo (via inspeção), permitindo descobrir as respostas de forma automática.

## ▶️ Como usar

1. Clone o repositório:

```
gh repo clone CainanDLC/Resposta-do-jogo-Termo
```

2. Acesse a pasta:

```
cd Resposta-do-jogo-Termo
```

3. Crie um ambiente virtual:

```
python -m venv venv
venv\Scripts\activate
```

4. Instale as dependências:

```
python -m pip install tzdata
```

5. Execute o script:

```
python resposta_termo.py
```

---

Divirta-se contando para os seus amigos que você é um ótimo "adivinhador" 😉
