# Automação de Cadastro de Produtos - PyAutoGUI & Pandas

Este projeto automatiza o processo de login e cadastro de produtos em um sistema web, utilizando Python para ler dados de um arquivo estruturado e realizar o preenchimento automático dos formulários.

## Estrutura do Projeto

O projeto utiliza uma abordagem de automação baseada em interface gráfica (GUI) e processamento de dados tabulares:

### 1. Script Auxiliar (`auxiliar.py`)
Ferramenta de suporte utilizada para mapear as coordenadas exatas dos campos de formulário e botões na tela.
* **Utilidade**: Identifica a posição `Point(x, y)` necessária para os cliques de navegação e foco nos campos de entrada.

### 2. Base de Dados (`produtos.csv`)
Arquivo contendo a lista de produtos a serem cadastrados.
* **Campos**: Inclui código, marca, tipo, categoria, preço unitário, custo e observações.
* **Processamento**: O script utiliza a biblioteca **Pandas** para percorrer cada linha desta base de forma eficiente.

### 3. Script Principal (`main.py`)
Executa o fluxo completo da automação:
* **Navegação**: Abre o navegador e acessa o sistema de gerenciamento.
* **Autenticação**: Realiza o login automático no sistema.
* **Loop de Cadastro**: Itera sobre a tabela de produtos, preenchendo campo a campo (código, marca, tipo, etc.) e enviando o formulário.
* **Controle de Fluxo**: Utiliza pausas estratégicas (`time.sleep`) e comandos de teclado (`tab`) para garantir a sincronia com o carregamento da página.

## Lógica de Implementação

* **Integração de Dados**: O projeto demonstra proficiência em manipulação de dados ao converter um arquivo CSV em comandos de interface em tempo real.
* **Precisão de Interface**: A automação foi configurada para lidar com campos vazios (como o de observações), garantindo que o fluxo não seja interrompido por dados ausentes.
* **Eficiência**: Substitui o cadastro manual repetitivo por um processo programático de alta velocidade.

## Tecnologias Utilizadas

* **Python 3.13**
* **PyAutoGUI**: Controle de mouse e teclado.
* **Pandas**: Leitura e manipulação da base de dados CSV.
* **Time**: Gestão de intervalos de execução.

## Como Utilizar

1. Instale as dependências: `pip install pyautogui pandas`.
2. Certifique-se de que o arquivo `produtos.csv` está na mesma pasta.
3. Execute o `main.py` e evite interagir com o mouse/teclado durante a execução.