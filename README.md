<img src="img/computer.jpg">

# Da computação clássica à quântica

Iniciação científica na [FATEC Americana](https://www.fatec.edu.br/), orientada pela [Dra. Mariana Godoy Vazquez Miano](http://lattes.cnpq.br/1666058085031027), sobre fatoração de inteiros, o algoritmo de Shor e o impacto na criptografia assimétrica.

## O que o projeto mostra (e o que não mostra)

- **Funciona:** circuito de Shor em Q# (QFT, soma e exponenciação modular), com busca de período em simulador para **N=15, a=7**, que retorna período 4.
- **Não conclusivo:** a comparação de tempos entre abordagem clássica e quântica. Nos notebooks de `SICT/shor-q#/result/`, o período de N=15 é reaproveitado em outros números (primos), que não são fatorados.
- **Ressalva sobre o artigo:** a conclusão de ganho exponencial em [`SICT/artigos`](SICT/artigos) não é sustentada pelo código deste repositório. O artigo foi mantido como registro histórico.

## Estrutura

| Pasta | Conteúdo |
| --- | --- |
| `SICT/shor-q#/result` | Notebooks principais (Q#) e fatoração clássica em Python |
| `SICT/shor-q#/tests` | Rascunhos e experimentos |
| `SICT/fermat-java` | Fatoração por **divisão por tentativa** (apesar do nome, não é o método de Fermat); com 128 e 256 bits, na prática não termina |
| `SICT/fermat-q#` | Divisão por tentativa em Q# |
| `SICT/shor-java` | Exemplo de Shor em Python/Qiskit (API antiga, não verificado) |
| `SICT/artigos`, `research` | Artigo e textos de pesquisa |
| `FATECSEG` | Exercícios de criptografia: bcrypt, RSA e fatoração clássica |
| `quantum` | Primeiros testes com qubits |
| `Web` | Esboço de interface, sem ligação com o algoritmo |

## Como executar

```bash
git clone https://github.com/LeoNardoRR/classical-technology-to-quantum.git
```

Os notebooks usam versões antigas do QDK (`%%qsharp`, `.simulate`) e do Qiskit; nas versões atuais precisam de adaptação. Para conectar ao Azure Quantum, troque `<SUBSCRIPTION_ID>` pela sua assinatura.

Demonstração de bcrypt (precisa de um MySQL local):

```bash
pip install -r FATECSEG/blowfish/requirements.txt
```

```bash
DB_PASSWORD=sua_senha python FATECSEG/blowfish/blowfish.py
```

## Equipe

| Orientação | Gestão | Desenvolvimento | Redação |
| :---: | :---: | :---: | :---: |
| Mariana Godoy | [Erick Galvão](https://github.com/erickgalvao04) | [Leonardo Ribeiro](https://github.com/LeoNardoRR) | [Stheffani](https://github.com/stheffani) |

## Licença

[GPL-3.0](LICENSE)
