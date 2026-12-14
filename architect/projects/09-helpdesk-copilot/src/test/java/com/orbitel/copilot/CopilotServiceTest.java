package com.orbitel.copilot;

import static org.assertj.core.api.Assertions.assertThat;

import java.util.List;
import java.util.concurrent.atomic.AtomicReference;
import org.junit.jupiter.api.Test;
import org.springframework.ai.chat.client.ChatClient;
import org.springframework.ai.chat.messages.AssistantMessage;
import org.springframework.ai.chat.metadata.ChatResponseMetadata;
import org.springframework.ai.chat.metadata.DefaultUsage;
import org.springframework.ai.chat.model.ChatModel;
import org.springframework.ai.chat.model.ChatResponse;
import org.springframework.ai.chat.model.Generation;
import org.springframework.ai.chat.prompt.Prompt;

/** Tests the service with a fake model: fast, free and repeatable. */
class CopilotServiceTest {

    private final AtomicReference<Prompt> seen = new AtomicReference<>();

    private final ChatModel fakeModel = prompt -> {
        seen.set(prompt);
        return new ChatResponse(
                List.of(new Generation(new AssistantMessage("Restart the VPN client."))),
                ChatResponseMetadata.builder()
                        .model("fake-model")
                        .usage(new DefaultUsage(42, 7))
                        .build());
    };

    private final CopilotService service = new CopilotService(
            ChatClient.builder(fakeModel)
                    .defaultSystem("You are the Orbitel HelpDesk Copilot.")
                    .build());

    @Test
    void returnsAnswerAndTokenUsage() {
        AskResponse r = service.ask("My VPN keeps dropping");

        assertThat(r.answer()).isEqualTo("Restart the VPN client.");
        assertThat(r.model()).isEqualTo("fake-model");
        assertThat(r.promptTokens()).isEqualTo(42);
        assertThat(r.completionTokens()).isEqualTo(7);
    }

    @Test
    void sendsSystemPromptAndUserQuestion() {
        service.ask("My VPN keeps dropping");

        Prompt p = seen.get();
        assertThat(p.getSystemMessage().getText()).contains("HelpDesk Copilot");
        assertThat(p.getUserMessage().getText()).isEqualTo("My VPN keeps dropping");
    }
}
