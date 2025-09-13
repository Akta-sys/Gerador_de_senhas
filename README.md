# Gerador de Senhas Seguras em Python

Este é um gerador de **senhas aleatórias seguras** feito em Python.  
Permite criar senhas com letras maiúsculas, minúsculas, números e símbolos, garantindo boa segurança.

---
# Comandos

--length N → Define o tamanho da senha (padrão: 12)
--no-upper → Remove letras maiúsculas
--no-lower → Remove letras minúsculas
--no-digits → Remove números
--no-symbols → Remove símbolos especiais
--no-require → Não obriga que cada tipo de caractere apareça na senha

# Dependências

Python 3.8 ou superior
Nenhuma biblioteca externa necessária (usa apenas módulos padrão do Python)

# Como usar

1. Clone o repositório ou baixe os arquivos.  
2. Abra o terminal na pasta do projeto.  
3. Execute o script:

```bash
python gerador.py --length 16
