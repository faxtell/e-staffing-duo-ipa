#!/usr/bin/env python3
"""Install the notification delegate at launch and declare location permission."""
import pathlib, re, plistlib
root = pathlib.Path(__file__).resolve().parents[1] / "source"
app = root / "EStaffingTimeCard"
candidates = []
for file in app.rglob("*.swift"):
    text = file.read_text()
    if "@main" in text and re.search(r"\bstruct\s+\w+\s*:\s*App\s*\{", text):
        candidates.append((file, text))
assert len(candidates) == 1, "Expected one SwiftUI App entry point"
file, text = candidates[0]
assert "@UIApplicationDelegateAdaptor" not in text, "Existing app delegate requires integration"
text, count = re.subn(r"(\bstruct\s+\w+\s*:\s*App\s*\{)", r"\1\n    @UIApplicationDelegateAdaptor(WorkplaceNotificationAppDelegate.self) private var workplaceNotificationDelegate", text, count=1)
assert count == 1
file.write_text(text)
purpose = "勤務先の到着・出発に合わせて勤怠入力のリマインダーを通知するため、勤務先の位置を登録します。"
key = "NSLocationWhenInUseUsageDescription"
for file in app.rglob("Info.plist"):
    with file.open("rb") as stream:
        data = plistlib.load(stream)
    data[key] = purpose
    with file.open("wb") as stream:
        plistlib.dump(data, stream, sort_keys=False)
pbx = root / "EStaffingTimeCard.xcodeproj" / "project.pbxproj"
text = pbx.read_text()
# Cover generated Info.plist and explicit plist builds.
if "INFOPLIST_KEY_" + key not in text:
    pattern = r"(?m)^([ \t]*)(?=INFOPLIST_KEY_NSFaceIDUsageDescription\s*=)"
    text, count = re.subn(pattern, lambda m: m[1] + 'INFOPLIST_KEY_' + key + ' = "' + purpose + '";\n' + m[1], text)
    if not count:
        pattern = r"(?m)^([ \t]*)(?=PRODUCT_BUNDLE_IDENTIFIER\s*=)"
        text, count = re.subn(pattern, lambda m: m[1] + 'INFOPLIST_KEY_' + key + ' = "' + purpose + '";\n' + m[1], text)
    assert count, "Missing target build settings"
    pbx.write_text(text)
print("Workplace notification app delegate and location permission installed")
