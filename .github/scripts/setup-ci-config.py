"""Create compile-only app configuration in a clean checkout."""
import json
import plistlib
import shutil
from pathlib import Path

bundle_id = "com.levizitting.tipcalculator"
android_config = {
    "project_info": {
        "project_number": "123456789012",
        "project_id": "tip-calculator-ci",
    },
    "client": [
        {
            "client_info": {
                "mobilesdk_app_id": "1:123456789012:android:0000000000000000000000",
                "android_client_info": {"package_name": bundle_id},
            },
            "api_key": [{"current_key": "AIzaSyAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA"}],
        }
    ],
    "configuration_version": "1",
}

files = {
    Path("android/app/google-services.json"): json.dumps(android_config).encode(),
    Path("ios/Runner/GoogleService-Info.plist"): plistlib.dumps(
        {"BUNDLE_ID": bundle_id, "PROJECT_ID": "tip-calculator-ci"}
    ),
}
examples = [
    Path("lib/env.dart"),
    Path("lib/firebase_options.dart"),
    Path("ios/Runner/Config.xcconfig"),
]

for path in [*files, *examples]:
    if path.exists():
        raise SystemExit(f"Refusing to overwrite {path}; run in a clean checkout.")

for path, content in files.items():
    path.write_bytes(content)
for path in examples:
    shutil.copyfile(f"{path}.example", path)
