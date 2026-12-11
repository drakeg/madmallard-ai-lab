# Paperclip on macOS
## Verified environment (2026-12-11)
Apple Silicon Mac, 24 GB unified memory, Docker running. Official image ghcr.io/paperclipai/paperclip:latest. Application health returned status ok, authenticated/private, bootstrap pending, and missing recent database backup warning. Commit reported: 89c6e38ad182962d6deb99f58580b822131316f2.

## Reproduce the initial setup
Create a dedicated directory and generate secrets locally; never commit the resulting env file.
```sh
mkdir -p paperclip-local/data
cd paperclip-local
umask 077
printf 'BETTER_AUTH_SECRET=%s\nPAPERCLIP_TOOL_ACTION_SIGNING_SECRET=%s\n' "$(openssl rand -hex 32)" "$(openssl rand -hex 32)" > paperclip.env
```
Save the following as compose.yaml:
```yaml
services:
  paperclip:
    image: ghcr.io/paperclipai/paperclip:latest
    restart: unless-stopped
    stop_grace_period: 90s
    ports:
      - '127.0.0.1:3100:3100'
    env_file: paperclip.env
    environment:
      PAPERCLIP_PUBLIC_URL: http://localhost:3100
    volumes:
      - ./data:/paperclip
```
Run docker compose up -d, then curl http://localhost:3100/api/health.
This configuration was used for the initial installation; persistence across recreation has not yet been tested. Pin a verified image digest before production use. Complete owner bootstrap and test backup/restore before enabling agents. Do not expose the port publicly.
