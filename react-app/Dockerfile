
# ================= STAGE 1: BUILDER =================

FROM node:24-alpine AS builder

WORKDIR /build

# Copy package files first
COPY package.json package-lock.json ./

# Install exact dependencies
RUN npm ci

# Copy React application source
COPY . .

# Generate production build
RUN npm run build

# ================= STAGE 2: RUNTIME =================

FROM nginxinc/nginx-unprivileged:stable-alpine AS runtime

# Copy Nginx configuration
COPY nginx.conf /etc/nginx/conf.d/default.conf

# Copy only React production files
COPY --from=builder --chown=101:101 /build/dist/ /usr/share/nginx/html/

# Run Nginx as non-root
USER 101:101

# Nginx application port
EXPOSE 8080

# Graceful shutdown
STOPSIGNAL SIGQUIT

# Start Nginx in foreground
CMD ["nginx", "-g", "daemon off;"]