# SimpleAppHub catalogs

[Open the default catalog JSON](https://raw.githubusercontent.com/zezba9000/SimpleAppHub.Catalogs/main/catalog.json). [SimpleAppHub](https://github.com/zezba9000/SimpleAppHub) includes this URL by default. To add it back after removal, paste the **raw JSON URL** into **Settings → Catalog sources → Add catalog**.

The catalog lists [SimpleAppHub.TestApp](https://github.com/zezba9000/SimpleAppHub.TestApp). Select it in the hub, install the package for your OS and architecture, then choose **Installed → Launch**. The test app opens a window labeled “SimpleAppHub Test App.” The packages are portable and do not require install or uninstall scripts.

## Publishing another version
1. Build the platform zips in the [TestApp repository](https://github.com/zezba9000/SimpleAppHub.TestApp) and publish them as assets of a tagged GitHub release. Each zip must contain `metadata.xml` and its launch target.
2. Prepend the new version to the app's `versions` array in `catalog.json`. Use the actual asset URLs under `releases/download/<tag>/`, not `releases/latest/`, so older versions remain installable.
3. Push `catalog.json` to `main`. In **Settings → Catalog sources**, select this catalog and choose **Reload selected** to pick up the change.
