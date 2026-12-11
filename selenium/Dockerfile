FROM debian:bookworm-slim

ENV CHROME_BIN=/usr/bin/chromium \
    CHROMEDRIVER=/usr/bin/chromedriver

RUN apt-get update \
    && apt-get install -y --no-install-recommends ca-certificates chromium chromium-driver openjdk-17-jdk-headless \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /workspace/selenium-java
COPY selenium/gradlew selenium/build.gradle selenium/settings.gradle ./
COPY selenium/gradle ./gradle
RUN ./gradlew --no-daemon --version
COPY selenium/src ./src

CMD ["./gradlew", "--no-daemon", "test", "allureReport"]
