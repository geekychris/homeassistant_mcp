package com.homeassistant.mcp.config;

import jakarta.annotation.PostConstruct;
import lombok.Data;
import org.springframework.boot.context.properties.ConfigurationProperties;
import org.springframework.stereotype.Component;

@Data
@Component
@ConfigurationProperties(prefix = "homeassistant")
public class HomeAssistantProperties {
    private String baseUrl;
    private String accessToken;

    @PostConstruct
    void requireAccessToken() {
        if (accessToken == null || accessToken.isBlank()) {
            throw new IllegalStateException(
                    "Home Assistant access token is not configured: set the HOMEASSISTANT_ACCESS_TOKEN environment variable");
        }
    }
}
