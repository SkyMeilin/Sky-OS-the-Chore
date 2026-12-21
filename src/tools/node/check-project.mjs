import { access, readFile } from "node:fs/promises";

const requiredFiles = [
  "settings.gradle.kts",
  "composeApp/build.gradle.kts",
  "composeApp/src/commonMain/kotlin/org/skyos/app/App.kt",
  "composeApp/src/androidMain/AndroidManifest.xml",
];

const failures = [];

for (const file of requiredFiles) {
  try {
    await access(new URL(`../../../${file}`, import.meta.url));
  } catch {
    failures.push(`Missing required file: ${file}`);
  }
}

try {
  const manifestUrl = new URL("../../../skyos_manifest.json", import.meta.url);
  const manifest = JSON.parse(await readFile(manifestUrl, "utf8"));
  if (!Array.isArray(manifest.platforms) || manifest.platforms.length === 0) {
    failures.push("The project manifest must list at least one platform.");
  }
} catch (error) {
  failures.push(`Could not read skyos_manifest.json: ${error.message}`);
}

if (failures.length > 0) {
  console.error(failures.join("\n"));
  process.exitCode = 1;
} else {
  console.log("SkyOS project structure is valid.");
}
