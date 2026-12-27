# NatEx Fuel - employee fuel allowance app

I built this for NatEx, the courier company I work for. Every employee used to track their daily vehicle distance on paper and hand the sheet in at the end of the month. Now they log their odometer reading at the start and end of the day in this app, it works out the distance and the fuel allowance for that day, and I can pull the whole month out as an Excel sheet.

It runs as a website and as an Android app. I made the Android app a thin wrapper around the website, so I can change the app without pushing a new APK to everyone's phone.

## Who uses it

- **Employees** (marketing team, collectors, delivery riders): log in with the employee ID and password the admin creates, then enter the start and end odometer reading each day. The odometer can be typed or read from a photo of the meter with the camera.
- **Admin** (me): I create each employee, see every employee's log, can correct an entry inside the edit window, and download the monthly Excel report.

## Features

- Daily odometer entry with a start reading and an end reading; the app stores the date and time of each.
- Odometer photo scan: the camera reads the number inside an aiming box, so nobody types five digits wrong. It runs on the device, so it works with no data.
- Edit window: an employee can fix their own entry only for a short window after saving; after that it is locked and only the admin can change it.
- Distance and allowance calculated per day, per employee, per month.
- GPS distance for the day, with an on/off card so an employee can turn tracking off when they do not want it.
- Admin Excel download of the month, ready to hand to accounts.
- Works offline once loaded (service worker caches the app), and syncs when the connection returns.

## How it is built

- Front end: a React + Vite single-page app, built and bundled into `web/app.js`, served with `web/index.html`, `web/style.css` and `web/manifest.json`. `web/sw.js` is the service worker, `web/splash3d.js` is the animated splash.
- Backend: Firebase. Firebase Authentication for logins, Firestore for data (region asia-south1), Firebase Hosting for the site. The Firebase web API key inside `app.js` is a public project identifier, not a secret; the security rules are what protect the data.
- Firestore rules: nothing is readable without a login, an employee can read and write only their own records, and nobody can make themselves admin.
- Android: the APK wraps the site, package `lk.natex.fuel`. It adds background GPS on top of the web app.

## Running it

- The site: `natex-employee-fuel-2026.web.app`.
- The web source in `web/` is byte-identical to what the live site serves.
- `tools/prep_deploy.sh` mirrors the live site into a folder and swaps in the file you changed; `tools/deploy.sh` deploys and then verifies every live file still answers. A Firebase deploy replaces the whole site, so never deploy a single file on its own.
- `tools/gps-toggle-patch.py` is the patch that adds the GPS on/off card to `app.js`.

## Status and known issues

- In daily use by the NatEx team.
- The version on the phones is v2.8. A newer build is waiting on a fresh signing key before it can go out as an update; the data is all server-side, so nothing is tied to one install.
- Sign-up is open at the Firebase project level, but a self-created account can read and write nothing until an admin creates its employee record.

## Repo layout

```
web/index.html          page shell
web/app.js              the whole app (built bundle)
web/style.css           styles
web/sw.js               service worker (offline)
web/manifest.json       installable app metadata
web/splash3d.js         animated splash
tools/prep_deploy.sh    mirror the live site, then swap in the changed file
tools/deploy.sh         deploy to Firebase Hosting and verify from outside
tools/gps-toggle-patch.py  patch that adds the GPS on/off card
```
