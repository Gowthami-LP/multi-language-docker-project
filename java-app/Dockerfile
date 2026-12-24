
# ================= STAGE 1: BUILDER =================

ARG JAVA_BUILD_IMAGE=maven:3.9-eclipse-temurin-21
ARG JAVA_RUNTIME_IMAGE=eclipse-temurin:21-jre

FROM ${JAVA_BUILD_IMAGE} AS builder

WORKDIR /build

# Copy Maven configuration first
COPY pom.xml .

# Download dependencies
RUN mvn -B dependency:go-offline

# Copy Java source code
COPY src/ ./src/

# Compile and package application
RUN mvn -B package

# ================= STAGE 2: RUNTIME =================

FROM ${JAVA_RUNTIME_IMAGE} AS runtime

# Runtime configuration
ENV JAVA_TOOL_OPTIONS="-XX:+UseContainerSupport -XX:MaxRAMPercentage=75.0" \
    HOME=/tmp

WORKDIR /app

# Create restricted system user
RUN groupadd --system --gid 10001 appgroup && \
    useradd --system --uid 10001 \
    --gid 10001 \
    --no-create-home \
    --shell /usr/sbin/nologin appuser

# Copy only the compiled JAR
COPY --from=builder --chown=root:root /build/target/*.jar /app/app.jar

# Make application read-only
RUN chmod 0444 /app/app.jar

# Run as non-root
USER 10001:10001

# Application port
EXPOSE 8081

# Graceful shutdown
STOPSIGNAL SIGTERM

# Start Java application
ENTRYPOINT ["java", "-jar", "/app/app.jar"]
