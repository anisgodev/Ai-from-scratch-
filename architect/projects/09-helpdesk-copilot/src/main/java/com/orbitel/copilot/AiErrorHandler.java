package com.orbitel.copilot;

import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.http.HttpStatus;
import org.springframework.http.ProblemDetail;
import org.springframework.web.bind.annotation.ExceptionHandler;
import org.springframework.web.bind.annotation.RestControllerAdvice;
import org.springframework.web.client.ResourceAccessException;

/** The model is a remote dependency: when it fails, say so clearly. */
@RestControllerAdvice
class AiErrorHandler {

    private static final Logger log = LoggerFactory.getLogger(AiErrorHandler.class);

    @ExceptionHandler(ResourceAccessException.class)
    ProblemDetail modelUnreachable(ResourceAccessException e) {
        log.warn("Model provider unreachable: {}", e.getMessage());
        ProblemDetail p = ProblemDetail.forStatus(HttpStatus.SERVICE_UNAVAILABLE);
        p.setTitle("AI model unavailable");
        p.setDetail("The assistant cannot reach its model. Try again later.");
        return p;
    }
}
