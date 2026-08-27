# GitHub Actions CI/CD

## Sobre o projecto

Pipeline CI/CD completo com GitHub Actions que executa testes, faz build de imagem Docker e faz push para o GitHub Container Registry (GHCR). Demonstra o fluxo clássico:

```
Código → Testes → Docker Build → Deploy
```

## Tecnologias

- GitHub Actions
- Python / FastAPI
- Pytest
- Docker
- GitHub Container Registry (GHCR)

## Estrutura

```
github-actions-ci-cd/
├── .github/
│   └── workflows/
│       └── ci-cd.yml
├── app/
│   └── main.py
├── tests/
│   └── test_main.py
├── Dockerfile
├── requirements.txt
└── README.md
```

## Pipeline

| Job      | Trigger          | O que faz                                      |
|----------|------------------|------------------------------------------------|
| `test`   | push + PR        | Instala deps e corre pytest                    |
| `build`  | push (após test) | Build da imagem Docker + push para GHCR        |
| `deploy` | main/master      | Placeholder de deploy (pronto para estender)   |

## Como usar

1. Cria um repositório no GitHub e faz push deste código.
2. O workflow corre automaticamente em cada push/PR.
3. Para ver a imagem:

```bash
docker pull ghcr.io/<teu-user>/<nome-do-repo>:latest
```

Nota: o push para GHCR usa o `GITHUB_TOKEN` (já disponível). Garante que o repositório tem permissões de `packages: write` (já definidas no workflow).

## Correr localmente

```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
pytest tests/ -v
uvicorn app.main:app --reload
```

Build Docker local:

```bash
docker build -t ci-cd-demo .
docker run -p 8000:8000 ci-cd-demo
```

## O que aprendi

- Criação de workflows GitHub Actions
- Jobs, needs e condições (if)
- Integração de testes automatizados no pipeline
- Build e push de imagens Docker para GHCR
- Cache de dependências e de camadas Docker
- Estrutura de um pipeline CI/CD real

## Licença

MIT
