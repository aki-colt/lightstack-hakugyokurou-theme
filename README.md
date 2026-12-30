# Hakugyokurou · 白玉楼

[简体中文](README.zh-CN.md) · [Download the theme ZIP](https://github.com/aki-colt/lightstack-hakugyokurou-theme/releases/latest/download/hakugyokurou-1.3.0.zip)

A free, unofficial **Touhou Project** fan theme for [LightStack](https://github.com/aki-colt/lightstack). Yuyuko and Youmu share a quiet spring morning beneath the cherry blossoms. The illustration steps aside for reading and playback.

![Library](preview/library13.png)
![Dark mode](preview/dusk13.png)

## Install in LightStack 0.0.2

Open **Settings → Themes → Browse themes**. Choose **Hakugyokurou → Install and enable**. For offline installation, download the release asset named `hakugyokurou-1.3.0.zip`, choose **Install from ZIP** and enable it. Keep the file zipped. GitHub's source archive is for development.

Desktop installations stay in your local profile, including when connected to a remote library. Browser installations follow your account on the server. Open the fan to restore the default or uninstall.

[Playback](preview/player13.png) · [Browser](preview/web-new13.png) · [Narrow screen](preview/web-mobile13.png) · [Upload](preview/web-confirm13.png)

## Build

Edit [sheet.json](sheet.json) and [controls.json](controls.json), then run `python -B -m unittest discover -s tests` and `python build.py out` in a fresh output directory. The ZIP contains only the manifest and theme data. See [artwork and attribution](artwork/README.md).
