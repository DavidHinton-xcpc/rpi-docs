<div class="install-options">

::: code-group

<!-- #region brew -->
```sh [Homebrew]
brew tap bigfish1913/tap
brew install bigfish1913/tap/rpi
rpi --version
```
<!-- #endregion brew -->

<!-- #region scoop -->
```powershell [Scoop]
scoop bucket add bigfish1913 https://github.com/bigfish1913/scoop-bucket
scoop install bigfish1913/rpi
rpi --version
```
<!-- #endregion scoop -->

<!-- #region npm -->
```sh [npm]
npm install -g --foreground-scripts @bigfishnpm/rpi@1.5.0
rpi --version
```
<!-- #endregion npm -->

<!-- #region cargo -->
```sh [Cargo]
cargo install rpi-cli --version 1.5.0 --locked
rpi --version
```
<!-- #endregion cargo -->

<<< @/snippets/install-rpi.sh [macOS / Linux]

<!-- #region powershell -->
```powershell [PowerShell]
$url = 'https://raw.githubusercontent.com/bigfish1913/pi-rust/v1.5.0/scripts/install.ps1'
& ([scriptblock]::Create((Invoke-WebRequest -UseBasicParsing $url).Content)) -Version 1.5.0
```
<!-- #endregion powershell -->

:::

</div>
