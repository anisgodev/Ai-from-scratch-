package com.orbitel.copilot;

import org.springframework.ai.chat.client.ChatClient;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;
import org.springframework.core.io.Resource;

@Configuration
class AiConfig {

    // One ChatClient for the whole app. Spring AI gives us a Builder
    // that is already wired to the model chosen in application.yml.
    @Bean
    ChatClient chatClient(ChatClient.Builder builder,
                          @Value("classpath:prompts/system.st") Resource system) {
        return builder
                .defaultSystem(system)
                .build();
    }
}
