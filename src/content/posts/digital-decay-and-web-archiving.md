---
title: "當連結變成 404：數位衰退（Digital Decay）與我們的記憶保衛戰"
pubDate: 2026-06-29
description: "探討數位衰退帶來的資料遺失危機，並介紹 ArchiveTeam Warrior, ArchiveBox 等工具，教你如何參與這場網路歷史的搶救行動。"
tags: ["tech", "web-archiving", "digital-preservation", "idle-computing"]
---

![封面圖：搶救消失的網頁資料](/images/digital-decay-cover.png)

*（本篇為「貢獻閒置資源」系列第二期。上一篇討論[物理與醫學運算](/posts/idle-computing/)，本篇專注於網路歷史保存。）*

網址會過期。當站長停止續費伺服器，託管在上面的早期部落格文章、絕版軟體教學，或是經典論壇的討論記錄，就會變成 404 錯誤。

## 正在消失的網路歷史 (Digital Decay)

2026 年 3 月，New Design Congress 的 Cade Diehm 發表文章《當伺服器變暗，誰會記得我們？》(Who Will Remember Us When The Servers Go Dark?)，點出網路基礎建設的脆弱性。

數據印證了這個趨勢。Pew Research Center 2024 年的報告《當線上內容消失》指出，2013 年存在的網頁中，38% 已無法連線 (Link Rot)。維基百科的參考文獻也有 54% 包含死連結。

資料消失的風險促成了大規模搶救行動。2025 年 8 月 Google 宣布關閉 goo.gl 短網址服務，ArchiveTeam 隨即啟動專案，在服務關閉前備份了 37.5 億個 goo.gl 連結。同年初，當美國聯邦政府網站資料面臨消失風險時，資料保存者也發起了類似的備份行動。

作為熟悉 WARC (Web ARChive) 格式的使用者，我清楚獨立網站與早期社群資源缺乏商業備援機制。免費空間倒閉或論壇關站，會直接抹除這部分網路文化。

本文介紹 ArchiveTeam Warrior、ArchiveBox 與 pywb 的運作方式，說明如何使用個人設備參與網路資料保存。

## 1. ArchiveTeam Warrior

當大型網站宣布關閉，[ArchiveTeam](https://archiveteam.org/) 會發起備份任務。這是一個由程式開發者與檔案管理員組成的志願者組織。

他們提供名為 **ArchiveTeam Warrior** 的 Docker 容器。部署後，容器會連接 ArchiveTeam 的 Tracker 伺服器領取任務，並使用你的網路頻寬下載即將關閉的網站內容。系統打包這些檔案後，會自動上傳至 Internet Archive (網際網路檔案館)。

這項工具將個人閒置頻寬轉化為分散式網路爬蟲，在網站伺服器關閉前搶救公開資料。

### 部署方式 (ArchiveTeam Warrior)

使用 Docker Compose 啟動 ArchiveTeam Warrior 是最便捷的方式：

```yaml
services:
  warrior:
    image: atdr.meo.ws/archiveteam/warrior-dockerfile
    container_name: archiveteam-warrior
    restart: unless-stopped
    ports:
      - "8001:8001"
    environment:
      - DOWNLOADER=your_nickname_here  # 替換為你的暱稱
      - SELECTED_PROJECT=auto          # 'auto' 會自動選擇最急迫的專案
```

將上述內容存為 `docker-compose.yml` 後，執行 `docker compose up -d` 即可在背景啟動。啟動後可透過瀏覽器造訪 `http://localhost:8001` 進入網頁管理介面。

## 2. ArchiveBox 與 pywb

Internet Archive 的「Save Page Now」功能有時會因為佇列過長或網站的防爬蟲機制而失效。**ArchiveBox** 提供自架存檔方案，讓你管理個人的備份資料。

[ArchiveBox](https://archivebox.io/) 會擷取目標網頁的 HTML 原始碼，產生 PDF、PNG 與標準的 **WARC** 檔案格式。使用者可以撰寫腳本，將劇情考據或技術論壇教學直接封存到本地硬碟。

### 部署方式 (ArchiveBox)

官方推薦使用 Docker Compose 進行安裝與管理：

```bash
mkdir archivebox && cd archivebox
curl -O https://raw.githubusercontent.com/ArchiveBox/ArchiveBox/master/docker-compose.yml
docker-compose run archivebox init --setup
docker-compose up -d
```

服務啟動後，預設可透過 `http://localhost:8000` 存取管理介面，輸入初始化時建立的帳號密碼即可開始封存網頁。

### pywb

儲存 WARC 檔案後，需要工具解析內容。**pywb (Python Wayback)** 提供這個功能。

pywb 讀取 WARC 檔案並在本地端建立伺服器環境。它處理網頁請求，從 WARC 檔案中提取對應的圖片、CSS 和 HTML。這讓瀏覽器能正確渲染封存的網頁，呈現備份當時的版面。

## 3. Kiwix 與 Zimfarm

網路基礎設施並非全球普及。對於處於網路審查區域、偏遠地區或是海上航行的船隻而言，無法直接連線至維基百科等線上知識庫。

**Kiwix** 是一個開源的離線瀏覽器專案，專門讀取高壓縮比的 `.zim` 檔案格式。這項技術讓使用者能將完整的維基百科、古騰堡計畫書籍或 TED 演講儲存在 USB 隨身碟中，在無網路環境下瀏覽。

將數百 GB、包含數百萬條目的線上百科打包為單一的 `.zim` 壓縮檔，需要極高的運算資源。這正是 **Zimfarm** 解決的問題。Zimfarm 是一個分散式任務分配中心，將資料壓縮工作切割並分發給全球志願者的伺服器。當設備執行 Zimfarm 節點時，即是提供 CPU 與記憶體，協助將人類知識庫轉換為離線版本，供網路受限地區使用。

### 部署方式 (Zimfarm Worker)

成為 Zimfarm 節點（Worker）的硬體門檻較高。官方建議設備需要至少 2GB 記憶體、3 個 CPU 核心，並具備穩定的高頻寬網路。

Zimfarm Worker 本身透過 Docker 容器執行。設定前需要透過 SSH 金鑰向官方註冊帳號，獲得授權後，使用官方腳本部署：

```bash
wget -O /usr/local/bin/zimfarm https://raw.githubusercontent.com/openzim/zimfarm/master/worker/contrib/zimfarm.sh
chmod +x /usr/local/bin/zimfarm
# 依據官方文檔指示，載入認證金鑰後啟動服務
```

## 結語：選擇適合你的參與方式

延續[上一篇](/posts/idle-computing/)提到的 **The Good Karma Kit**，如果你擁有家用 NAS 或 24 小時運作的伺服器，透過單一的 `docker-compose.yml` 即可同時部署 ArchiveWarrior、ArchiveBox 或 Zimfarm。你只需下載設定檔，並依據硬體資源將不必要的服務註解關閉，就能建立個人的公益運算節點。

對於使用一般家用電腦的讀者，持續運行 Zimfarm 這類高耗能的壓縮任務可能不符合效益。在這種情況下，選擇性地安裝個別專案會是更好的作法。例如：在得知某個常去的論壇即將關閉時，單獨啟動 ArchiveTeam Warrior 協助抓取；或是利用 ArchiveBox 將珍藏的網頁資料儲存為本地 WARC 檔案。

保存數位歷史不一定要依賴大型機構。透過出借閒置頻寬與算力，或是建立個人的資料備份，每個人都能為保護網路文化與知識傳遞盡一份心力。
