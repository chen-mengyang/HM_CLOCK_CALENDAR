# HM42 · 把电子价签改成墨水屏月历和相框

一块 **4.2 英寸黑白红电子价签**，校时后可以断开蓝牙，每天自动翻页。想换张照片时，用兼容的蓝牙客户端传一张图，整块屏幕就成了相框。

**[第一次复刻](code/replicate.md)　·　[固件源码](code/board2/ble/)　·　[实测接线](code/board2/README.md#实测配置)　·　[拓竹 A1 工程](enclosure/rear-typec-v2/Bambu-A1/)　·　[打印 STL](enclosure/rear-typec-v2/STL/)　·　[改模 STEP](enclosure/rear-typec-v2/STEP/)　·　[整机外壳装配](enclosure/rear-typec-v2/Assembly/HM42-assembled.step)**

![HM42 三维演示，月历切换为黑白红相框，再展开外壳、屏幕与主控板](code/media/hm42.gif)

*三维演示已加速，画面使用早期侧面开孔的外壳。新版的按键和充电口位置请看 [V2 后盖尺寸图](enclosure/rear-typec-v2/HM42-dimensions.png)。*

HM42 turns a 4.2-inch electronic shelf label into a Bluetooth LE e-paper calendar and photo frame. This repo includes DA14585 firmware, the tested pinout and a [rear USB-C enclosure](enclosure/) with printable STL files and editable STEP solids.

## V2 外壳改为背面充电

主壳侧面已封平。后盖按键孔和内侧导向座向中间移了 **5 mm**，Type-C 口开在新按键孔正下方。带保护的 TP4056 模块贴着主壳内底面放置，充电线从背面水平插入。

充电口按参考模块设计，尚未实物试装。建议先用 [22 mm 宽的试装件](enclosure/rear-typec-v2/Test/04-port-test.stl) 检查母座高度和插头能否插到底，再按 [外壳清单](enclosure/) 打印三件成品。

**拓竹 A1**　[试装件 3MF](enclosure/rear-typec-v2/Bambu-A1/01-HM42-V2-TypeC-test.3mf?raw=true) 预计用料 1.88 g。[外壳三件套 3MF](enclosure/rear-typec-v2/Bambu-A1/02-HM42-V2-A1-3pcs.3mf?raw=true) 已排在同一盘，预计 1 小时 35 分、39.23 g。两份工程均使用 0.4 mm 喷嘴和 PETG Basic。请核对自己的设备与耗材后重新切片。

## 先从哪里开始

| 你手上有 | 建议先做 | 对应文件 |
| --- | --- | --- |
| 3D 打印机 | 按毫米、100% 比例导入前框与主壳、后盖和按键帽，先试合空壳 | [打印与试装](enclosure/rear-typec-v2/) |
| 一块电子价签 | 核对 DA14585、512 KiB SPI Flash、400 × 300 三色屏和实际引脚 | [板型和接线表](code/board2/README.md#实测配置) |
| 已经运行 HM42 固件的设备 | 用带蓝牙的电脑下载校时网页，打开后选择同名设备 | [网页校时步骤](code/replicate.md#2-已有设备体验网页蓝牙校时) |
| 开发环境 | 构建固件或按 FF00 服务协议连接自己的客户端 | [构建与验证](#构建与验证) · [BLE 数据格式](code/board2/ble/README.md#ble-数据格式) |

**公开范围**　[代码](code/)包含固件源码、驱动、蓝牙协议和网页校时工具。[外壳](enclosure/)包含 STL、STEP、FreeCAD 装配和建模脚本、尺寸图，以及拓竹 A1 工程和切片。主板原理图、PCB 工程和配套小程序源码未包含在本仓库。网页只做校时，传照片和编辑日程需要兼容客户端。

## 日历和相框

- **月历**　每格显示公历和农历，遇到节日或节气时优先标注。顶部显示年月、干支、生肖、周数和主控供电电压。每天跨日整屏刷新，平时不做分钟局刷。
- **近期日程**　固件接收最多 8 条日程，每条 16 字。底部只显示最近一条，过期后自动递补。没有近期日程时，月历占满剩余空间。
- **相框**　可连续更换照片，无需每张都重新搜索设备。传输完成后整屏刷新约需半分钟，请保持供电。
- **供电**　校时后可断开蓝牙，持续供电即可离线走时。照片和日程保存在 RAM 中，重新上电后需要再次同步。

实测板的引脚和 Flash 分区不一定适用于其他同尺寸价签。请先备份本板 Flash，在 RAM 验证后再考虑写入。单节锂电池充满可达 4.2 V，请先稳压，避免直接接入主控。

如果你也改过电子价签，欢迎在 [Issues](https://github.com/chen-mengyang/HM42_CLOCK_CALENDAR/issues) 分享板型、引脚差异和试装照片。准备以后动手，可以点右上角的 **Star** 收藏。

## 构建与验证

在 Windows 上使用 PowerShell 7、Python 3.12、Node.js 和 GNU Arm Embedded Toolchain 10 2021.10。脚本使用默认编译器安装路径和系统微软雅黑字体。将 Renesas DA145xx SDK 6.0.22.1401 解压到 `DA145xx_SDK/6.0.22.1401/`，该目录下应有 `sdk` 和 `projects`。从仓库根目录运行以下命令。

```powershell
git submodule update --init code/refs/HMCLOCK
python -m pip install Pillow zxing-cpp qrcode
python code/board2/ble/build.py
node code/board2/ble/test_web.cjs
```

固件生成在 `code/board2/ble/out/hm42.bin`。构建不操作开发板。HMCLOCK 子模块提供日历算法与字体，版本固定到 [0d1a576](https://github.com/tpunix/HMCLOCK/tree/0d1a576da2365b7fc1efa0d9e4174b784282152a)。首次构建会生成 `code/board2/calendar/hmtime.inc`。

安装 `bleak` 后可用 `python code/board2/ble/test_ble.py --scan` 仅扫描。去掉 `--scan` 会实际写入电脑时间。安装 `unicorn` 和 `pyelftools` 后，运行 `python code/board2/ble/test_dashboard.py` 检查公历、农历和日程渲染，`python code/board2/ble/test_calendar_days.py` 检查节气和休班，`python code/board2/ble/test_receiver.py` 检查 ADC、数据传输和离线翻页。

## 文件和硬件

- [校时与固件归档](code/board2/ble/README.md) 包含镜像、校验值和烧录前提。
- [接线与屏幕测试](code/board2/README.md) 记录测试板配置。J-Link 脚本使用本机的 `tools/renesas_link/ARM/Segger/JLink.exe`。
- [RAM 月历](code/board2/calendar/README.md) 包含布局、局刷波形和早期走时测试。
- [底层驱动](code/fw/) 包含屏幕及 SPI Flash 访问代码。早期独立调试脚本不用于部署当前 BLE 固件。

仓库不包含原厂整片备份、SDK、调试工具和抓拍照片。请单独保管本板的原厂备份。烧录脚本会校验具体板型、备份和已有镜像，不可将第二镜像文件当成整片 Flash 镜像使用。
