# 白玉楼 · Hakugyokurou

[English](README.md) · [下载主题 ZIP](https://github.com/aki-colt/lightstack-hakugyokurou-theme/releases/latest/download/hakugyokurou-1.3.0.zip)

为 [LightStack](https://github.com/aki-colt/lightstack) 制作的免费 **东方 Project 非官方同人主题**。幽幽子和妖梦在樱花树下迎来春日清晨。开始阅读或播放后，插画会让出画面。

![资源库](preview/library13.png)
![深色模式](preview/dusk13.png)

## 在 LightStack 0.0.2 中安装

进入「设置 → 主题扩展 → 浏览主题」，找到「白玉楼」，选择「安装并启用」。离线安装请下载 Release 中的 `hakugyokurou-1.3.0.zip`，点击「从 ZIP 安装」，选中原文件后启用。无需解压。GitHub 自动生成的源码压缩包供开发使用。

桌面客户端将主题保存在本机，即使连接远程库也是如此。网页端将主题保存在服务端当前账号下。点击折扇可恢复默认或卸载。

[播放](preview/player13.png) · [网页](preview/web-new13.png) · [窄屏](preview/web-mobile13.png) · [上传](preview/web-confirm13.png)

## 构建

修改 [样式表](sheet.json)和[控件样式](controls.json)，运行 `python -B -m unittest discover -s tests`，然后运行 `python build.py out`，输出目录请使用新目录。主题 ZIP 仅含清单与主题数据。详见[美术与署名](artwork/README.md)。
