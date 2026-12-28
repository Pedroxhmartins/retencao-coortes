# Quem voltou a comprar?

**284 de 658 clientes voltaram no mês seguinte à primeira compra.** Isso representa 43,2% da base elegível nos dados fictícios. Em junho entraram mais 185 clientes. Como julho está fora do período observado, esses clientes ainda não entram nessa conta.

[**Abrir o painel interativo**](https://pedroxhmartins.github.io/retencao-coortes/) · [Ver a consulta SQL](coortes.sql)

### Como ler a matriz

Cada linha agrupa quem fez a primeira compra paga no mesmo mês. M0 representa a entrada. M1 representa o mês seguinte, mesmo que a primeira compra tenha ocorrido no último dia do mês. Uma pessoa pode retornar em M2 mesmo sem ter comprado em M1.

| Entrada | M0 | M1 | M2 | M3 | M4 | M5 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Jan | 120 | 49 | 53 | 36 | 33 | 25 |
| Fev | 96 | 40 | 28 | 25 | 25 | — |
| Mar | 145 | 67 | 66 | 60 | — | — |
| Abr | 160 | 63 | 65 | — | — | — |
| Mai | 137 | 65 | — | — | — | — |
| Jun | 185 | — | — | — | — | — |

Em M5, apenas janeiro tem dados. Comparar os 20,8% de M5 com os 43,2% de M1 mistura grupos diferentes. Para medir a mudança dentro de janeiro, compare 49/120 com 25/120.

### Reproduza localmente

Com Python 3.10 ou superior, rode na pasta do projeto

```bash
python -m unittest -v
python gerar.py
```

Abra `index.html` no navegador. Selecione M1 a M5 ou alterne entre **Taxas** e **Clientes**. O painel funciona offline.

- [gerar.py](gerar.py) gera pedidos fictícios com semente fixa, incluindo cancelamentos e compras repetidas.
- [coortes.sql](coortes.sql) identifica a primeira compra paga, deduplica clientes por mês e cruza cada coorte com seis períodos. Um mês encerrado sem recompra retorna zero. Um período futuro retorna `NULL`.
- [painel.html](painel.html) recebe somente os totais agregados. A taxa geral divide a soma das recompras únicas pela soma dos tamanhos das coortes elegíveis.
- [test_coortes.py](test_coortes.py) valida a virada de ano, lacunas, cancelamentos, duplicidades e base vazia.

[Pedro Martins](https://github.com/Pedroxhmartins) · [Portfólio](https://pedroxhmartins.github.io/portfolio/)
