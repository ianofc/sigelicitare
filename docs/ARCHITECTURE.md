# Arquitetura Técnica — sigelicitare

> **Versão:** `1.0.0` | **Stack Principal:** `Python`

## 1. Visão Topológica

```mermaid
flowchart TB
    USER["Usuário / Cliente / API"]
    subgraph CORE["sigelicitare (Python)"]
        backend["backend (12 arq.)"]
        frontend["frontend (1 arq.)"]
    end
    USER --> backend
    backend --> frontend
    subgraph INFRA["Dados, Mensageria & IA"]
        PG["PostgreSQL / pgvector"]
    end
    frontend -.-> PG
```

## 2. Responsabilidade dos Módulos

### `backend/`
- **Arquivos mapeados:** 12
- **Container próprio (Dockerfile):** Não
- **Propósito identificado:** Módulo `backend`

### `frontend/`
- **Arquivos mapeados:** 1
- **Container próprio (Dockerfile):** Não
- **Propósito identificado:** Frontend (React or Jinja2) can be placed here later.

## 3. Superfícies de Integração

- **Rotas HTTP mapeadas:** 0
- **Subcomandos CLI mapeados:** 0
- **Variáveis de ambiente detectadas:** 1

*Mantido pelo Agente CLIO (`Pantheon IO · penta-spec-cli`).*
