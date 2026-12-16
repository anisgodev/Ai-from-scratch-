package com.orbitel.copilot;

import org.springframework.ai.chat.client.ChatClient;
import org.springframework.ai.chat.metadata.ChatResponseMetadata;
import org.springframework.ai.chat.metadata.Usage;
import org.springframework.ai.chat.model.ChatResponse;
import org.springframework.stereotype.Service;
import reactor.core.publisher.Flux;

@Service
public class CopilotService {

    private final ChatClient chat;

    public CopilotService(ChatClient chat) {
        this.chat = chat;
    }

    /** Blocking call: wait for the whole answer. */
    public AskResponse ask(String question) {
        ChatResponse response = chat.prompt()
                .user(question)
                .call()
                .chatResponse();

        ChatResponseMetadata meta = response.getMetadata();
        Usage usage = meta.getUsage();
        return new AskResponse(
                response.getResult().getOutput().getText(),
                meta.getModel(),
                orZero(usage.getPromptTokens()),
                orZero(usage.getCompletionTokens()));
    }

    /** Streaming call: send the answer piece by piece. */
    public Flux<String> stream(String question) {
        return chat.prompt()
                .user(question)
                .stream()
                .content();
    }

    private static int orZero(Integer n) {
        return n == null ? 0 : n;
    }
}
