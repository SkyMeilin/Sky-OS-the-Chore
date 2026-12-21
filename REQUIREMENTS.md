# Build requirements

| Component | Baseline | Used for |
| --- | --- | --- |
| JDK | 17 | Kotlin and Gradle builds |
| Gradle | 8.14.3 via `gradlew.bat` | Android, desktop, and WebAssembly builds |
| Android SDK | API 36; minimum API 24 | Android target |
| Node.js/npm | Node.js 20 or newer | `node src/tools/node/check-project.mjs` |
| Python | 3.10 or newer | Optional repository utility |
| Git | Current stable release | Local version control |

Install a JDK 17 and Node.js LTS if they are not already available:

```powershell
winget install --id EclipseAdoptium.Temurin.17.JDK --exact
winget install --id OpenJS.NodeJS.LTS --exact
```

The Gradle wrapper downloads and selects the required Gradle version for this repository; a global Gradle installation is unnecessary. Confirm the local tools with `java -version`, `.\gradlew.bat --version`, `node --version`, and `npm --version`. If Android Studio is installed, select the JDK 17 installation in **Settings > Build Tools > Gradle > Gradle JDK**.

The Android manifest uses `src/androidMain/AndroidManifest.xml`. Device debugging and ADB remain separate from the app build and are not enabled by this scaffold.