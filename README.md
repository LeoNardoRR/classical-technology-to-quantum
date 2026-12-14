<p align="center">
  <img src="docs/img/computer.jpg" alt="Computador quântico" width="100%">
</p>

<h1 align="center">Da computação clássica à quântica</h1>

<p align="center">
  Iniciação científica sobre fatoração de inteiros, algoritmo de Shor e o futuro da criptografia assimétrica.<br>
  <a href="https://www.fatec.edu.br/">FATEC Americana</a> · 2023
</p>

<p align="center">
  <img alt="Q#" src="https://img.shields.io/badge/Q%23-simulador-5C2D91">
  <img alt="Python" src="https://img.shields.io/badge/Python-3-3776AB?logo=python&logoColor=white">
  <img alt="Java" src="https://img.shields.io/badge/Java-BigInteger-ED8B00">
  <a href="LICENSE"><img alt="Licença GPL-3.0" src="https://img.shields.io/badge/licen%C3%A7a-GPL--3.0-green"></a>
</p>

## A pergunta

A segurança do RSA depende de uma conta fácil de fazer e difícil de desfazer: multiplicar dois primos grandes é rápido, mas descobri-los a partir do produto não é. O algoritmo de Shor, em um computador quântico grande o bastante, resolve essa segunda parte em tempo polinomial. O projeto estuda essa diferença na prática, em escala pequena.

## Como o Shor fatora um número

```mermaid
flowchart LR
    A["Escolher N e uma base a"] --> B["Parte quântica:<br>achar o período r de aˣ mod N"]
    B --> C{"r é par e<br>a^(r/2) ≢ −1 (mod N)?"}
    C -- não --> A
    C -- sim --> D["mdc(a^(r/2) ± 1, N)"]
    D --> E["Fatores de N"]
```

Com os valores usados no projeto, **N = 15** e **a = 7**:

| Etapa | Resultado |
| --- | --- |
| Período de `7ˣ mod 15` | `r = 4` (7, 4, 13, 1) |
| `mdc(7² − 1, 15)` | **3** |
| `mdc(7² + 1, 15)` | **5** |

O notebook chega ao período `r = 4` no simulador. O cálculo dos fatores acima é o passo matemático seguinte.

## Resultados

| Item | Situação |
| --- | --- |
| Busca de período em Q# para N = 15 | ✅ Executada em simulador |
| Fatoração clássica por divisão por tentativa | ✅ Implementada em Python, Java e Q# |

> [!IMPORTANT]
> Os notebooks em `quantico/shor/` reaproveitam o período de N = 15 em outros números, que são primos e não são fatorados. Por isso os tempos exibidos não medem fatoração, e a conclusão de ganho exponencial do [artigo](docs/artigo/sict) não é sustentada por este código. O artigo foi mantido como registro histórico.

## Publicações

- SILVA, E.; RIBEIRO, L.; EMBOAVA, S.; MIANO, M. [*Análise comparativa entre crivo quadrático e algoritmo quântico de Shor aplicado à criptografia*](https://artigos.fatecseg.com.br/index.php/fatecseg/article/view/119). III FatecSeg, Congresso de Segurança da Informação, 2023. ([cópia em PDF](docs/publicacoes/2023-fatecseg-crivo-quadratico-vs-shor.pdf))
- RIBEIRO, L. R.; SILVA, E. G.; EMBOAVA, S. G. R.; MIANO, M. G. V. [*Fatoração com algoritmo de Shor usando abordagens clássica e quântica*](https://bt.fatecsp.br/media/bulletins/bt56v1.pdf#page=73). Resumos do 25º SICT, Boletim Técnico da FATEC São Paulo, v. 56, 2023. ([cópia em PDF](docs/publicacoes/2023-sict-fatoracao-com-shor.pdf))

## Por onde começar

| Quero ver | Arquivo |
| --- | --- |
| O experimento principal | [`fatorar_shor.ipynb`](quantico/shor/fatorar_shor.ipynb) |
| O artigo | [`SICT_ELS_FINAL.pdf`](docs/artigo/sict/SICT_ELS_FINAL.pdf) |
| A fatoração clássica | [`generico.py`](classico/python/generico.py) |
| Hash de senha com bcrypt | [`blowfish.py`](criptografia/bcrypt/blowfish.py) |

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
  publicacoes/       versões publicadas, em PDF
  artigo/            versões do artigo e apresentações (SICT e FatecSeg)
  pesquisa/          textos de pesquisa
  capturas/          capturas de tela
web/                 esboço de interface, sem ligação com o algoritmo
```

## Como executar

```bash
git clone https://github.com/LeoNardoRR/classical-technology-to-quantum.git
```

```bash
cd classical-technology-to-quantum
```

**Fatoração clássica** (só precisa do Python):

```bash
python classico/python/generico.py
```

**Demonstração de bcrypt** (precisa de um MySQL local com um banco chamado `md5`, ou outro definido em `DB_NAME`; a tabela `usuarios` é apagada a cada execução):

```bash
pip install -r criptografia/bcrypt/requirements.txt
```

```bash
DB_PASSWORD=sua_senha python criptografia/bcrypt/blowfish.py
```

**Notebooks quânticos:** usam versões antigas do QDK (`%%qsharp`, `.simulate`) e do Qiskit, e precisam de adaptação para rodar nas versões atuais. Para conectar ao Azure Quantum, troque `<SUBSCRIPTION_ID>` pela sua assinatura.

## Próximos passos

- [ ] Calcular os fatores a partir do período, sortear a base `a` e repetir quando necessário
- [ ] Migrar para o QDK atual
- [ ] Refazer a comparação de tempos com semiprimos
- [ ] Testar automaticamente que 15 resulta em 3 e 5

## Equipe

| Orientação | Gestão | Desenvolvimento | Redação |
| :---: | :---: | :---: | :---: |
| [Dra. Mariana Godoy Vazquez Miano](http://lattes.cnpq.br/1666058085031027) | [Erick Galvão](https://github.com/erickgalvao04) | [Leonardo Ribeiro](https://github.com/LeoNardoRR) | [Stheffani Emboava](https://github.com/stheffani) |

## Créditos e licença

A implementação em Q# da busca de período foi adaptada de [tsmatz/quantum-algorithms-qsharp](https://github.com/tsmatz/quantum-algorithms-qsharp); os notebooks de referência estão em [`referencias/`](referencias/tsmatz-quantum-algorithms). A licença [GPL-3.0](LICENSE) deste repositório não se estende a esse código de terceiros.

## Referências

1. J. Preskill. *Quantum Computing in the NISQ era and beyond*. Quantum, 2, 79, 2018.
2. M. Nielsen, I. Chuang. *Quantum Computation and Quantum Information*. Cambridge University Press, 2010.
