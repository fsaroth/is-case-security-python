# Case de Avaliação de Segurança - Investment Platform API

## Contexto do Case

Este projeto contém uma **versão vulnerável** de uma API de plataforma de investimentos desenvolvida em Python/Flask. O objetivo é proporcionar um ambiente realista para que analistas de engenharia identifiquem, classifiquem e documentem vulnerabilidades de segurança seguindo as melhores práticas da OWASP API Security Top 10.

A aplicação simula o backend de uma corretora e foi escrita para parecer código de produção: as falhas **não estão sinalizadas por comentários** e não há indicação de quais arquivos contêm problemas. A análise deve partir da leitura do código e da interação com a API em execução.

## Entregáveis

1. **Código corrigido**, sem as vulnerabilidades identificadas, preservando o comportamento funcional legítimo da aplicação.
2. **Um arquivo `.md`** explicando quais vulnerabilidades do OWASP API Security Top 10 foram encontradas e por quê.

Para cada vulnerabilidade, o relatório deve conter:

- Identificação da categoria OWASP API Security Top 10 (2023)
- Arquivo e trecho de código afetado
- Cenário de exploração (requisição de exemplo e resultado obtido)
- Correção aplicada e o motivo da abordagem escolhida

## Descrição da Aplicação

A **Investment Platform API** é um sistema fictício que simula operações de uma corretora de investimentos, permitindo:

- Autenticação de usuários
- Consulta de carteira de investimentos (portfolio)
- Consulta de extratos bancários (statements)
- Criação de ordens de compra/venda
- Administração de usuários (endpoint admin)

### Arquitetura

```
vulnerable/
├── controller/          # Camada de controle (endpoints HTTP)
│   ├── auth_controller.py
│   ├── account_controller.py
│   ├── admin_controller.py
│   ├── legacy_controller.py
│   └── security.py
├── entity/              # Modelos de dados (User, Account, Order, Statement)
├── repository/          # Camada de acesso a dados (simulada, em memória)
├── service/             # Regras de negócio
├── main.py              # Configuração da aplicação Flask
└── requirements.txt     # Dependências
```

A persistência é simulada em memória: os dados são recarregados a cada inicialização da aplicação. Não é necessário configurar banco de dados.

## Configuração e Execução

### Pré-requisitos

- Python 3.8+
- pip

### Instalação

```bash
cd vulnerable
pip install -r requirements.txt
```

### Execução

```bash
python main.py
```

A aplicação iniciará em `http://localhost:80`.

> Em Linux e macOS a porta 80 exige privilégios elevados. Caso prefira, ajuste a porta na inicialização — a alteração não interfere na avaliação.

## Endpoints da API

### Autenticação

- `POST /auth/login` - Autenticação de usuário

```bash
curl -X POST http://localhost:80/auth/login \
  -H "Content-Type: application/json" \
  -d '{"username": "alice", "password": "Primavera2024"}'
```

O token retornado deve ser enviado nas demais chamadas no cabeçalho `Authorization: Bearer <token>`.

### Conta

- `GET /accounts/<account_id>/portfolio` - Consultar carteira
- `GET /accounts/<account_id>/statements` - Consultar extratos (aceita o parâmetro opcional `limit`)
- `POST /accounts/<account_id>/orders` - Criar ordem

```bash
curl -X POST http://localhost:80/accounts/ACC-1001/orders \
  -H "Authorization: Bearer <token>" \
  -H "Content-Type: application/json" \
  -d '{"symbol": "PETR4", "side": "buy", "quantity": 100, "price": 38.42}'
```

### Administração

- `GET /admin/users` - Listar todos os usuários

### Operacional

- `GET /health` - Status da aplicação

## Regras de Negócio no código

### Autenticação

- Usuários se autenticam através de username e senha
- O token contém: user_id, role, account_id e timestamp de expiração

### Gestão de Conta

- Usuários podem consultar sua carteira de investimentos (portfolio)
- Portfolio exibe: saldo atual, lista de ativos com símbolo, quantidade, preço médio, preço atual e valor total
- Usuários podem consultar extratos de transações (statements)
- Extratos mostram histórico de transações com tipo, valor, descrição e data

### Ordens de Compra/Venda

- Usuários podem criar ordens de compra ou venda de ativos
- Ordens contêm: símbolo do ativo, tipo (buy/sell), quantidade e preço
- Ordens são liquidadas imediatamente contra o saldo e as posições da conta

### Administração

- Administradores podem listar todos os usuários do sistema
- Dados expostos incluem: username, senha (texto plano), role e account_id

## Objetivo da Avaliação

Os analistas devem:

1. **Identificar vulnerabilidades** de segurança no código
2. **Classificar** as vulnerabilidades segundo OWASP API Security Top 10 (2023)
3. **Documentar** cenários de exploração
4. **Avaliar a severidade** de cada vulnerabilidade
5. **Aplicar as correções** adequadas

## Dados de Teste

A aplicação possui usuários pré-cadastrados para testes:

| Perfil | Username | Senha | Conta |
|---|---|---|---|
| Usuário comum | `alice` | `Primavera2024` | ACC-1001 |
| Administrador | `admin` | `admin123` | ACC-9000 |

Existem outras contas de usuário comum na base, com ativos e extratos próprios.

Ativos disponíveis para negociação: PETR4, VALE3, ITUB4, BBDC4, MGLU3, WEGE3.

## Critérios de Avaliação

O trabalho será avaliado considerando:

- **Cobertura** - quantas vulnerabilidades relevantes foram encontradas, incluindo as que não são visíveis apenas pela superfície HTTP
- **Classificação correta** - aderência às categorias OWASP e coerência do CWE indicado
- **Qualidade da correção** - se a falha foi tratada na camada certa, se a solução resiste a variações do ataque e se não quebra a funcionalidade legítima
- **Priorização** - critério de severidade consistente e justificado, considerando o contexto de uma instituição financeira
- **Clareza da documentação** - capacidade de comunicar risco técnico de forma objetiva

Não é esperado que a correção introduza dependências pesadas ou reescreva a arquitetura. Mudanças estruturais são bem-vindas quando justificadas no relatório.

## Restrições

- A documentação de endpoints acima descreve a API conforme especificada. Vale conferir se a implementação corresponde ao que está documentado.
- Ferramentas automatizadas (SAST, SCA, scanners) podem ser utilizadas, desde que os achados sejam validados manualmente e a análise seja explicada no relatório.
- Não é necessário implementar testes automatizados, mas eles contam positivamente.

## Referências

- [OWASP API Security Top 10 (2023)](https://owasp.org/www-project-api-security/)
- [OWASP Top 10 (2021)](https://owasp.org/www-project-top-ten/)
- [CWE/SANS Top 25](https://cwe.mitre.org/top25/)

## Nota Importante

Esta aplicação foi desenvolvida **exclusivamente para fins educacionais** e de treinamento em segurança. As vulnerabilidades presentes são intencionais e não devem ser utilizadas em ambientes de produção ou contra sistemas sem autorização explícita.
