# tip_calculator

A tip calculator app written in flutter

## Getting Started

- Install the [Flutter SDK](https://docs.flutter.dev/install) pinned in `.flutter-version` and run `flutter pub get --enforce-lockfile`.
- Use JDK 17 for Android builds. If Flutter picks a different JDK, run `flutter config --jdk-dir <path-to-jdk-17>`.
- Add `sentry.dsn=https://dsn-url` to `android/local.properties`
    - if `android/local.properties` doesn't exist open the `android` folder in Android Studio and sync Gradle
- Copy `ios/Runner/Config.xcconfig.example` to `ios/Runner/Config.xcconfig`. If setting a DSN there, write `https:/$()/…` so Xcode doesn't treat `//` as a comment.
- Copy `lib/env.dart.example` to `lib/env.dart` and populate variables.
- Generate `lib/firebase_options.dart` and the native Firebase config for the platforms you run.

For compile-only checks in a clean checkout, run `python3 .github/scripts/setup-ci-config.py`.
It creates the same placeholders as GitHub Actions and will not overwrite existing app configuration.
The placeholders aren't meant for running the app against Firebase.

## Releasing to TestFlight

Set up a GitHub Actions environment named `testflight`. Allow deployments
only from the `main` branch and require reviewer approval of the tagged app
source. Configure:

| Kind | Name | Value |
| --- | --- | --- |
| Secret | `TESTFLIGHT_API_PRIVATE_KEY_BASE64` | Base64-encoded App Store Connect team API key file. |
| Variable | `APP_STORE_CONNECT_KEY_ID` | ID of that team API key. |
| Variable | `APP_STORE_CONNECT_ISSUER_ID` | Issuer ID for the App Store Connect team. |
| Secret | `GOOGLE_SERVICE_INFO_PLIST_BASE64` | Base64-encoded production Firebase plist for `com.levizitting.tipcalculator`. |
| Secret | `SENTRY_DSN` | Production Sentry DSN. |

The team key must be allowed to cloud-sign and upload builds for Tip Calculator.
No distribution certificate or provisioning profile needs to be stored in GitHub.
The workflow generates `lib/firebase_options.dart` from the same Firebase plist
it bundles with the app.

1. Bump the version and build number in `pubspec.yaml` and land the change on `main`.
2. Publish a GitHub release at `ios/v<version>+<build>` on that commit, for example `ios/v1.0.10+11`. Tag a commit that contains this workflow, and don't move the tag after publishing. The release must allow assets to be attached after publication.
3. Approve the `testflight` deployment. The workflow builds the tagged source, verifies the signed IPA, attaches it to that release, and uploads it to TestFlight internal testing.

If the build failed before attaching the IPA, run **TestFlight** from `main` with the
published tag and its full commit SHA. If the IPA was attached, first check
whether App Store Connect accepted it. If not, upload the attached IPA rather
than rebuilding it.
