package com.orbitel.copilot;

import jakarta.validation.Valid;
import org.springframework.http.MediaType;
import org.springframework.web.bind.annotation.*;
import reactor.core.publisher.Flux;

@RestController
@RequestMapping("/api")
class CopilotController {

    private final CopilotService copilot;

    CopilotController(CopilotService copilot) {
        this.copilot = copilot;
    }

    @PostMapping("/ask")
    AskResponse ask(@Valid @RequestBody AskRequest request) {
        return copilot.ask(request.question());
    }

    @PostMapping(value = "/ask/stream",
                 produces = MediaType.TEXT_EVENT_STREAM_VALUE)
    Flux<String> stream(@Valid @RequestBody AskRequest request) {
        return copilot.stream(request.question());
    }
}
