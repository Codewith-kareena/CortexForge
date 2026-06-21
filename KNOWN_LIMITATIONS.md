# Known Limitations (v1.0.0)

1. **Agent Sandbox Execution**: Agents currently execute code inside the backend container environment. For untrusted code execution, a secure WASM or gVisor sandbox should be deployed (slated for v2.0).
2. **WebSocket Scaling**: Very high concurrency (10,000+ active WS connections) may require deploying an external Redis Pub/Sub backplane. The current architecture uses in-memory broadcast lists.
3. **Database Migrations**: Alembic is initialized but `env.py` has not been strictly bound to all dynamic metadata models if you rapidly change the schema. Manual review of `alembic revision --autogenerate` is required.
