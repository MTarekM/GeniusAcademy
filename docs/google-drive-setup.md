# Google sign-in and Drive setup

This guide prepares the Google Cloud configuration needed for the Genius Academy student-owned profile sync. It does not contain or request a client secret.

## Google Cloud setup

1. Create or select a Google Cloud project owned by the Genius Academy operator.
2. Configure the OAuth consent screen / Google Auth Platform branding and audience. Use the appropriate external or internal audience for the intended students; an external app in testing mode may require test-user allowlisting.
3. Create an OAuth 2.0 **Web application** client.
4. Add the production JavaScript origin:
   - `https://mtarekm.github.io`
5. Add local development origins only if needed, for example `http://localhost:8000`.
6. Enable the Google Drive API.
7. Add only the scopes needed for the feature:
   - `openid`, `email`, `profile` for the signed-in identity.
   - `https://www.googleapis.com/auth/drive.file` for files the app creates or the user explicitly opens with the app.
8. Publish/verify the consent configuration as required by Google's current policies before inviting the public.

## Client configuration

The OAuth web client ID is a public identifier and may be included in browser configuration. Never place a client secret in GitHub Pages, JavaScript, JSON assets or the repository. Use a separate configuration value for the client ID; do not commit a working placeholder as if authentication were configured.

Before enabling the sign-in button, verify:
- The OAuth client is of type Web application.
- The authorised origin matches the actual deployed origin exactly.
- The Drive API is enabled.
- The consent screen lists the requested scopes and appropriate support/privacy details.
- The account used for testing has access to the app while the project is in testing mode.

## Sign-in and Drive flow

1. The student clicks **Continue with Google**.
2. Google Identity Services obtains an access token for the requested identity and `drive.file` scopes after consent.
3. The app obtains the student identity from Google's user-info endpoint; use Google's stable `sub` value as the student key. Email is a display/contact attribute and can change.
4. The app searches for or creates a `Genius Academy` folder and a profile JSON file in the student's Drive.
5. The app reads the profile, merges only when revisions are compatible, and writes the updated file.
6. Tokens remain in memory. On expiry, request a fresh token. Do not write OAuth tokens to localStorage or the profile file.
7. On sign-out, clear in-memory tokens and local UI state. Explain that signing out does not delete the Drive file.

## Data ownership and conflict handling

- Student progress is stored in a JSON file created by Genius Academy in the student's Drive.
- The app should show the file name, last successful sync and a manual **Sync now** action.
- Include a schema version and monotonically increasing profile revision.
- Use Drive file metadata and revision/modified-time checks to detect concurrent edits. Never silently overwrite a newer copy.
- Provide JSON export/import as a recovery path.
- If Drive permission is revoked, keep the local session read-only and explain how to reconnect.

## Security boundaries

Google sign-in and Drive persistence can be implemented in a static browser client for a student's own file, but this does not make exam scores tamper-proof. A user controls their browser and can inspect downloaded JavaScript and JSON. Any trusted exam mode, server-issued timer, protected answer key, anti-abuse control, teacher access or cross-student ranking needs a backend with verified Google identity tokens and server-side authorization.

Do not claim invigilated or cheat-proof examinations in a static website. Use clear exam rules and label client-only practice simulations accordingly.

## Student profile format

The canonical cloud profile is defined by `content/student-profile.schema.json`. It stores identity, enrolled pathways, attempt history, mastery evidence, exam history, achievements and Drive sync metadata. Avoid collecting birth dates, home addresses or other unnecessary personal information.

## What is built and what the operator must supply

Built (in `assets/js/google-sync.js`, shown on the **My progress** page):

- A **Continue with Google** button that loads Google Identity Services, asks for `openid email profile drive.file`, and keeps the access token in memory only.
- Sync to one file, `genius-academy-progress.json`, in the student's own Drive. With `drive.file`, the academy can see only files it created.
- Merge on every sync: for each unit and each placement, the record with the later timestamp wins, so progress from two devices is combined instead of overwritten. A revision counter increases on every save.
- **Sync now** and **Sign out** (sign-out revokes the token and leaves the Drive file in place).
- With no client ID configured, the card says sync is not set up yet and nothing loads from Google.

The operator must supply:

1. A Google Cloud OAuth 2.0 **Web application** client ID with `https://mtarekm.github.io` as an authorised JavaScript origin, the Drive API enabled, and the consent screen set up as described above.
2. That client ID pasted into `assets/js/config.js` as `googleClientId`. No client secret is needed or allowed.
3. While the consent screen is in testing mode, each student's Google account added as a test user, or the app published after Google's review.
