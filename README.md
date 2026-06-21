# CortexForge v1.0.0

CortexForge is a production-grade, multi-tenant AI workspace and Autonomous Agent Platform. It provides secure, robust access to multiple AI providers (OpenAI, Anthropic, Gemini, Ollama) and orchestrates complex RAG workflows and autonomous agents.

## Features
- **Multi-Tenant RBAC**: Secure organizational data isolation.
- **AI Chat & Streaming**: Real-time websocket inference.
- **Autonomous Agents**: Long-running background execution engines capable of self-healing and tool integration.
- **RAG Architecture**: ChromaDB integration with chunking, overlap, and semantic search.
- **Enterprise Admin**: Full feature flag control, immutable audit logs, and Prometheus metrics.

## Quickstart
Please review `docs/deployment/docker-guide.md` to spin up the local Docker Compose stack.

```bash
cp .env.example .env
docker-compose up -d --build
```

## Architecture
- **Frontend**: Next.js 14, TailwindCSS, React Query
- **Backend**: FastAPI, SQLAlchemy, PostgreSQL
- **Caching**: Redis
- **Vector Store**: ChromaDB
- **Observability**: OpenTelemetry, Prometheus, Structlog

## Documentation
- [Security Model](docs/architecture/security-model.md)
- [Performance](docs/architecture/performance.md)
- [Deployment](docs/deployment/kubernetes-guide.md)

## License
MIT License. See `LICENSE` for details.
