# HelpDesk Copilot v1 (Part 2, Module 9)

A minimal Spring AI service: `POST /api/ask` returns an answer with token usage, `POST /api/ask/stream` streams it.

- Java 21, Spring Boot 4.2.0, Spring AI 2.1.0, Ollama (`llama3.2`) as the default model.
- `mvn test` runs unit tests against a fake `ChatModel`; no model is needed.
- To run against a real model: install Ollama, then `mvn spring-boot:run`, and
  `curl -X POST localhost:8080/api/ask -H 'Content-Type: application/json' -d '{"question":"My VPN keeps dropping"}'`.
