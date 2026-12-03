"""Create the iOS build's Dart and native config from the same Firebase plist."""
import base64
import json
import os
import plistlib
from pathlib import Path
from urllib.parse import urlsplit


def required_env(name):
    value = os.environ.get(name)
    if not value:
        raise SystemExit(f"Configure {name} before building a release.")
    return value


def dart_string(value):
    return json.dumps(value).replace("$", r"\$")


encoded_plist = required_env("GOOGLE_SERVICE_INFO_PLIST_BASE64")
try:
    plist = base64.b64decode("".join(encoded_plist.split()), validate=True)
    firebase = plistlib.loads(plist)
except (ValueError, plistlib.InvalidFileException):
    raise SystemExit("GOOGLE_SERVICE_INFO_PLIST_BASE64 must contain a base64 Firebase plist.") from None

if not isinstance(firebase, dict) or firebase.get("BUNDLE_ID") != "com.levizitting.tipcalculator":
    raise SystemExit("The Firebase plist does not match the Tip Calculator bundle ID.")

required = {
    "apiKey": "API_KEY",
    "appId": "GOOGLE_APP_ID",
    "messagingSenderId": "GCM_SENDER_ID",
    "projectId": "PROJECT_ID",
    "iosBundleId": "BUNDLE_ID",
}
optional = {
    "storageBucket": "STORAGE_BUCKET",
    "databaseURL": "DATABASE_URL",
    "iosClientId": "CLIENT_ID",
}

for key in required.values():
    if not isinstance(firebase.get(key), str) or not firebase[key].strip():
        raise SystemExit(f"The Firebase plist is missing {key}.")

options = "".join(
    f"    {field}: {dart_string(firebase[key])},\n"
    for field, key in (required | optional).items()
    if isinstance(firebase.get(key), str) and firebase[key].strip()
)

dsn = required_env("SENTRY_DSN")
parsed_dsn = urlsplit(dsn)
if (
    parsed_dsn.scheme not in {"http", "https"}
    or not parsed_dsn.hostname
    or not parsed_dsn.username
    or not parsed_dsn.path.rsplit("/", 1)[-1].isdigit()
    or any(c.isspace() for c in dsn)
):
    raise SystemExit("SENTRY_DSN must include the Sentry public key and project ID.")

Path("ios/Runner/GoogleService-Info.plist").write_bytes(plist)
Path("lib/firebase_options.dart").write_text(
    "import 'package:firebase_core/firebase_core.dart' show FirebaseOptions;\n\n"
    "class DefaultFirebaseOptions {\n"
    "  static const currentPlatform = FirebaseOptions(\n"
    f"{options}"
    "  );\n"
    "}\n",
    encoding="utf-8",
)
Path("lib/env.dart").write_text(
    "class Env {\n"
    "  Env._();\n\n"
    f"  static const sentryDsn = {dart_string(dsn)};\n"
    "  static const enableErrorTracking = true;\n"
    "  static const enableAnalytics = true;\n"
    "}\n",
    encoding="utf-8",
)
# Xcode treats a literal double slash as a comment in an xcconfig file.
Path("ios/Runner/Config.xcconfig").write_text(
    f'SENTRY_DSN = {dsn.replace("//", "/$()/")}\n', encoding="utf-8"
)
