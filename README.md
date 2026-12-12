# SimpleAppHub catalogs

[Open the default catalog JSON](https://raw.githubusercontent.com/zezba9000/SimpleAppHub.Catalogs/main/catalog.json). [SimpleAppHub](https://github.com/zezba9000/SimpleAppHub) includes this URL by default. To add it back after removal, paste the **raw JSON URL** into **Settings → Catalog sources → Add catalog**.

The catalog points to each app's repository. SimpleAppHub's Code Repos source reads published releases and their uploaded assets from GitHub or GitLab. This feed requires a hub with live release discovery. Older hubs can use the [last static snapshot](https://raw.githubusercontent.com/zezba9000/SimpleAppHub.Catalogs/5aaa05940d33c98735392fd4110eeea03a964bb1/catalog.json); it will not receive new releases.

The optional `website` field is the project's public homepage, such as [Passenger's website](https://passenger-ide.net/). If the project has no separate site, use its public repository page, as [TestApp](https://github.com/zezba9000/SimpleAppHub.TestApp) does. Use an absolute HTTP(S) URL with a host and no credentials, or omit the field or set it to `null`. `website` is display metadata; `repository` still identifies the project for release discovery.

## Packages in this feed
- [SimpleAppHub.TestApp](https://github.com/zezba9000/SimpleAppHub.TestApp/releases) uses standard package filenames, so only `repository` is needed alongside the app's display metadata. Its v1.0.0 release has `winX-x64.zip`, `winX-arm64.zip`, `linuxX-x64.zip` and `linuxX-arm64.zip`. Each package supplies its own launcher in `metadata.xml`.
- [Passenger IDE](https://github.com/Zaneris/passenger/releases) uses custom filenames. Its app-level `packageTargets` map names the exact portable archive for each OS and architecture and the launcher path inside it. The hub does not run hooks for these packages. Passenger has published Linux x64 and arm64 `.tar.gz` archives since v0.1.0. Its Windows and macOS portable ZIPs first appeared in v0.4.3; earlier releases offer no matching archive on those platforms. Installers, disk images and auxiliary tools are not substitutes.
- [Godot Engine](https://github.com/godotengine/godot) uses the [official builds repository](https://github.com/godotengine/godot-builds/releases) because it publishes prereleases as well as stable releases. **Release** selects stable builds, **Beta** includes beta and release candidates, **Alpha** selects alpha tags, and **Testing** selects dev builds. The entry installs the standard desktop editor, not the .NET edition, export templates, servers or debug symbols. Only uploaded ZIPs with a matching architecture are offered.

Godot's Windows and Linux executables contain the release tag in their names. Those targets, and older macOS universal ZIPs, require Code Repos support for `packageTargetFallbacks` and versioned `launch` paths. Older pointer-capable hubs can still load the catalog and use Godot's newer architecture-specific macOS ZIPs.

Select an app in the hub, choose a version with a package for your OS, install the package for your architecture, then choose **Installed → Launch**.

## Publishing new releases
Publish a release in the app's repository and upload its packages there. If the names and archive layout still match, no catalog edit is needed. In **Settings → Catalog sources**, select this catalog and choose **Reload selected** to refresh it.

For a new entry, omit `versions` to request discovery. Use TestApp as the example for standard platform ZIPs. For custom names, follow Passenger's `packageTargets`: under each platform (`win`, `mac`, `lin`) and architecture, set `asset` to the uploaded filename (not a URL) and `launch` to the executable's path relative to the archive root. Either may include `{tag}` or `{version}`: for tag `v1.2.3`, these expand to `v1.2.3` and `1.2.3`, respectively. If upstream changes naming schemes, `packageTargetFallbacks` lists additional maps in preference order. Only the first matching uploaded asset per platform/architecture is selected; a missing asset is not a download link.
