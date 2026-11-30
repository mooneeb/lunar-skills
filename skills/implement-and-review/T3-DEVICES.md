# Run scenarios on a T3 Code device

A **device scenario** is a scenario that an iOS Simulator or an Android Emulator can run. With the T3 Code device tools, you run it instead of the user.

1. Call `device_list`. If it reports that agent device access is off, stop. Tell the user to turn on **Settings → Integrations → Devices → Agent device access** and start a new session, because the setting applies only to new sessions.
2. Pick each platform that the app targets. Do not run a scenario on a platform that the app does not target.
3. If a `HITL` scenario needs physical hardware, such as signing on a real device, leave it `NEEDS_HITL`. Name the device.
4. If a target platform is unavailable, mark each `automated` scenario `FAIL` and each `HITL` scenario `NEEDS_HITL`. Write the reason from `device_list`.
5. Build the app. Install it on the device.
6. Give each QA sub-agent the `hostId` and the `id` of the device. Tell it to call `device_open`, and to follow the T3 Code device rules in its system prompt.
7. Tell each QA sub-agent to compare the screen with each `Then` and `And` line.
8. If a device scenario fails before `code-review`, follow the fix limit in the QA phase of `SKILL.md`.
9. In the Test column of the results table, write `device: <device name>`.

**Done when:** each device scenario has `PASS` or `FAIL`, and each other `HITL` scenario has `NEEDS_HITL` and the device that it needs.
