const assert=require('node:assert/strict');
const fs=require('node:fs');
const path=require('node:path');
const root=path.resolve(__dirname,'..');
const s=fs.readFileSync(path.join(root,'EStaffingTimeCard/TimeCardView.swift'),'utf8');
const ui=fs.readFileSync(path.join(root,'EStaffingTimeCard/NativeScreens.swift'),'utf8');
const store=s.split('final class WorkplaceReminderStore:')[1].split('struct WorkplaceReminderIntent:')[0];
const route=s.split('private func openWorkplaceAttendance()')[1].split('@AppStorage("etc-duo-onboarding.completed")')[0];
for(const t of ['requestWhenInUseAuthorization()','manager.requestLocation()',
 'UNLocationNotificationTrigger(region: region, repeats: true)','region.notifyOnEntry = entering',
 'region.notifyOnExit = !entering','[.foreground]','出勤入力へ','退勤入力へ',
 'removePendingNotificationRequests(withIdentifiers: Self.ids)','coordinate.latitude',
 'coordinate.longitude','Calendar.current.isDateInToday(delivered)']) assert(store.includes(t),t);
for(const t of ['nativeSubmissionInFlight','!navigation.recoveryActive','nativeSaveState',
 'Calendar.current.isDateInToday(intent.delivered)','navigation.openCalendarDate(today)',
 'navigation.navigate("daily")']) assert(route.includes(t),t);
for(const source of [store,route]) {
 assert(!source.includes('nativeFormAction('),'No location-based editing');
 assert(!source.includes('nativeSubmit('),'No location-based submitting');
 assert(!source.includes('startUpdatingLocation('),'No continuous tracking');
 assert(!source.includes('requestAlwaysAuthorization('),'No always-on location permission');
}
for(const t of ['WorkplaceReminderSettings()','現在地を勤務先に登録','通知範囲',
 '到着時に出勤通知','出発時に退勤通知','位置情報通知を停止','勤務先を削除',
 'workplace-attendance-hint','store.save()']) assert(ui.includes(t),t);
assert(s.includes('WorkplaceReminderStore.shared.installNotificationDelegate()'));
assert(s.includes('.task(id: workplaceRouteKey)'));
console.log('v3.16 opt-in geofences, safe navigation and no automatic clock-in: PASS');
