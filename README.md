# ppy colours Islands

An [Islands UI](https://plugins.jetbrains.com/docs/intellij/supporting-islands-theme.html) version of [ppy colours](https://plugins.jetbrains.com/plugin/22022-ppy-colours) for JetBrains Rider (and other IntelliJ-based IDEs, 2025.3+).

Syntax highlighting is unchanged from peppy's scheme. The UI parents on **Islands Dark** so the editor and tool windows sit as rounded islands over Dark Purple chrome.

## Theme

- **ppy Dark Islands** — editor `#20202A`, islands `#20202A`, main window `#2C2C3B`, purple selection `#713A91`

## Install in Rider

1. Build the plugin (or use the files already in `dist/`):

   ```powershell
   .\build.ps1
   ```

2. In Rider: **Settings → Plugins → ⚙ → Install Plugin from Disk…**
3. Choose `dist/ppy-colours-islands-0.1.0.zip` (preferred) or `dist/ppy-colours-islands-0.1.0.jar`
4. Restart Rider
5. **Settings → Appearance & Behavior → Appearance → Theme** → **ppy Dark Islands**

### Editor colour scheme only

To import just the syntax colours without the plugin: **Settings → Editor → Color Scheme → ⚙ → Import Scheme → IntelliJ IDEA color scheme (.icls)**, then choose `dist/ppy Dark Islands.icls`. Don't import the `.xml` files from `src/`: Rider reads `.xml` as an Eclipse theme and rejects them.

You can keep the original [ppy colours](https://plugins.jetbrains.com/plugin/22022-ppy-colours) plugin installed; this plugin uses a different id so they do not conflict.

## Credits

Colour scheme and original UI theme: [Dean Herbert](https://github.com/peppy/ppy-jetbrains-theme) (MIT).
