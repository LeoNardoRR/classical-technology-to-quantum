<img src="docs/img/computer.jpg">

# Da computação clássica à quântica

Iniciação científica na [FATEC Americana](https://www.fatec.edu.br/), orientada pela [Dra. Mariana Godoy Vazquez Miano](http://lattes.cnpq.br/1666058085031027), sobre fatoração de inteiros, o algoritmo de Shor e o impacto na criptografia assimétrica.

## O que o projeto mostra (e o que não mostra)

- **Funciona:** busca de período do algoritmo de Shor em Q# (adaptada do [código de tsmatz](referencias/tsmatz-quantum-algorithms)), executada em simulador para **N=15, a=7**, que retorna período 4.
- **Não conclusivo:** a comparação de tempos entre abordagem clássica e quântica. Nos notebooks de `quantico/shor/`, o período de N=15 é reaproveitado em outros números (primos), que não são fatorados.
- **Ressalva sobre o artigo:** a conclusão de ganho exponencial em [`docs/artigo/sict`](docs/artigo/sict) não é sustentada pelo código deste repositório. O artigo foi mantido como registro histórico.

## Estrutura

```text
quantico/
  shor/              notebooks principais (Q#), exemplo em Qiskit e rascunhos
  primeiros-passos/  primeiros testes com qubits
classico/
  python/            fatoração por divisão por tentativa
  java/              idem, de 16 a 256 bits (128 e 256 na prática não terminam)
  qsharp/            idem, em Q#
criptografia/        bcrypt, RSA e arquivos de banco de dados
analise/             gráfico comparativo (incompleto)
referencias/         código de terceiros usado no estudo
docs/
  artigo/            versões do artigo e apresentações (SICT e FatecSeg)
  pesquisa/          textos de pesquisa
  capturas/          capturas de tela
web/                 esboço de interface, sem ligação com o algoritmo
```

Apesar do nome antigo ("Fermat"), os códigos clássicos fazem divisão por tentativa. O exemplo em Qiskit usa uma API antiga e não foi verificado.

## Como executar

```bash
git clone https://github.com/LeoNardoRR/classical-technology-to-quantum.git
```

Os notebooks usam versões antigas do QDK (`%%qsharp`, `.simulate`) e do Qiskit; nas versões atuais precisam de adaptação. Para conectar ao Azure Quantum, troque `<SUBSCRIPTION_ID>` pela sua assinatura.

Demonstração de bcrypt (precisa de um MySQL local):

```bash
pip install -r criptografia/bcrypt/requirements.txt
```

```bash
DB_PASSWORD=sua_senha python criptografia/bcrypt/blowfish.py
```

## Equipe

| Orientação | Gestão | Desenvolvimento | Redação |
| :---: | :---: | :---: | :---: |
| Mariana Godoy | [Erick Galvão](https://github.com/erickgalvao04) | [Leonardo Ribeiro](https://github.com/LeoNardoRR) | [Stheffani](https://github.com/stheffani) |

## Licença

[GPL-3.0](LICENSE)
