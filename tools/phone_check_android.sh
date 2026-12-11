#!/usr/bin/env bash
# Read-only Android check for the phone hack and stalkerware service.
#
# What it does: prints the phone model, the version, the apps the user
# installed, the device admins, the apps with accessibility, notification or
# usage access, the root state, and the logged-in accounts.
#
# What it does NOT do: it changes nothing, deletes nothing, installs nothing.
# Every command is a read. Safe to run on a client phone with permission.
#
# Use:
#   ./phone_check_android.sh              check the only connected phone
#   ./phone_check_android.sh -o my.log    also save the output to my.log
#
# Needs: adb (Android platform tools) and USB debugging turned on by the owner.
# If adb is missing, the script says so and stops.

set -u
OUT=""
while [ $# -gt 0 ]; do
  case "$1" in
    -o) OUT="$2"; shift 2 ;;
    -h|--help) sed -n '2,18p' "$0"; exit 0 ;;
    *) echo "Unknown option: $1"; exit 2 ;;
  esac
done

if ! command -v adb >/dev/null 2>&1; then
  echo "adb is not installed. Install Android platform tools first."
  echo "macOS: brew install android-platform-tools"
  echo "Linux: sudo apt install android-tools-adb"
  exit 1
fi

DEVICES=$(adb devices | awk 'NR>1 && $2=="device"' | wc -l | tr -d ' ')
if [ "$DEVICES" -eq 0 ]; then
  echo "No phone found. Connect the phone, unlock it, and turn on USB debugging."
  echo "Then accept the 'Allow USB debugging?' prompt on the phone."
  exit 1
fi
if [ "$DEVICES" -gt 1 ]; then
  echo "More than one phone is connected. Unplug the others and run again."
  exit 1
fi

say() { printf '\n===== %s =====\n' "$1"; }
run() { echo "\$ $*"; adb shell "$@" 2>&1; }

if [ -n "$OUT" ]; then
  exec > >(tee "$OUT") 2>&1
  echo "Saving this report to $OUT"
fi

echo "Read-only Android check. Nothing is changed on this phone."
echo "Date: $(date '+%Y-%m-%d %H:%M %Z')"

say "1. Device"
adb shell getprop ro.product.manufacturer 2>&1
adb shell getprop ro.product.model 2>&1
run getprop ro.build.version.release
run getprop ro.build.version.security_patch

say "2. Root state"
run getprop ro.boot.verifiedbootstate
run getprop ro.debuggable
echo "\$ which su"
adb shell 'command -v su || echo "no su binary found"' 2>&1
echo "\$ Magisk or SuperSU package"
adb shell 'pm list packages | grep -Ei "magisk|supersu|kingroot|superuser" || echo "none found"' 2>&1

say "3. Apps the user installed (not system apps)"
run pm list packages -3

say "4. Device admin apps (can lock, wipe, or watch the phone)"
echo "\$ dumpsys device_policy | admin lines"
adb shell 'dumpsys device_policy | grep -Ei "admin|component" | head -n 40' 2>&1

say "5. Accessibility services (can read the screen)"
run settings get secure enabled_accessibility_services
run settings get secure accessibility_enabled

say "6. Notification access (can read every notification)"
run settings get secure enabled_notification_listeners

say "7. Usage access (can see which apps are used)"
adb shell 'appops query-op GET_USAGE_STATS allow 2>/dev/null | head -n 40 || echo "not readable on this version"' 2>&1

say "8. Install sources and unknown apps"
adb shell 'settings get global install_non_market_apps' 2>&1
adb shell 'settings get secure install_non_market_apps' 2>&1

say "9. Accounts signed in"
adb shell 'dumpsys account | grep -Ei "Account \{" | head -n 40' 2>&1

say "10. Profiles and work setup"
adb shell 'pm list users' 2>&1
adb shell 'dumpsys device_policy | grep -Ei "profile owner|device owner" || echo "no owner set"' 2>&1

say "11. Screen lock and encryption"
adb shell 'dumpsys trust | grep -Ei "DeviceLocked|StrongAuth" | head -n 10' 2>&1

say "12. Recent suspicious packages (name match)"
adb shell 'pm list packages | grep -Ei "spy|track|monitor|watch|stealth|hidden|capture|keylog|mspy|flexi|cerberus|cocospy|hoverwatch|kidsguard|thetruthspy|eyezy|umobix|couples" || echo "none by name"' 2>&1

say "Done"
echo "Name matches are a lead, not proof. Open each app and check the install date"
echo "and the permissions before you write the report."
echo "Turn off USB debugging on the phone when you are done."
