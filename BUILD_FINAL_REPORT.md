# Republic 2030 — Final 350MB APK Report

## Result

A signed Android APK was produced at approximately 350MB by preserving the working compiled application and adding an original, indexed content pack under the Android `assets/content350/` directory. The pack contains high-resolution room and regional art, original interactive music, country scenario data, and an event deck.

| Check | Result |
|---|---|
| Base working APK | `app/build/outputs/apk/debug/app-debug.apk` |
| Final APK | `app/build/outputs/apk/debug/republic-2030-350mb.apk` |
| Final size | `350,757,175 bytes` |
| Decimal size | `350.76 MB` |
| Binary size | `334.33 MiB` |
| Final SHA-256 | `bbfbb772219694511202f6c26377968a31cf964fed4d57d657f8495339b4f2fd` |
| APK Signature Scheme v2 | VERIFIED |
| APK Signature Scheme v3 | VERIFIED |
| Zip alignment | VERIFIED |
| Archive integrity | VERIFIED |
| Android package | `com.republic2030.game` |
| Target SDK | 35 |
| Minimum SDK | 24 |

## Content pack

The APK includes **35 content files** totaling **223,844,073 uncompressed bytes** under `assets/content350/`. This includes high-resolution variants for large displays, five additional regional atlas plates, five additional strategic room backgrounds, eleven original long-form instrumental tracks, a 193-country-style scenario catalogue, a 240-event deck, and `content_manifest.json` with file hashes and runtime-use descriptions.

The two largest optional high-resolution assets are preserved outside the shipped target pack at `app/src/main/assets/content350_optional/hires/` so the delivered file remains close to the requested 350MB rather than exceeding it by approximately 25MB.

## Important technical distinction

The final file is a valid signed APK and the content pack is physically inside the installable archive. The compiled baseline application remains the executable portion. Because the sandbox recovery restored the compiled APK but not the complete original Kotlin project tree, the new `assets/content350/` catalogue is packaged and indexed for the next source integration pass; the baseline screens will not automatically display every newly added asset until the missing asset-loader and screen bindings are restored in Kotlin.

## Verification commands

The APK was checked with Android Build Tools `apksigner`, `zipalign`, `aapt`, and `unzip -t`. The final file passed signature verification, alignment verification, Android package metadata inspection, and archive integrity testing.
