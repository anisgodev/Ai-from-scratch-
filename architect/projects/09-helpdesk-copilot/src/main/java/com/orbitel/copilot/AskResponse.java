package com.orbitel.copilot;

/** What we send back: the answer plus facts an architect wants to log. */
public record AskResponse(
        String answer,
        String model,
        int promptTokens,
        int completionTokens) {
}
