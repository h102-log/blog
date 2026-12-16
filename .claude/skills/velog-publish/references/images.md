# 썸네일과 본문 그림 만들기

`CLAUDE.md`에서 옮겨 온 PNG 추출 방법이다. 원고를 쓰다가 본문 그림만 뽑을 때도 이 파일을 본다.

## 썸네일

`images/src/01-thumbnail.html`(1200×630)을 `<편 번호>-thumbnail.html`로 복사해 라벨, 제목, 부제와 오른쪽 아래 번호만 바꾸면 같은 톤이 된다. 폰트는 시스템에 설치된 Noto Sans KR이다. PNG는 이렇게 뽑는다.

```powershell
$n = "02"   # 편 번호
$chrome = "C:\Program Files\Google\Chrome\Application\chrome.exe"
Start-Process -FilePath $chrome -Wait -WindowStyle Hidden -ArgumentList @(
  "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1",
  "--user-data-dir=`"$env:TEMP\velog-thumb`"", "--window-size=1200,630", "--virtual-time-budget=3000",
  "--screenshot=`"C:\Users\bhy99\blog\images\$n-thumbnail.png`"",
  "file:///C:/Users/bhy99/blog/images/src/$n-thumbnail.html")
```

`--user-data-dir`를 따로 주는 이유는 사용자가 켜 둔 크롬과 섞이지 않게 하기 위해서다.

## 본문 그림

`images/src/01-agent-skill.html`처럼 레이아웃 폭 720px, 글자 19px 이상으로 만들고, 썸네일과 같은 명령에서 `--force-device-scale-factor=2`와 그림 크기로 바꿔 뽑는다.

## 프로필

`images/src/profile.html`을 창 크기 `512,512`로 뽑아 `images/profile.png`로 둔다.
