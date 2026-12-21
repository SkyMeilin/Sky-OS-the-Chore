# Architecture status

## Department and capability registries

The agency's 15 organizational departments, supplied best practices, and MCP/CIP integration notes are defined in [`departments.yaml`](departments.yaml). Paid Media/PPC and Media Buying are separate departments. Development's strict free-user block is recorded as an access-policy requirement; runtime enforcement is not implemented by this registry.

SkyOS technical capability areas are listed separately in [`capability_domains.yaml`](capability_domains.yaml). They describe platform functions and do not increase the agency department count.

## First baseline

- `composeApp` contains the shared Compose UI and platform entry points.
- Android, JVM desktop, and Kotlin/Wasm web targets are configured in one Gradle module.
- The UI uses a compact one-column layout below 840 dp and a two-pane layout at wider sizes.
- Node/npm and Python utilities use only built-in/runtime standard-library features.

## Not implemented yet

- USB device discovery, ADB commands, or device control.
- MCP server/router transport or ChatGPT connection.
- Model discovery or communication with LM Studio/Ollama.
- iOS support.

These are intentionally left out until each integration's behavior, permissions, and existing local components can be verified.
