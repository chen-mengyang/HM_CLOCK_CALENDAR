# 第一次做 HM42 墨水屏日历

想打印外壳，先从充电口试装件开始。手里已有运行 HM42 固件的设备，可以跳到第二节，用电脑蓝牙校时。想改日历或驱动，从第三节编译源码。

## 1. 先打印外壳

用拓竹 A1 的话，可以直接打开[已排版的两个 3MF 工程](../enclosure/rear-typec-v2/Bambu-A1/)。先检查试装件，再打印同盘三件套。用其他机型可按下面的步骤导入独立 STL。

1. 先打印 [充电口试装件](../enclosure/rear-typec-v2/Test/04-port-test.stl)。按[剖面图](../enclosure/rear-typec-v2/HM42-dimensions.png)将 TP4056 模块贴底放好，母座朝后。用实际充电线试插，检查线头包胶是否顶住后盖。需要调整孔位可下载 [STEP 模型](../enclosure/rear-typec-v2/STEP/)。
2. 打印[前框与主壳](../enclosure/rear-typec-v2/STL/01-front-frame.stl)、[后盖](../enclosure/rear-typec-v2/STL/02-back-cover.stl)和[按键帽](../enclosure/rear-typec-v2/STL/03-button-cap.stl)，各一件。在切片软件中按毫米、100% 比例作为独立物体导入并自动排布。屏窗约为 85.9 × 64.4 mm。
3. 参考[外壳装配 STEP](../enclosure/rear-typec-v2/Assembly/HM42-assembled.step)先试合空壳。V2 按键孔向中间移了 5 mm，请核对实体开关位置、按键行程、排线和电池空间，再装屏。详细尺寸见[打印和试装说明](../enclosure/rear-typec-v2/)。

## 2. 已有设备，体验网页蓝牙校时

1. 在带蓝牙的 Windows 电脑上核对系统日期和时间，开启蓝牙。给设备上电，记下屏上的 `HM42-` 设备名。先断开其他手机与它的连接，无需在系统设置中配对。
2. 把[校时网页](board2/ble/web/index.html)下载到电脑，用支持 Web Bluetooth 的 Chrome 或 Edge 打开本地 HTML 文件。GitHub 文件页只展示源码。已下载仓库也可双击 `code/board2/ble/打开校时.cmd`。
3. 点「连接并校时」，在浏览器弹窗中选同名设备。看到「已同步」后继续供电，首次刷新约需 40 秒。若没有弹窗，检查浏览器蓝牙权限，或在仓库根目录运行以下命令，再访问 [本机校时页](http://localhost:8000/)。

```powershell
python -m http.server 8000 --bind 127.0.0.1 --directory code/board2/ble/web
```

网页只同步电脑本地时间，不能传照片或编辑日程。校时后可断开蓝牙，设备在持续供电时会自动跨日翻页。重新上电需再次校时。

## 3. 从源码构建

实测板使用 **DA14585、512 KiB SPI Flash 和 4.2 英寸 400 × 300 黑白红屏**。同尺寸价签的引脚和屏幕控制器可能不同。自备匹配的板屏、稳定电源和调试用 J-Link。仅编译无需连接实物。

1. 用 Git 克隆仓库，按[构建说明](../README.md#构建与验证)安装工具链和另行获取的 Renesas SDK。在仓库根目录初始化 HMCLOCK 子模块并安装 Python 依赖。
2. 运行 `python code/board2/ble/build.py`。生成 `code/board2/ble/out/hm42.bin` 表示构建完成，开发板不会被写入。
3. 断电后对照[实测接线表](board2/README.md#实测配置)核对引脚和极性。单节锂电池充满可达 4.2 V，禁止直连主控。使用合适的稳压电源。

首次写入前，请备份本板完整 Flash，核对芯片型号、分区及现有镜像，先在 RAM 测试。[维护脚本](board2/ble/README.md#维护与测试)针对特定板型和旧版本。切勿把构建产物或单个分区镜像直接覆盖整片 Flash。
