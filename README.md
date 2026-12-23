# DEEP DEBT

A night-fishing survival game set on Blackwater Lake.

## Builds
- Windows: NSIS installer and portable `.exe`.
- Android: landscape, immersive APK with touch controls.

The web game is prepared into `www/` during CI. Its Three.js r160 runtime is bundled locally so the game does not need a CDN.

## Local preparation
1. Install Node.js 20+ and Python 3.
2. Run `npm install`.
3. Run `npm run prepare:game`.
4. For Windows, run `npm run build:windows`.
5. For Android, run `npx cap add android`, `npx cap sync android`, and build with Gradle/JDK 17.

The original HTML source is stored compressed at `source/deep_debt.html.xz`.
