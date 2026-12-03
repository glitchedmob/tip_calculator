# tip_calculator

A tip calculator app written in flutter

## Getting Started

- Install the [Flutter SDK](https://docs.flutter.dev/install) pinned in `.flutter-version` and run `flutter pub get --enforce-lockfile`.
- Use JDK 17 for Android builds. If Flutter picks a different JDK, run `flutter config --jdk-dir <path-to-jdk-17>`.
- Add `sentry.dsn=https://dsn-url` to `android/local.properties`
    - if `android/local.properties` doesn't exist open the `android` folder in Android Studio and sync Gradle
- Create `ios/Runner/Config.xcconfig` and add `SENTRY_DSN = 'https://dsn-url'`
- Copy `lib/env.dart.example` to `lib/env.dart` and populate variables.
- Generate `lib/firebase_options.dart` and the native Firebase config for the platforms you run.

For compile-only checks in a clean checkout, run `python3 .github/scripts/setup-ci-config.py`.
It creates the same placeholders as GitHub Actions and will not overwrite existing app configuration.
The placeholders aren't meant for running the app against Firebase.
