# HM42 4.2 英寸外壳 · V2 后置 Type-C

打印成品只需 **01、02、03 各一件**。04 是可选的充电口试装件。需要改孔位或调整尺寸时，请选 STEP。

拓竹 A1 用户可下载 [充电口试装件工程](rear-typec-v2/Bambu-A1/01-HM42-V2-TypeC-test.3mf?raw=true) 或 [已排版的三件套工程](rear-typec-v2/Bambu-A1/02-HM42-V2-A1-3pcs.3mf?raw=true)。[A1 打印说明](rear-typec-v2/Bambu-A1/)列出了切片参数、用料和时间。文件名前两位表示试装和整套的打印顺序，下面的编号则对应单个零件。

| 零件 | 打印 | 改模 | 外形尺寸 X × Y × Z（mm） |
| --- | --- | --- | --- |
| 01 前框与主壳 | [STL](rear-typec-v2/STL/01-front-frame.stl) | [STEP](rear-typec-v2/STEP/01-front-frame.step) | 97.70 × 83.35 × 34.11 |
| 02 后盖 | [STL](rear-typec-v2/STL/02-back-cover.stl) | [STEP](rear-typec-v2/STEP/02-back-cover.step) | 97.70 × 78.56 × 6.00 |
| 03 按键帽 | [STL](rear-typec-v2/STL/03-button-cap.stl) | [STEP](rear-typec-v2/STEP/03-button-cap.step) | 5.60 × 5.60 × 4.00 |
| 04 充电口试装件 | [STL](rear-typec-v2/Test/04-port-test.stl) | [STEP](rear-typec-v2/Test/04-port-test.step) | 22.00 × 30.38 × 11.00 |

**[三件装配 STEP](rear-typec-v2/Assembly/HM42-assembled.step)　·　[打印朝向与尺寸说明](rear-typec-v2/)　·　[返回项目首页](../README.md)**

[FreeCAD 装配](rear-typec-v2/Assembly/HM42-assembled.FCStd)　·　[建模脚本](rear-typec-v2/Source/)　·　[尺寸图 SVG](rear-typec-v2/Source/HM42-dimensions.svg)

![HM42 后盖外侧孔位与 TP4056 充电口装配剖面](rear-typec-v2/HM42-dimensions.png)

## 先核对两个位置

- **按键**　正对机背，按键孔与内侧导向座向中间移了 5 mm，孔心距左边缘 17.91 mm。沿用旧版内部布局时，请核对开关能否对准按键帽。
- **充电口**　主壳侧孔已封平，后盖 Type-C 孔位于按键正下方。孔心距主壳内底面 2.60 mm。此高度按带保护的 TP4056 参考模块估算，尚未实物试装。先用 04 核对板厚、背胶和充电线插入深度。

V2 依据 `E-link420-Front-LISHI+-+09_stls` 的三个原始网格重建。仓库当前版本只提供后置充电款。
