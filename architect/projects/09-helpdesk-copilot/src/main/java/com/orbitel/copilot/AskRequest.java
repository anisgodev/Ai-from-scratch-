package com.orbitel.copilot;

import jakarta.validation.constraints.NotBlank;
import jakarta.validation.constraints.Size;

/** What the caller sends: one employee question. */
public record AskRequest(
        @NotBlank @Size(max = 2000) String question) {
}
