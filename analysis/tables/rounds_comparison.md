# Comparação entre rodadas

| Rodada | Modelo | Prompt | Itens/resp. | Revocação | Precisão | F1 | FP em código correto | Principal (qualquer) | Principal (1º) | Categoria | Fora do escopo | Sem mapear |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| round_01 | claude-opus-5-5 | P0 | 2.22 | 0.98 | 0.71 | 0.82 | 0.59 | 0.81 | 0.71 | 0.98 | 58 | 0 |
| round_01 | claude-opus-5-5 | P1 | 1.48 | 0.98 | 0.81 | 0.89 | 0.32 | 0.77 | 0.67 | 0.98 | 2 | 0 |
| round_01 | gemini-2.5-flash | P0 | 0.99 | 0.90 | 0.75 | 0.81 | 0.44 | 0.50 | 0.48 | 0.80 | 19 | 0 |
| round_01 | gemini-2.5-flash | P1 | 1.19 | 0.92 | 0.73 | 0.81 | 0.50 | 0.29 | 0.20 | 0.96 | 1 | 0 |
| round_02 | claude-opus-5-5 | P0 | 0.73 | 0.92 | 0.74 | 0.82 | 0.47 | 0.73 | 0.73 | 0.84 | 13 | 0 |
| round_02 | claude-opus-5-5 | P1 | 0.49 | 0.82 | 0.98 | 0.89 | 0.03 | 0.93 | 0.93 | 0.95 | 0 | 0 |
| round_02 | gemini-2.5-flash | P0 | 0.87 | 0.98 | 0.67 | 0.79 | 0.71 | 0.50 | 0.50 | 0.71 | 23 | 0 |
| round_02 | gemini-2.5-flash | P1 | 0.70 | 0.90 | 0.76 | 0.82 | 0.41 | 0.64 | 0.64 | 0.86 | 0 | 0 |
| round_03 | claude-opus-5-5 | P0 | 0.65 | 0.92 | 0.83 | 0.87 | 0.27 | 0.78 | 0.78 | 0.87 | 11 | 0 |
| round_03 | claude-opus-5-5 | P1 | 0.51 | 0.84 | 0.98 | 0.90 | 0.03 | 0.88 | 0.88 | 0.98 | 0 | 0 |
| round_03 | gemini-2.5-flash | P0 | 0.60 | 0.76 | 0.74 | 0.75 | 0.38 | 0.54 | 0.54 | 0.81 | 3 | 0 |
| round_03 | gemini-2.5-flash | P1 | 0.55 | 0.76 | 0.80 | 0.78 | 0.27 | 0.65 | 0.65 | 0.81 | 0 | 0 |

## RQ2: diferença P1 − P0 dentro de cada rodada

| Rodada | Modelo | Revocação | Precisão | FP em código correto | Principal (1º) |
| --- | --- | --- | --- | --- | --- |
| round_01 | claude-opus-5-5 | +0.00 | +0.11 | -0.26 | -0.04 |
| round_01 | gemini-2.5-flash | +0.02 | -0.02 | +0.06 | -0.28 |
| round_02 | claude-opus-5-5 | -0.10 | +0.24 | -0.44 | +0.19 |
| round_02 | gemini-2.5-flash | -0.08 | +0.09 | -0.29 | +0.14 |
| round_03 | claude-opus-5-5 | -0.08 | +0.14 | -0.24 | +0.10 |
| round_03 | gemini-2.5-flash | +0.00 | +0.06 | -0.12 | +0.11 |
