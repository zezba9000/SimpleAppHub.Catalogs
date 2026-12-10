# SimpleAppHub catalogs

[Open the default catalog JSON](https://raw.githubusercontent.com/zezba9000/SimpleAppHub.Catalogs/main/catalog.json). [SimpleAppHub](https://github.com/zezba9000/SimpleAppHub) includes this URL by default. To add it back after removal, paste the **raw JSON URL** into **Settings → Catalog sources → Add catalog**.

The catalog lists [SimpleAppHub.TestApp](https://github.com/zezba9000/SimpleAppHub.TestApp) and [Passenger IDE](https://github.com/Zaneris/passenger/releases). Select an app in the hub, choose a version, install the package for your architecture, then choose **Installed → Launch**.

Passenger uses its publisher's portable Windows and macOS ZIPs and Linux `.tar.gz` archives for x64 and arm64. Its per-version `packageTargets` map tells Code Repos the platform, architecture, download URL, and executable inside each archive. The hub does not run Passenger's install scripts. Hubs without mapping support can still load TestApp but will not offer Passenger packages.

## Publishing another version
1. For a standard TestApp-style package, publish platform ZIPs with root `metadata.xml` and its launch target. For an existing portable app, use the publisher’s tagged release assets unchanged and verify the relative launch file in each archive.
2. Prepend the new version to the app's `versions` array in `catalog.json`. Pin actual asset URLs under `releases/download/<tag>/`, not `releases/latest/`, so older versions remain installable. For nonstandard filenames, follow Passenger's `packageTargets` example and retain `"packages": []` for older readers. List only architectures that the publisher ships.
3. Push `catalog.json` to `main`. In **Settings → Catalog sources**, select this catalog and choose **Reload selected** to pick up the change.
