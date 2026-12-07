# ValioKey Privacy Policy

Effective December 7, 2026.

## Who we are

ValioKey is a password manager for iPhone, with a companion extension for Chrome. ValioKey Authenticator is a second iPhone app that keeps your one-time sign-in codes; this policy covers it too (see "ValioKey Authenticator" below).

ValioKey is run by Tran Le, an individual developer, 13126 Careywood Dr, Sugar Land, TX 77478, USA ("we", "us"). You can reach us at [support@valioguard.com](mailto:support@valioguard.com).

## The short version

- Your logins are encrypted on your device before they are sent. We cannot read them.
- We never receive your master password or your recovery key.
- We do see your email address, details about your devices, the internet (IP) address your devices connect from, and the size and timing of your items.
- There is no analytics, advertising or tracking code in the iPhone apps or the Chrome extension.
- We do not sell your data.
- ValioKey has not had an independent security review.

## What we cannot see

- **Your master password.** It stays on your device. Your device sends us a value made from it so you can sign in.
- **Your recovery key.** The same applies.
- **Your logins.** Names, usernames, passwords, notes and websites are encrypted on your device with a key we do not have.
- **Your account key.** The key that locks your vault is stored only in encrypted form, wrapped by your master password and your recovery key.
- **Your device names.** They are encrypted on your device before we store them.

Because we cannot read your vault, we cannot reset your master password or recover your vault for you. If you lose both your master password and your recovery key, your vault cannot be recovered.

### How sign-in works

Your master password never leaves your device. To sign in, your device sends a value made from it. That value is the same each time, so someone who copies it (for example from the server or a network proxy) could send it again, though a new device still needs the code we email you. We plan to replace this with a method that has no reusable value after launch. Your devices also check the sign-in settings the server offers against the ones they last trusted, and warn you before sending anything if they differ. The first sign-in on a new device has nothing to compare with, so it trusts the server. Signing out of the iPhone app keeps two small items that contain no secret: the sign-in settings it last trusted, and the settings for a password change or account recovery still in progress. Deleting your account removes them. On Chrome, signing out removes them, so the next sign-in there trusts the server like a new device.

### Limits you should know about

- Changing your master password or using your recovery key does not replace the key that encrypts your vault.
- A server that has been taken over could show your devices an older but complete copy of your vault, and your devices would not notice.
- Nothing here protects you if malware controls your phone or computer.
- ValioKey has not had an independent security review. Its owner reviews and tests it.

## What we collect and keep

### On our server

| What | Details |
|---|---|
| Account | Your email address, an optional display name, when the account was created, and whether a deletion is scheduled. |
| Sign-in checks and keys | Values that let the server check your sign-in without knowing your master password, your encryption settings, public keys, and encrypted copies of your keys. |
| Devices | For each signed-in device: its type (iPhone or Chrome), app version, a public key, an encrypted device name, when it signed in, when it was last seen, and the IP address it last connected from. |
| Your vault | Your encrypted logins, earlier encrypted versions of them, and the information needed to sync them: their number, their sizes and their timestamps. We can see that information even though we cannot read the logins. |
| Security events | A record of events such as new-device sign-ins, password changes, recoveries and deletion requests. Each has a time, the device, its type, its app version and an IP address. |
| Email records | Emails waiting to be sent, and one-time sign-in codes (kept only as a scrambled value, not readable). |
| Abuse protection | Short-lived counters that slow down repeated sign-in attempts. They hold a scrambled value of your IP address, not the address itself. |
| Server logs | Technical records of each request: route, result, timing and short random tags. They do not contain your email address, IP address, passwords or request contents. |

### On your device

- **iPhone.** An encrypted copy of your vault, your settings, and keys kept in the iPhone Keychain. If you turn on Face ID, iOS handles it. The app only receives a yes or no. We never receive your face data.
- **Chrome.** An encrypted copy of your vault and sync state, and your settings (see "ValioKey for Chrome" below).
- **Importing logins.** If you import a file from another password app, the app reads it on your device. It does not upload the file or keep a copy. The imported logins are encrypted like any other login. The file holds your passwords in plain text, so delete it yourself afterwards.
- **Clipboard.** When you copy a password, the app clears it after the time you choose, if the clipboard still holds it. Other apps or devices on the same Apple Account may copy it first.

## ValioKey for Chrome

What the extension does on your computer:

- It keeps an encrypted copy of your vault and its sync state in this browser, and its settings: auto-lock time, clipboard-clearing time, appearance, and your filling preferences (the login-field menu, the save and update offers, and the sites you chose never to save for).
- While your vault is unlocked, it holds the unlock state in Chrome's session storage, which is cleared when the vault locks or the browser closes. It locks when you choose (when the popup closes, after 1, 5 or 15 minutes, after 1, 4 or 8 hours, or when Chrome closes). Closing Chrome normally locks it, but if Chrome is reopened almost at once the vault can stay unlocked; to be sure, press Lock in Settings before you step away.
- It reads the address of the tab you are on, and of that tab's frames, only on your computer, to show the logins for that site and to fill the one you choose. It does not keep a history of the sites you visit and does not send them anywhere.
- When you press Fill, it puts the login you chose into the login fields of the page you are on. A web page can read what is in its own fields once they are filled; no password manager can prevent this.
- If you turn on the login-field menu and allow site access, a small script looks for login fields on the websites you visit and shows the ValioKey button in them. The menu that opens from it is drawn by the extension, not the page, and shows only the titles and usernames of your logins for that site.
- On those same sites, when you sign in, the script hands the username and password you typed to the extension so it can offer to save a new login or update a changed password. They stay in the extension's memory for at most 5 minutes and are written to your vault (encrypted) only if you press Save or Update. You can turn either offer off, or block a site, in Settings.
- The Security tab checks your passwords for weakness and reuse inside the extension. The results are not stored and not sent.
- When you copy a password, the extension keeps a one-way fingerprint of it and clears the clipboard after the time you set, only if the clipboard still holds that password. It never reads the clipboard at any other time. Clipboard contents can reach your other devices through the system's clipboard sync, which ValioKey does not control. A copied password is cleared only while Chrome is running.
- It has no analytics, no advertising and no third-party tracking code, and it loads no code from the internet.

Permissions: the extension asks Chrome for these, each only for the purpose shown: storage (settings and your encrypted local data), alarms (timed locking, sync and clipboard clearing), activeTab (the tab you clicked the toolbar button on), scripting (putting the chosen login into the page, and the optional login-field menu), offscreen, clipboardRead and clipboardWrite (copying a password and clearing it safely), webNavigation (choosing the right frame to fill, and showing the save offer on the next page), and access to the ValioKey server. Access to all websites is optional, is requested only if you turn on the login-field menu, and can be turned off at any time in Settings or in Chrome.

Signing out in the extension removes the account's data from this browser. Removing the extension removes the extension's local data from your browser. The extension cannot create or delete an account; use the iPhone app.

## What we use it for

We use your data only to run ValioKey: to sign you in, sync your encrypted vault, send the emails you need, protect accounts from abuse and attacks, and answer your support questions.

We do not use it for advertising. We do not sell it. We do not share it, except with the services that run ValioKey (below), or where the law requires us to.

## Who handles your data

- **Amazon Web Services (AWS)** hosts our server, database and encrypted backups in the United States (us-east-1).
- **Amazon Simple Email Service (SES)**, part of AWS, sends our emails: verification and sign-in codes, recovery, password and recovery-key changes, new-device notices, attempts to register your address, and account deletion.
- **Microsoft 365** receives the email you send to our support address. If you write to us, we receive your address, your message and any attachments.
- **GitHub Pages** hosts this website. GitHub handles website connection information under its [Privacy Statement](https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement).
- **Apple** provides the App Store and iOS. **Google** provides the Chrome Web Store and Chrome. They handle your data under their own policies. Chrome may send Google information about the extension under Google's privacy policy; we do not control that.

We use no analytics service, advertising network or crash-reporting service in the iPhone apps or the Chrome extension.

**Where your data is processed.** Your data is stored and processed in the United States. If you use ValioKey from another country, including the European Economic Area, the United Kingdom or Switzerland, your data is transferred to the United States. Where the law requires it, these transfers rely on the safeguards in our providers' data processing terms, such as the European Commission's Standard Contractual Clauses.

## How long we keep it

| Data | How long |
|---|---|
| Your account, encrypted vault and device list | While your account exists |
| Earlier encrypted versions of a login | Up to 20 per login, for 30 days after they were replaced |
| Notes that a login was deleted (so your other devices learn about it) | 180 days |
| Authenticator codes, if you sync | While your account exists, until you delete them from the server (see "ValioKey Authenticator") |
| Removed or signed-out devices | Deleted 30 days later |
| IP address stored for a device | Erased after 30 days without activity |
| Security events | 365 days |
| IP address on a security event | Erased after 30 days |
| Records of emails we sent | 7 days after they finish; recipient and content are erased when the email is handled |
| Sign-in codes | Valid for 10 minutes |
| Marker that an account was deleted | 365 days (see below) |
| Support emails | As long as needed to answer you and keep a record of the conversation |
| Backups | Normally up to about 36 days, at most about 66 days (see "Backups") |

## Deleting your account

1. In the iPhone app, open Settings, then Account, then Delete account.
2. Enter your master password. We email a 6-digit code to confirm.
3. Enter the code on the same iPhone and choose "Delete my account".
4. You are signed out of every device. We wait 7 days before anything is removed. If you change your mind, sign in again within those 7 days to cancel.
5. After 7 days, the next scheduled clean-up removes your account, your encrypted vault, your devices and your security history. Large accounts are removed in batches, so it can take more than one run.
6. We send you one email saying the account was deleted.

The ValioKey Authenticator app has the same button (Settings, Account and sync, Delete ValioKey account). The Chrome extension cannot delete an account.

**By email.** If you cannot use the app, write to [support@valioguard.com](mailto:support@valioguard.com) from the email address on your account. We reply to that address to confirm the request, and act only once you confirm. The same 7-day wait then applies. We do not accept deletion requests from any other address.

**What we keep after deletion.**

- A small record that an account was deleted. It holds scrambled fingerprints (keyed hashes) of the email address and the account ID, plus the request and deletion times. It holds no readable email address and no vault data. We keep it for 365 days to stop abuse.
- The account ID and the deletion time, written as one line to a purge list kept outside the database. We need it so a deleted account is not brought back when we restore a backup. It holds the account ID, not your email address, and is kept for as long as the service runs.

## Backups

We back up the database to private, encrypted cloud storage so we can restore the service after a failure. Backups are used only for that. We do not read them.

- The database can be restored to any moment in the last 35 days.
- The server's disk is also snapshotted daily, and the last 14 snapshots are kept.
- When a backup expires, the stored files are kept for a further 30 days in versioned storage, in case someone deletes or overwrites backups by mistake or on purpose.

**What this means after you delete something.** Deleted data is not erased from backups at once. It leaves the database backups within about 36 days. Disk snapshots expire within 14 days. A removed backup file can stay recoverable for up to 30 days more, so in the worst case deleted data can survive in backups for about 66 days. Everything in your vault is encrypted in the backups too.

**If we restore from a backup,** a deleted account must not come back. We run a step that deletes again every account on the purge list. After a restore, all devices are signed out and must download their data again. Two honest limits:

- The purge list is copied off the server right after each clean-up run and every hour. If an account is deleted and the server's disk and its local copies are both lost within about a minute of that, a restore could bring that account back until it is deleted again.
- The purge list covers whole accounts only. A single login you deleted after a backup was taken can reappear after a restore.

## ValioKey Authenticator

ValioKey Authenticator is a separate iPhone app that keeps the one-time codes (TOTP, counter and Steam codes) for your accounts elsewhere. Everything above about the ValioKey account, backups and deletion applies to it too, once you sign in.

**By default the Authenticator is local only.** Without an account it sends nothing to us: no codes, no email address, no device record, no analytics. Your codes are encrypted on your iPhone under a key that stays in the iPhone Keychain, and the app has no network traffic until you choose "Sign in with ValioKey", offered on the Welcome screen or in Settings.

**If you turn on sync** (sign in with your ValioKey account inside the Authenticator), we receive and keep:

| What | Details |
|---|---|
| Your account | The email address and account ID of your ValioKey account (the same account the ValioKey password app uses; there is no separate Authenticator account). |
| This device | A device record like the password app's: a public key, an encrypted device name if one is set, when it signed in and was last seen, the IP address it last connected from, the app version, and which app it is (so your device list says "ValioKey Authenticator"). |
| Your codes | Each code as an encrypted record the server cannot open. We can see how many codes there are, their size, a random ID for each and the time of each change. We cannot see the issuer, account name, secret, notes or tags. |
| Your codebook keys | The wrapped copies of the key that locks your codes: always the one under your Authenticator recovery key, and either one under your ValioKey account key or, if you set a separate passcode, one under that passcode (with its Argon2id settings). We cannot open any of them. If you use a passcode, make it long: a copy of the passcode wrap lets someone guess it offline, so the app asks for at least 10 characters when it is stored with us. |
| Deletion notes | Deleting a code leaves a small note so your other phones learn about it. |
| Security events and logs | The same as for the password app, including "codes deleted from the server". Server logs carry no codes, names or request contents. |

We never receive your Authenticator recovery key, your Authenticator passcode, your master password or the key that locks your codes.

**What stays on your iPhone only.** The encrypted codes, the key in the Keychain, your settings, safety copies the app makes before a big change, and (if you switch it on) a small file of code names for the widget. That file holds names only, never a code or a secret. It is readable once the phone has been unlocked after a restart, so the Lock Screen widget can show names while the phone is locked; the Lock Screen hides them, and the file is left out of device backups. It is off until you turn on the widget names setting.

**Backups and exports you make.** An encrypted backup file (`.vkauthbackup`) opens only with your Authenticator recovery key; it never goes to our server. A plain export lists every secret unencrypted: the app asks you to confirm it is you first, warns you, and deletes its temporary copy, but where you save the file is up to you. "Move this code" shows a secret as a QR code on screen for a moment.

**Copying.** When you copy a code the app clears the clipboard after the time you choose if it still holds that code, and keeps the copy on this iPhone only (no Universal Clipboard).

**How long we keep it.** While your account exists, with these differences:

- Deleted codes: the encrypted deletion note is removed after 180 days. A bare record stays (the code's random ID, its revision number, the time of its last change and which of your devices made it) so an old phone cannot bring the code back, until you delete the codes or your account.
- **Delete codes from the server** (Settings, Account and sync) removes your whole codebook, its keys and every code record at once. The codes on your iPhone stay. It leaves a security event. Our backups expire as described under "Backups".
- **Sign out** keeps every code on your iPhone and removes the sign-in from that phone.
- **Deleting your ValioKey account** removes the codebook and code records with the rest of the account.
- Limits per account: up to 5,000 live codes and 10,000 records including deletion notes.

**Limits you should know about.**

- One-time codes do not protect you from a live phishing site that relays a code within its 30 seconds.
- If you sign in without a separate passcode, anyone who gets your ValioKey account key (your master password plus a signed-in device, or your ValioKey recovery key plus access to your email) can also open your codes. A separate passcode, set before your first sync, keeps them apart.
- If you lose your phone, you need your Authenticator recovery key with a backup file, your passcode (if sync is on) or your ValioKey sign-in to get your codes back. We cannot recover them.

## Children

ValioKey is not for anyone under 16. We do not knowingly collect data from anyone under 16. If you think someone under 16 has an account, write to [support@valioguard.com](mailto:support@valioguard.com) and we will delete it.

## Your choices and rights

In the app you can see your account details, change your master password, view and replace your recovery key, remove devices, export an encrypted backup, and delete your account.

Depending on where you live, you may also have the right to:

- ask for a copy of the personal data we hold about you;
- ask us to correct it;
- ask us to delete it;
- object to or ask us to limit how we use it;
- receive it in a portable form;
- complain to your local data protection authority.

To use any of these rights, email [support@valioguard.com](mailto:support@valioguard.com) from the address on your account. We reply within 30 days. Because your vault is encrypted on your device, a copy from us can include your vault only in encrypted form. Only your own devices can open it.

**Why we use your data (for people in the EEA, the UK and Switzerland).** We use your account, device and vault data because we need it to provide the service you signed up for (contract). We use security events, IP addresses and abuse counters to keep accounts and the service safe (our legitimate interest in security). We keep some records because the law requires it (legal obligation).

**For people in California.** We do not sell or share your personal information as those words are defined in California law, and we do not use it for targeted advertising.

ValioKey is not offered in France.

## Security

We encrypt your vault on your device, encrypt traffic to our server, and encrypt backups. No system is perfectly secure, and ValioKey has not had an independent review.

If we learn of a security incident that affects your personal data, we will email the affected users without undue delay, and within 72 hours of confirming it where the law requires.

## Changes to this policy

We will put the new text on this page and change the date at the top. For a change that matters to you, such as a new kind of data we collect, we will email you at least 30 days before it takes effect. Small fixes, such as correcting a typo, only change the date.

## Contact

Tran Le, 13126 Careywood Dr, Sugar Land, TX 77478, USA

[support@valioguard.com](mailto:support@valioguard.com)
