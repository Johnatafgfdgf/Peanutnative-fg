# Peanuts Next updates

Use the APK produced by the signing step on the `peanuts-next` branch as the first installation of this update channel. The package ID is `dev.nxnative.android.peanutsnext`. Each build adds the GitHub Actions run number to 1000000 for the Android version code. Repeat from the same workflow to keep the sequence increasing.

Repository administrators configure these once:

| Setting in GitHub Actions | Value |
| --- | --- |
| Secret `PEANUTS_NEXT_KEYSTORE_B64` | Base64-encoded, password-protected PKCS#12 keystore with alias `peanuts-next` |
| Secret `PEANUTS_NEXT_KEYSTORE_PASSWORD` | Keystore password |
| Variable `PEANUTS_NEXT_CERT_SHA256` | Lowercase SHA-256 of the signing certificate, 64 hex characters |

Keep a secure, offline backup of the private signing key. The APK job becomes active when the certificate variable is configured. The signing step checks the package, version code and certificate before it uploads the installable artifact. Keep the certificate fixed across updates.

Earlier experimental APKs used the separate `dev.nxnative.android.nexttest` package. Use their in-app pack and save export options if moving an existing installation.
