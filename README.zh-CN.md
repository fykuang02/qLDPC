# qLDPC

**小规模量子纠错码、平面布局与解码** · [English](README.md)

Feng-Yuan Kuang · 华中科技大学 · [@fykuang02](https://github.com/fykuang02)

用有限数量的校验能编码多少个逻辑比特？为了缩小布局直径、减少低重量逻辑错误或改善纠错表现，应该怎样选码？码距三的 CSS 码中，17 至 30 比特的设计各用 5 行 X 和 5 行 Z 校验，33 至 57 比特的设计各用 6 行。码距四的 [[20,8,4]]、[[22,10,4]]、[[24,12,4]]、[[26,14,4]]、[[28,16,4]] 和 [[32,20,4]] 码两侧各用 6 行。另有一个 13 比特的一般稳定子码。

## 码表

点开各行可查看构造、坐标、验证证据和复现方法。表中上榜记录采用 QEC Challenge 页面显示的几何分，最近一批于 2026 年 12 月 30 日核对。其余几何分均为本地计算值。

| 物理比特 → 逻辑比特 | 最大校验重量 | 重量三逻辑 Pauli 数 | 竞赛记录与研究状态 |
|---|---:|---|---|
| [17 → 7](css/17-7-3/README.zh-CN.md) | 7 | 五版均达到 **36** | [#18593](https://github.com/unitaryfoundation/qldpc-challenge/pull/18593) · [官方验证通过](https://github.com/unitaryfoundation/qldpc-challenge/actions/runs/52283549448) · [g = 0.183](https://qecchallenge.com/codes/17-7-3.html) |
| [18 → 8](css/18-8-3/README.zh-CN.md) | 7 | 六版均达到 **56** | [#18579](https://github.com/unitaryfoundation/qldpc-challenge/pull/18579) · [官方验证通过](https://github.com/unitaryfoundation/qldpc-challenge/actions/runs/52264868471) · [g = 0.198](https://qecchallenge.com/codes/18-8-3-c.html) |
| [19 → 9](css/19-9-3/README.zh-CN.md) | 8 | 三版均达到 **62** | [#18568](https://github.com/unitaryfoundation/qldpc-challenge/pull/18568) · [官方验证通过](https://github.com/unitaryfoundation/qldpc-challenge/actions/runs/52257607739) · [g = 0.118](https://qecchallenge.com/codes/19-9-3-d.html) |
| [20 → 8，码距 4](css/20-8-4/README.zh-CN.md) | 8 | **0**，重量四最少 **330** | [#18604](https://github.com/unitaryfoundation/qldpc-challenge/pull/18604) · [官方验证通过](https://github.com/unitaryfoundation/qldpc-challenge/actions/runs/52289928988) · [g = 0.151](https://qecchallenge.com/codes/20-8-4-c.html) |
| [20 → 10](css/20-10-3/README.zh-CN.md) | 8 | 三版均达到 **80** | [#18452](https://github.com/unitaryfoundation/qldpc-challenge/pull/18452) · [官方验证通过](https://github.com/unitaryfoundation/qldpc-challenge/actions/runs/52164396355) · [g = 0.106](https://qecchallenge.com/codes/20-10-3-c.html) |
| [21 → 11](css/21-11-3/README.zh-CN.md) | 9 | 三版均达到 **88** | [#18442](https://github.com/unitaryfoundation/qldpc-challenge/pull/18442) · [官方验证通过](https://github.com/unitaryfoundation/qldpc-challenge/actions/runs/52157086618) · [g = 0.112](https://qecchallenge.com/codes/21-11-3.html) |
| [22 → 10，码距 4](css/22-10-4/README.zh-CN.md) | 10 | **0**，重量四最少 **504** | [#19038](https://github.com/unitaryfoundation/qldpc-challenge/pull/19038) · [官方验证通过](https://github.com/unitaryfoundation/qldpc-challenge/actions/runs/52562170017) · [g = 0.172](https://qecchallenge.com/codes/22-10-4.html) |
| [22 → 12](css/22-12-3/README.zh-CN.md) | 10 | 三版均达到 **100** | [#18430](https://github.com/unitaryfoundation/qldpc-challenge/pull/18430) · [官方验证通过](https://github.com/unitaryfoundation/qldpc-challenge/actions/runs/52149490159) · [g = 0.116](https://qecchallenge.com/codes/22-12-3-b.html) |
| [23 → 13](css/23-13-3/README.zh-CN.md) | 10 | 三版均达到 **122** | [#18416](https://github.com/unitaryfoundation/qldpc-challenge/pull/18416) · [官方验证通过](https://github.com/unitaryfoundation/qldpc-challenge/actions/runs/52134927428) · [g = 0.12](https://qecchallenge.com/codes/23-13-3-b.html) |
| [24 → 12，码距 4](css/24-12-4/README.zh-CN.md) | 10 | **0**，重量四最少 **732** | [#19059](https://github.com/unitaryfoundation/qldpc-challenge/pull/19059) · [官方验证通过](https://github.com/unitaryfoundation/qldpc-challenge/actions/runs/52575470361) · [g = 0.125](https://qecchallenge.com/codes/24-12-4-c.html) |
| [24 → 14](css/24-14-3/README.zh-CN.md) | 11 | 三版均达到 **136** | [#18424](https://github.com/unitaryfoundation/qldpc-challenge/pull/18424) · [官方验证通过](https://github.com/unitaryfoundation/qldpc-challenge/actions/runs/52142183367) · [g = 0.124](https://qecchallenge.com/codes/24-14-3-b.html) |
| [25 → 15](css/25-15-3/README.zh-CN.md) | 11 | 上榜版 175，备选版 **160** | [官网 g = 0.0996](https://qecchallenge.com/codes/25-15-3.html) · [#16747](https://github.com/unitaryfoundation/qldpc-challenge/pull/16747) · [布局更新 #16832](https://github.com/unitaryfoundation/qldpc-challenge/pull/16832) |
| [26 → 14，码距 4](css/26-14-4/README.zh-CN.md) | 12 | **0**，重量四最少 **1,030** | [#19078](https://github.com/unitaryfoundation/qldpc-challenge/pull/19078) · [官方验证通过](https://github.com/unitaryfoundation/qldpc-challenge/actions/runs/52583200591) · [g = 0.106](https://qecchallenge.com/codes/26-14-4.html) |
| [26 → 16](css/26-16-3/README.zh-CN.md) | 12 | 上榜版 203，备选版 **180** | [官网 g = 0.109](https://qecchallenge.com/codes/26-16-3.html) · [#17197](https://github.com/unitaryfoundation/qldpc-challenge/pull/17197) |
| [27 → 17](css/27-17-3/README.zh-CN.md) | 13 | 选定版 230，紧凑版 235，初始版 225 | [#18371](https://github.com/unitaryfoundation/qldpc-challenge/pull/18371) · [官网 g = 0.105](https://qecchallenge.com/codes/27-17-3.html) |
| [28 → 16，码距 4](css/28-16-4/README.zh-CN.md) | 14 | **0**，重量四最少 **1,423** | [#19107](https://github.com/unitaryfoundation/qldpc-challenge/pull/19107) · [官方验证通过](https://github.com/unitaryfoundation/qldpc-challenge/actions/runs/52593244133) · [g = 0.113](https://qecchallenge.com/codes/28-16-4.html) |
| [28 → 18](css/28-18-3/README.zh-CN.md) | 14 | 270 | [#18373](https://github.com/unitaryfoundation/qldpc-challenge/pull/18373) · [官网 g = 0.0913](https://qecchallenge.com/codes/28-18-3.html) · [官方验证通过](https://github.com/unitaryfoundation/qldpc-challenge/actions/runs/52070279155) |
| [29 → 19](css/29-19-3/README.zh-CN.md) | 15 | 初版 330，双层选定版 **258** | [#18407](https://github.com/unitaryfoundation/qldpc-challenge/pull/18407) · [官方验证通过](https://github.com/unitaryfoundation/qldpc-challenge/actions/runs/52123050917) · [g = 0.0858](https://qecchallenge.com/codes/29-19-3.html) |
| [30 → 20](css/30-20-3/README.zh-CN.md) | 15 | 初始版 392，选定版与连通版均为 **280** | [#18412](https://github.com/unitaryfoundation/qldpc-challenge/pull/18412) · [官方验证通过](https://github.com/unitaryfoundation/qldpc-challenge/actions/runs/52128003954) · [g = 0.0838](https://qecchallenge.com/codes/30-20-3.html) |
| [32 → 20，码距 4](css/32-20-4/README.zh-CN.md) | 16 | **0**，重量四最少 **2,480** | [#19305](https://github.com/unitaryfoundation/qldpc-challenge/pull/19305) · [官方验证通过](https://github.com/unitaryfoundation/qldpc-challenge/actions/runs/52667257091) · [官网 g = 0.0592](https://qecchallenge.com/codes/32-20-4-b.html) |
| [33 → 21，码距 3](css/33-21-3/README.zh-CN.md) | 12 | 初始版 200，选定版 **196** | [#19320](https://github.com/unitaryfoundation/qldpc-challenge/pull/19320) · [官方验证通过](https://github.com/unitaryfoundation/qldpc-challenge/actions/runs/52677795620) · [官网 g = 0.0339](https://qecchallenge.com/codes/33-21-3.html) |
| [34 → 22，码距 3](css/34-22-3/README.zh-CN.md) | 13 | 总重量 150 时 214，156 时 **196** | [#19326](https://github.com/unitaryfoundation/qldpc-challenge/pull/19326) · [官方验证通过](https://github.com/unitaryfoundation/qldpc-challenge/actions/runs/52684321360) · [官网 g = 0.0345](https://qecchallenge.com/codes/34-22-3.html) |
| [35 → 23，码距 3](css/35-23-3/README.zh-CN.md) | 13 | 初始版 235，选定版 **232** | [#19330](https://github.com/unitaryfoundation/qldpc-challenge/pull/19330) · [官方验证通过](https://github.com/unitaryfoundation/qldpc-challenge/actions/runs/52692312786) · [官网 g = 0.035](https://qecchallenge.com/codes/35-23-3.html) |
| [36 → 24，码距 3](css/36-24-3/README.zh-CN.md) | 14 | 总重量 162 时 254，168 时 **240** | [#19334](https://github.com/unitaryfoundation/qldpc-challenge/pull/19334) · [官方验证通过](https://github.com/unitaryfoundation/qldpc-challenge/actions/runs/52699950406) · [官网 g = 0.0355](https://qecchallenge.com/codes/36-24-3.html) |
| [37 → 25，码距 3](css/37-25-3/README.zh-CN.md) | 14 | 初始版 280，选定版 **274** | [#19355](https://github.com/unitaryfoundation/qldpc-challenge/pull/19355) · [官方验证通过](https://github.com/unitaryfoundation/qldpc-challenge/actions/runs/52709866503) · [官网 g = 0.036](https://qecchallenge.com/codes/37-25-3.html) |
| [38 → 26，码距 3](css/38-26-3/README.zh-CN.md) | 15 | 初始版与选定版均为 **280** | [#19368](https://github.com/unitaryfoundation/qldpc-challenge/pull/19368) · [官方验证通过](https://github.com/unitaryfoundation/qldpc-challenge/actions/runs/52719634955) · [官网 g = 0.0364](https://qecchallenge.com/codes/38-26-3.html) |
| [39 → 27，码距 3](css/39-27-3/README.zh-CN.md) | 15 | 初始版 325，选定版 **322** | [#19388](https://github.com/unitaryfoundation/qldpc-challenge/pull/19388) · [官方验证通过](https://github.com/unitaryfoundation/qldpc-challenge/actions/runs/52731021195) · [官网 g = 0.0369](https://qecchallenge.com/codes/39-27-3.html) |
| [40 → 28，码距 3](css/40-28-3/README.zh-CN.md) | 16 | 初始版 339，选定版 **334** | [#19392](https://github.com/unitaryfoundation/qldpc-challenge/pull/19392) · [官方验证通过](https://github.com/unitaryfoundation/qldpc-challenge/actions/runs/52739083978) · [官网 g = 0.0373](https://qecchallenge.com/codes/40-28-3.html) |
| [41 → 29，码距 3](css/41-29-3/README.zh-CN.md) | 16 | 初始版 373，选定版 **370** | [#19398](https://github.com/unitaryfoundation/qldpc-challenge/pull/19398) · [官方验证通过](https://github.com/unitaryfoundation/qldpc-challenge/actions/runs/52748837008) · [官网 g = 0.0377](https://qecchallenge.com/codes/41-29-3.html) |
| [42 → 30，码距 3](css/42-30-3/README.zh-CN.md) | 17 | 初始版 390，选定版 **388** | [#19412](https://github.com/unitaryfoundation/qldpc-challenge/pull/19412) · [官方验证通过](https://github.com/unitaryfoundation/qldpc-challenge/actions/runs/52761830808) · [官网 g = 0.038](https://qecchallenge.com/codes/42-30-3-b.html) |
| [43 → 31，码距 3](css/43-31-3/README.zh-CN.md) | 18 | 初始版 414，选定版 **406** | [#19424](https://github.com/unitaryfoundation/qldpc-challenge/pull/19424) · [官方验证通过](https://github.com/unitaryfoundation/qldpc-challenge/actions/runs/52772372492) · [官网 g = 0.0384](https://qecchallenge.com/codes/43-31-3.html) |
| [44 → 32，码距 3](css/44-32-3/README.zh-CN.md) | 18 | 初始版 456，选定版 **450** | [#19431](https://github.com/unitaryfoundation/qldpc-challenge/pull/19431) · [官方验证通过](https://github.com/unitaryfoundation/qldpc-challenge/actions/runs/52782702455) · [官网 g = 0.0387](https://qecchallenge.com/codes/44-32-3.html) |
| [45 → 33，码距 3](css/45-33-3/README.zh-CN.md) | 19 | 初始版 475，选定版 **470** | [#19453](https://github.com/unitaryfoundation/qldpc-challenge/pull/19453) · [官方验证通过](https://github.com/unitaryfoundation/qldpc-challenge/actions/runs/52798059335) · [官网 g = 0.0391](https://qecchallenge.com/codes/45-33-3.html) |
| [46 → 34，码距 3](css/46-34-3/README.zh-CN.md) | 20 | 初始版 496，选定版 **492** | [#19459](https://github.com/unitaryfoundation/qldpc-challenge/pull/19459) · [官方验证通过](https://github.com/unitaryfoundation/qldpc-challenge/actions/runs/52809925906) · [官网 g = 0.0394](https://qecchallenge.com/codes/46-34-3.html) |
| [47 → 35，码距 3](css/47-35-3/README.zh-CN.md) | 20 | 初始版 539，选定版 **538** | [#19465](https://github.com/unitaryfoundation/qldpc-challenge/pull/19465) · [官方验证通过](https://github.com/unitaryfoundation/qldpc-challenge/actions/runs/52821318965) · [官网 g = 0.0262](https://qecchallenge.com/codes/47-35-3.html) |
| [48 → 36，码距 3](css/48-36-3/README.zh-CN.md) | 21 | 初始版 571，选定版 **566** | [#19488](https://github.com/unitaryfoundation/qldpc-challenge/pull/19488) · [官方验证通过](https://github.com/unitaryfoundation/qldpc-challenge/actions/runs/52831874269) · [官网 g = 0.0264](https://qecchallenge.com/codes/48-36-3.html) |
| [49 → 37，码距 3](css/49-37-3/README.zh-CN.md) | 22 | 初始版 608，选定版 **598** | [#19503](https://github.com/unitaryfoundation/qldpc-challenge/pull/19503) · [官方验证通过](https://github.com/unitaryfoundation/qldpc-challenge/actions/runs/52847473421) · [官网 g = 0.0265](https://qecchallenge.com/codes/49-37-3.html) |
| [50 → 38，码距 3](css/50-38-3/README.zh-CN.md) | 22 | 初始版 653，选定版 **648** | [#19684](https://github.com/unitaryfoundation/qldpc-challenge/pull/19684) · [官方验证通过](https://github.com/unitaryfoundation/qldpc-challenge/actions/runs/52950024644) · [官网 g = 0.0267](https://qecchallenge.com/codes/50-38-3.html) |
| [51 → 39，码距 3](css/51-39-3/README.zh-CN.md) | 23 | 初始版 684，选定版 **682** | [#19716](https://github.com/unitaryfoundation/qldpc-challenge/pull/19716) · [官方验证通过](https://github.com/unitaryfoundation/qldpc-challenge/actions/runs/52971617021) · [官网 g = 0.0191](https://qecchallenge.com/codes/51-39-3.html) |
| [52 → 40，码距 3](css/52-40-3/README.zh-CN.md) | 24 | 初始版 726，选定版 **720** | [#19730](https://github.com/unitaryfoundation/qldpc-challenge/pull/19730) · [官方验证通过](https://github.com/unitaryfoundation/qldpc-challenge/actions/runs/52990437990) · [官网 g = 0.0192](https://qecchallenge.com/codes/52-40-3.html) |
| [53 → 41，码距 3](css/53-41-3/README.zh-CN.md) | 24 | 初始版 782，选定版 **770** | [#19731](https://github.com/unitaryfoundation/qldpc-challenge/pull/19731) · [官方验证通过](https://github.com/unitaryfoundation/qldpc-challenge/actions/runs/52999582799) · [官网 g = 0.0193](https://qecchallenge.com/codes/53-41-3.html) |
| [54 → 42，码距 3](css/54-42-3/README.zh-CN.md) | 25 | 初始版 823，选定版 **812** | [#19740](https://github.com/unitaryfoundation/qldpc-challenge/pull/19740) · [官方验证通过](https://github.com/unitaryfoundation/qldpc-challenge/actions/runs/53008731067) · [官网 g = 0.0194](https://qecchallenge.com/codes/54-42-3.html) |
| [55 → 43，码距 3](css/55-43-3/README.zh-CN.md) | 26 | 初始版 864，选定版 **858** | [#19759](https://github.com/unitaryfoundation/qldpc-challenge/pull/19759) · [官方验证通过](https://github.com/unitaryfoundation/qldpc-challenge/actions/runs/53018466401) · [官网 g = 0.0195](https://qecchallenge.com/codes/55-43-3.html) |
| [56 → 44，码距 3](css/56-44-3/README.zh-CN.md) | 26 | 初始版 917，选定版 **910** | [#19761](https://github.com/unitaryfoundation/qldpc-challenge/pull/19761) · [官方验证通过](https://github.com/unitaryfoundation/qldpc-challenge/actions/runs/53027472818) · [官网 g = 0.0196](https://qecchallenge.com/codes/56-44-3.html) |
| [57 → 45，码距 3](css/57-45-3/README.zh-CN.md) | 27 | 初始版 981，选定版 **960** | [#19774](https://github.com/unitaryfoundation/qldpc-challenge/pull/19774) · [官方验证通过](https://github.com/unitaryfoundation/qldpc-challenge/actions/runs/53036891319) · 本地 g = 0.016110754 |
| [13 → 6](stabilizer/13-6-3/README.zh-CN.md) | 10 → 7 | 种子 122，上榜版 78，分属 77 个逻辑类 | [#18372](https://github.com/unitaryfoundation/qldpc-challenge/pull/18372) · [官网 g = 0.115](https://qecchallenge.com/codes/13-6-3.html) · [官方验证通过](https://github.com/unitaryfoundation/qldpc-challenge/actions/runs/52069761589) |

## 哪些指标已经达到最优？

[20 比特码距四证明](css/20-8-4/proof.zh-CN.md)覆盖物理比特数至多 20、逻辑比特数至少 8、码距至少 4 的二元 CSS 码，允许简并。最大校验重量至少为 **8**。在这一上限下，重量四逻辑错误至少有 **330** 种。[参赛版](css/20-8-4/README.zh-CN.md)同时达到两个下界，且在理想综合征测量与最小重量恢复下可纠正 1,710 种双错中的 **1,392** 种。

[22 比特码距四证明](css/22-10-4/proof.zh-CN.md)覆盖物理比特数至多 22、逻辑比特数至少 10、码距至少 4 的二元 CSS 码，允许简并。[参赛版](css/22-10-4/README.zh-CN.md)同时达到最大校验重量 **10**、校验总重量 **108** 和重量四逻辑错误 **504** 种这三个下界。理想综合征测量下，任意最小重量恢复均可纠正 2,079 种双错中的 **1,679** 种。

[24 比特码距四证明](css/24-12-4/proof.zh-CN.md)覆盖物理比特数至多 24、逻辑比特数至少 12、码距至少 4 的二元 CSS 码，允许简并。[参赛版](css/24-12-4/README.zh-CN.md)的最大校验重量 **10**、校验总重量 **120** 和重量四逻辑错误数 **732** 均达到下界。理想读出下，最小重量恢复可纠正 **1,994 / 2,484** 种双错，达到上界。12 个校验均通过最近邻连通。

[26 比特码距四证明](css/26-14-4/proof.zh-CN.md)覆盖物理比特数至多 26、逻辑比特数至少 14、码距至少 4 的二元 CSS 码，允许简并。[双层参赛版](css/26-14-4/README.zh-CN.md)的最大校验重量 **12**、校验总重量 **140**、重量四逻辑错误数 **1,030** 均达到下界。固定最后一项后，重量五的最小值为 **1,640**，参赛版也达到这一值。理想读出下，最小重量恢复可纠正 **2,337 / 2,925** 种双错，达到上界。

[28 比特码距四证明](css/28-16-4/proof.zh-CN.md)覆盖物理比特数至多 28、逻辑比特数至少 16、码距至少 4 的二元 CSS 码，允许简并。[双层参赛版](css/28-16-4/README.zh-CN.md)同时达到最大校验重量 **14**、校验总重量 **152** 和重量四逻辑错误数 **1,423** 的下界。此时两侧必有九个共同的零和四元组。固定这一条件后，[穷举证明](css/28-16-4/lifting.zh-CN.md)给出理想读出下可纠正双错数的上界 **2,684 / 3,402**，参赛版也达到这一上界。

[32 比特证明](css/32-20-4/proof.zh-CN.md)覆盖物理比特数至多 32、逻辑比特数至少 20、码距至少 4 的二元 CSS 码，允许简并。三次幂构造与五次幂构造同时达到最大校验重量 **16**、校验总重量 **192** 和重量四逻辑错误数 **2,480** 的下界。达到这项逻辑错误下界就确定了全部重量分布。在理想读出下，两种构造都可以纠正 4,464 种双错中的 **3,534** 种，达到上界。

[33 比特码距三证明](css/33-21-3/proof.zh-CN.md)适用于物理比特数至多 33、逻辑比特数至少 21、码距至少 3 的二元 CSS 码，允许简并。最大校验重量至少为 **12**。在这个重量上限下，校验总重量至少为 **144**，重量三逻辑错误至少有 **196** 种。选定版同时取到三个界，在理想读出下能纠正 4,752 种双错中的 **2,367** 种。固定这十二条校验，在 17 个容量为二的单位三角格站点上，理想布局达到最大校验直径下界 $\sqrt{13}$。

[34 比特码距三证明](css/34-22-3/proof.zh-CN.md)给出最大校验重量的下界 **13**，并列出总重量从 150 到 156 时最少的重量三逻辑错误数。选定版用 34 个物理比特编码 22 个逻辑比特，达到 **196** 种重量三逻辑错误，理想读出下可纠正 5,049 种双错中的 **2,569** 种。

[35 比特码距三证明](css/35-23-3/proof.zh-CN.md)给出了最大校验重量的下界 **13**。在这个上限下，独立校验总重量为 **156**，重量三逻辑错误至少有 **232** 种。选定码达到这些界，理想读出下可纠正 5,355 种双错中的 **2,541** 种。

[36 比特码距三证明](css/36-24-3/proof.zh-CN.md)给出了最大校验重量的下界 **14**。在这个上限下，独立校验总重量从 162 到 168 的七个点均有达到最小重量三逻辑错误数的矩阵。选定码的码率为 **2/3**，有 **240** 种重量三逻辑错误，理想读出下能纠正 5,670 种双错中的 **2,713** 种。

[37 比特码距三证明](css/37-25-3/proof.zh-CN.md)给出了最大校验重量的下界 **14**。在这个上限下，十二条独立校验的总重量为 **168**，重量三逻辑错误至少有 **274** 种。选定版达到这些界，理想读出下可纠正 5,994 种双错中的 **2,704** 种。先安排六边形的对角比特，再优化最近邻连通性，能在 19 个容量为二的单位三角格站点上达到固定校验的理想直径下界。

[38 比特证明](css/38-26-3/proof.zh-CN.md)给出最大校验重量的下界 **15**。在此上限下，枚举 172,230 个单侧列集得到至少 **280** 种重量三逻辑错误。选定版达到这两个界，理想读出下可纠正 6,327 种双错中的 **2,895** 种。对固定的十二条校验和 19 个双占单位三角格站点，达到最小直径的站点集合在平移意义下唯一。

[39 比特证明](css/39-27-3/proof.zh-CN.md)表明最大校验重量至少为 **15**。在这一上限下，删去两个互补三元标签后，每侧恰有 161 个零和三元组。选定版达到 **322** 种重量三逻辑错误的下界，理想读出下能纠正 6,669 种双错中的 **2,874** 种。把单占站点安排在六边形外端后，20 个站点的理想最大校验直径仍为 $\sqrt{13}$。

[40 比特证明](css/40-28-3/proof.zh-CN.md)给出最大校验重量下界 **16**。在这一上限下，选定版达到 **334** 种重量三逻辑错误的下界，理想读出下能纠正 **7,020 种双错中的 2,999 种**。二十个站点均为双占，理想三角格最大校验直径仍为 $\sqrt{13}$。

[41 比特证明](css/41-29-3/proof.zh-CN.md)表明最大校验重上限 **16** 唯一确定每侧的列集。两侧各有 185 个零和三元组，选定匹配让两组支撑互不相交，达到 **370** 种重量三逻辑错误的下界。双层布局扩展到 21 个站点，理想三角格最大校验直径仍为 $\sqrt{13}$。

[42 比特证明](css/42-30-3/proof.zh-CN.md)表明最大校验重至少为 **17**。在这一上限下，1,237 个可行列集中只有 45 个达到最少的 194 个零和三元组。选定版有 **388** 种重量三逻辑错误，填满 21 个双层站点后，理想三角格最大校验直径为 $\sqrt{13}$。

[43 比特证明](css/43-31-3/proof.zh-CN.md)给出最大校验重量下界 **18**。在这一上限下，321,886 个单侧列集中有 1,460 个达到最少的 203 个零和三元组。选定版达到 **406** 个重量三逻辑错误的下界。先给外围 12 个站点分配列，再匹配内部列，增加第 22 个站点后仍可保持理想三角格直径 $\sqrt{13}$。

[44 比特证明](css/44-32-3/proof.zh-CN.md)给出最大校验重量下界 **18**。在这个上限下，每侧只有 15 种列集，各有 225 个零和三元组。通过成组交换校验矩阵的列，保持两侧三元组互不重叠，紧凑布局中可纠正的双错从 3,252 种增至 **3,276** 种。

[45 比特证明](css/45-33-3/proof.zh-CN.md)给出最大校验重量下界 **19**。在这个上限下，10,855 个单侧列集中有 210 个达到最少的 235 个零和三元组。两侧独立安排外围，再求解同站两列的顺序，能在增加第 23 个站点后保持理想直径 $\sqrt{13}$，并达到 **470** 个重量三逻辑错误的下界。

[46 比特证明](css/46-34-3/proof.zh-CN.md)给出最大校验重量下界 **20**。在这个上限下，924,293 个单侧列集中有 270 个达到最少的 246 个零和三元组。选定版达到 **492** 个重量三逻辑错误的下界，并在 23 个双占站的单位三角格上达到最小校验直径 $\sqrt{13}$。

[47 比特证明](css/47-35-3/proof.zh-CN.md)把最大校验重量为 20 的列集归为两类。选定版达到 **538** 个重量三逻辑错误的下界，可纠正 3,541 种双错。对 23 个双占站和一个单占站，枚举排除了 2,901 种更紧凑的摆法，单位三角格最小校验直径为 **4**。

[48 比特证明](css/48-36-3/proof.zh-CN.md)枚举了最大校验重量 21 下的 19,025 个列集。选定版达到 **566** 个重量三逻辑错误的下界，可纠正 3,641 种双错误。24 个双占站的单位三角格上，最大校验直径达到下界 **4**。

[49 比特证明](css/49-37-3/proof.zh-CN.md)枚举了最大校验重量 22 下的 708,845 个列集。选定版达到 **598** 个重量三逻辑错误的下界，可纠正 3,688 种双错误。在此条件下，稳定子重量分布给出的重量四错误下界为 7,928，实测为 8,165。

[50 比特证明](css/50-38-3/proof.zh-CN.md)把最大校验重量 22 下的列集归为六边形与两个三角形。选定版达到 **648** 个重量三逻辑错误的下界，可纠正 3,641 种双错误。达到这两项重量下界时，重量四逻辑错误至少有 8,656 种，实测为 8,977。

[51 比特证明](css/51-39-3/proof.zh-CN.md)把最大行重 23 下的 8,317 个列集筛至 450 个极值集合。选定版同时达到行重和重量三逻辑错误数的下界，重量三为 **682**，重量四为 9,584，可纠正 3,766 种双错误。相同条件下重量四至少有 9,341 种，双错纠正数至多为 3,930。

[52 比特证明](css/52-40-3/proof.zh-CN.md)枚举 160,309 个标号集合，证明最大校验重量至少为 24，在此上限下重量三逻辑错误至少有 **720** 种。选定版达到两项下界，能纠正 3,842 种双错。重量四下界为 10,179，选定版为 10,387，备选版为 10,355。

[53 比特证明](css/53-41-3/proof.zh-CN.md)给出最大校验重量 24 和该上限下重量三逻辑错误数 **770** 的两个最小值。选定版纠正 3,816 种双错，无桥布局的本地几何分为 0.019284947。重量四下界为 11,063，选定版为 11,258，备选版为 11,219。

[54 比特证明](css/54-42-3/proof.zh-CN.md)给出最大校验重量 25 和该上限下重量三逻辑错误数 **812** 的两个最小值。选定版可纠正 3,849 种双错，无桥布局的本地几何分为 0.019389822。两侧为 B 型时重量四下界为 11,906，选定版为 12,176，另有 12,134 的备选版。

[55 比特证明](css/55-43-3/proof.zh-CN.md)给出最大校验重量 26 和该上限下重量三逻辑错误数 **858** 的两个最小值。选定版可纠正 3,874 种双错，无桥布局的本地几何分为 0.019490158。两侧为 E 型时重量四下界为 12,885，选定版为 13,144，另有 13,099 的紧凑备选版。

[56 比特证明](css/56-44-3/proof.zh-CN.md)给出最大校验重量 26 和该上限下重量三逻辑错误数 **910** 的两个最小值。选定版可纠正 3,884 种双错，无桥布局的本地几何分为 0.019587285。重量四下界为 13,910，选定版为 14,185，另有 14,125 的紧凑备选版。

[57 比特证明](css/57-45-3/proof.zh-CN.md)给出最大校验重量 27 和该上限下重量三逻辑错误数 **960** 的两个最小值。选定版有 15,190 种重量四逻辑错误，可纠正 3,912 种双错。紧凑备选版将重量四减少到 15,147，少纠正 18 种双错。

[17 比特证明](css/17-7-3/proof.zh-CN.md)、[18 比特证明](css/18-8-3/proof.zh-CN.md)、[19 比特证明](css/19-9-3/proof.zh-CN.md)、[20 比特码距三证明](css/20-10-3/proof.zh-CN.md)、[21 比特证明](css/21-11-3/proof.zh-CN.md)、[22 比特证明](css/22-12-3/proof.zh-CN.md)、[23 比特证明](css/23-13-3/README.zh-CN.md)、[24 比特证明](css/24-14-3/README.zh-CN.md)、[25 比特证明](css/25-15-3/proof.md)、[26 比特证明](css/26-16-3/proof.md)、[27 比特证明](css/27-17-3/note.md)、[28 比特证明](css/28-18-3/evidence/submission-note.md)、[29 比特证明](css/29-19-3/evidence/submission-note.md)和 [30 比特证明](css/30-20-3/evidence/submission-note.md)给出了最大校验重量的紧下界。每条结论适用于物理比特数不超过该行、逻辑比特数不少于该行、码距至少为三的二元 CSS 码，允许简并。在对应的校验重量上限下，17 比特五版、18 比特六版、19 至 24 比特各三版、25 和 26 比特备选版、30 比特选定版和连通版分别达到了 **36**、**56**、**62**、**80**、**88**、**100**、**122**、**136**、**160**、**180** 和 **280** 的重量三逻辑错误下界。这里逐个计算物理 Pauli 算符，忽略整体相位，排除稳定子。

[17 比特码](css/17-7-3/README.zh-CN.md)在最大校验重量 7、重量三逻辑数 36 的条件下，重量四逻辑数最少为 **228**。参赛版和较宽版均达到这一界。参赛版在两空位六边形、最近邻连通和校验直径不超过 3 个格距的限制下达到双错恢复上限 **710**。放宽直径后，较宽版达到相同代数条件下的上限 **713**。

[18 比特码](css/18-8-3/README.zh-CN.md)在最大校验重量 7、重量三逻辑数 56 的条件下，重量四逻辑数最少为 **278**，可纠正的双错最多为 **688** 种，两项由不同的码达到。若限定为半径 2 的三角格六边形删去一个点、各校验通过最近邻连通且直径不超过 3 个格距，则重量四逻辑数至少为 **288**。参赛版达到这一条件下界。

[19 比特码](css/19-9-3/README.zh-CN.md)在最大校验重量 8、重量三逻辑 Pauli 数 62 的条件下，重量四逻辑 Pauli 数的紧下界为 **358**。两版连通设计都达到该下界。选定版可纠正 759 种双错，备选版可纠正 755 种，但少 14 条桥边。

[20 比特码](css/20-10-3/README.zh-CN.md)在最大校验重量 8、重量三逻辑 Pauli 数 80 时，重量四逻辑 Pauli 数至少为 **451**。两个连通版本都达到这个下界，可纠正的双错分别为 761 和 757 种。指定解码表和理想综合征测量下，选定版在整个退极化概率区间 $0<p<3/4$ 内优于初版和备选版。

[21 比特码](css/21-11-3/README.zh-CN.md)的三版几何分相同。选定版将可纠正的双错从 797 种提高到 826 种，并使十行校验都能沿最近邻连通。备选版将桥边数从选定版的 38 条降到 24 条，可纠正的双错相应减少 10 种。

22 比特码在最大校验重量 10 和重量三逻辑 Pauli 数 100 同时取等的条件下，还达到重量四逻辑 Pauli 数的紧下界 **685**。两个连通设计的稳定子重量枚举式相同，能纠正的双错分别为 889 和 887 种。[三版比较](css/22-12-3/README.zh-CN.md)给出完整数据。

重量三逻辑错误更少，解码表现未必更好。假设综合征测量无误，使用各自的解码表，26 比特上榜版在 2,925 种双错中能纠正 913 种，备选版能纠正 902 种。27 比特选定版和紧凑版都能纠正 3,159 种双错中的 928 种。我们选择了重量三逻辑错误少 5 个的版本，几何分相应降低约 0.037%。[三版比较](css/27-17-3/README.zh-CN.md)给出了退极化噪声下失败率的精确比较。平面布局来自数值搜索，尚无全局最优性证明。

## 一键复核

使用 Python 3.10 或更高版本，在仓库根目录运行下列命令。默认只用标准库，请保留断言。

```sh
python -B scripts/check_all.py
```

[统一脚本](scripts/check_all.py)先核对 25 至 28 比特的 14 份 CSS 研究布局，对应 13 组不同的有序校验矩阵。另从初始坐标重建 [28 比特参赛布局](css/28-18-3/layout/README.md)。25 比特原布局与紧凑布局共用矩阵。矩阵表示不同仍有可能是等价码。[26 比特其他矩阵](css/26-16-3/variants/README.md)和 [27 比特其他矩阵](css/27-17-3/variants/README.md)各保留每组矩阵的代表布局。脚本输出重量至多二的错误覆盖的综合征数 B、最大校验直径 r 和这些单层布局的几何分 $g=4kd^2/(nr^4)$，随后执行各目录的复核脚本，包括 17 至 24 比特的二十九个码距三版本、20、22、24 和 26 比特各五个码距四版本、28 和 32 比特各六份码距四设计、29 和 30 比特双层布局，以及 33 至 43 比特各七份、44 比特九份、45 至 57 比特各十份码距三设计。[重放布局优化](css/27-17-3/layout/README.md)及重跑外部求解器需另装依赖。

## 来源与署名

引用时请使用 [CITATION.cff](CITATION.cff) 并注明提交号和对应目录。引用竞赛结果时请另附官网记录与 PR。[25 比特原仓库](https://github.com/fykuang02/css-25-15-3/tree/7f19fa3c389696756b65bb2234cebebf82cd96b0)保留原有引用地址。竞赛规则与验证工具见 [QEC Challenge](https://github.com/unitaryfoundation/qldpc-challenge)。研究、代码和文档使用 Codex 中的 GPT-6 辅助完成。
