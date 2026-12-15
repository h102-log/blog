# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## 이 폴더의 역할

벨로그 블로그 **https://velog.io/@baeheeyeol** 에 연재하는 5편짜리 시리즈의 원고 작업 공간이다. 시리즈는 익숙하지 않은 타깃 언어로 레거시 웹 서비스를 옮기면서 코드 작성을 AI 코딩 에이전트(Claude Code)에 맡긴 경험을 다룬다. 코드 저장소가 아니어서 빌드, 테스트, git이 없다. 결과물은 벨로그에 붙여넣는 마크다운 원고와 업로드용 이미지다.

- `01`~`05-*.md`가 편별 원고(1~4편, 마무리편)다. 어느 편이든 쓰기 전에 `00-시리즈-개요.md`를 먼저 읽는다. 시리즈 방향, 편 사이 연결, 공통 작성 규칙, 발행 전 공통 점검이 거기에 있다.
- `_private/마스킹-기준표.md`는 원본 키워드를 공개용 표현으로 바꾸는 표이고, 공개 범위를 정한 기록도 여기 있다. 내용을 어디에도 발행하거나 붙여넣지 않는다.
- `Untitled-2.md`는 원본 기획서 v1.0이다. 손대지 않는다.
- `images/`에는 업로드한 PNG가, `images/src/`에는 그 디자인 원본 HTML이 있다.

## 편 파일의 구조

편 파일 맨 위에는 `# [작성 메모 · 벨로그에 붙여넣지 않음]` 블록이 있고, `---` 줄로 본문과 나뉜다. 벨로그 본문은 **줄 맨 앞에 오는 첫 `## ` 제목부터 파일 끝까지**다. 01~04는 `## 들어가며`로, 마무리편(05)은 지금 `## 돌아보며: …`로 시작한다. 아래 명령은 모두 이 경계로 본문을 자르므로 작성 메모 안에는 `## ` 제목을 쓰지 않는다. 1편 메모처럼 줄 중간에 `## 들어가며`가 적혀 있기도 하니 반드시 줄 맨 앞(`^`)을 기준으로 자른다.

1편 인터뷰 중에 나온 2편 몫의 사실(변환 계획서, 검증 Agent의 호출 방식과 확인 항목, 골든셋의 한계 등)은 1편 메모의 '다른 편으로 넘길 재료'에 모아 두었다가, 2026-12-15에 2편 파일의 재료로 옮겼다.

## 1편에서 확정한 결정 (모든 편에 적용)

1편 작성 메모의 결정 사항과 `_private/마스킹-기준표.md`의 '공개 범위 결정'에 기록되어 있다. `00-시리즈-개요.md`의 공통 작성 규칙에 더해 지킨다.

- **스택 이름은 비공개, 예시 코드는 Java → Python 각색.** 본문에는 '기존 레거시 웹 스택 / 타깃 웹 스택'만 쓰고, 1편 들어가며에 "구체적인 스택은 이 시리즈에서 밝히지 않는다"고 적었다. 예시 코드는 처음엔 의사 코드로 썼는데, 사용자가 너무 부실해 보인다고 판단해 2026-12-14부터 Java → Python(뷰 템플릿은 JSP → Jinja2)의 실제 문법으로 그럴듯하게 새로 쓴다. 예시 앞에는 "이해하기 쉽게 ~로 새로 썼다"처럼 각색한 예시임을 밝힌다. 화면·테이블·필드는 여전히 가상으로 만든다. 실제 스택이 무엇인지는 본문·메모·재료 어디에도 적지 않는다.
- **도구명은 공개.** Claude Code와 Agent(서브에이전트)·Skill 용어를 그대로 쓴다.
- **문체는 `~다` 체 1인칭 회고.**

## 원고 쓰는 방식

원고는 사용자를 인터뷰해서 채운다. 섹션 순서대로 질문을 몇 개씩 묶고 질문마다 예시 답을 붙이면, 사용자는 짧게 답하거나 예시를 고른다. 공개 범위, 제목처럼 고르는 결정은 선택지로 묻는다. 답을 받을 때마다 그 섹션을 바로 본문으로 쓰고, 사용자가 말하지 않은 해석을 덧붙인 문장은 따로 짚어 확인받는다. 답에는 실제 스택명이나 조직 단서(예: "운영 담당자에게 인계")가 섞여 나오니 일반화해서 옮긴다.

## 발행 전 점검

```bash
f="02-병렬-변환과-검증-비용.md"
# 본문에 남은 재료·채울 것·체크박스: 출력이 없어야 한다
awk '/^## /{p=1} p' "$f" | grep -nE '\*\*재료|채울 것|^- \[[ x]\]'
# 본문 분량 (공백 포함 글자 수)
awk '/^## /{p=1} p' "$f" | LC_ALL=C.UTF-8 wc -m
```

마스킹은 사용자에게 들은 실제 스택명과 조직 단서로 본문을 검색해 하나도 없음을 확인한다. 각색 예시용으로 쓰기로 한 Java·Python·JSP·Jinja2는 이 검색에서 빼고 본다. 검색어는 파일에 남기지 않는다. `00-시리즈-개요.md`의 '발행 전 공통 점검'도 함께 본다.

텍스트 도식과 본문 그림은 모바일 폭을 기준으로 만든다. 2026-12-14에 재 보니 벨로그 모바일(화면 폭 360px)의 코드 블록은 글자가 12px이고 한 줄에 304px까지 들어간다(390px 화면이면 334px). 기기마다 글꼴이 달라 폭이 조금씩 변하니, 도식 한 줄은 270px 안팎에서 끊는다. 1편 마치며 도식에서 가장 긴 줄 "↓ 골든셋 기준 규칙 준수, 오류, 누락 확인"이 266px이다. 코드 예시는 가로 스크롤을 허용한다. 본문 그림은 `images/src/01-agent-skill.html`처럼 레이아웃 폭 720px, 글자 19px 이상으로 만들고, 썸네일과 같은 명령에서 `--force-device-scale-factor=2`와 그림 크기로 바꿔 뽑는다.

## 벨로그 발행 (Claude in Chrome)

- 본문은 키보드로 치지 않고 클립보드로 붙여넣는다. 1편은 이 방법으로 원고가 한 글자도 다르지 않게 들어갔다.

  ```powershell
  $t = Get-Content -Raw -Encoding UTF8 "C:\Users\bhy99\blog\<편 파일>.md"
  Set-Clipboard -Value $t.Substring([regex]::Match($t, '(?m)^## ').Index)
  ```

  본문 칸을 클릭하고 `ctrl+v`로 붙여넣은 뒤, `document.querySelector('.CodeMirror').CodeMirror.getValue().length`가 위 `wc -m` 글자 수와 같은지 확인한다.
- 제목은 제목 칸에 따로 넣는다. 태그는 입력하고 Enter를 눌러 하나씩 등록한다. 등록된 태그를 클릭하면 삭제된다.
- '출간하기'(발행된 글에서는 '수정하기')를 누르면 설정 화면이 먼저 열린다. 거기에 기본으로 들어가는 소개글은 본문 앞부분을 150자에서 자른 것이라 문장 중간에서 끊기니, 요약 문장으로 바꿔 넣는다.
- 발행된 글은 `https://velog.io/write?id=<글 id>`에서 고친다. 발행된 글에서 '임시저장'이 어떻게 동작하는지는 확인하지 않았으니 누르지 않는다.
- 발행된 글을 고칠 때는 덮어쓰기 전에 편집기 본문이 마지막으로 발행한 원고와 같은지 해시로 확인한다. 벨로그에서 직접 고친 부분이 있으면 덮어쓸 때 사라지기 때문이다. 같으면 본문 칸을 클릭하고 `ctrl+a`, `ctrl+v`로 전체를 바꾼다. 1편을 고칠 때(2026-12-14) '수정하기' 설정 화면에서는 기존 소개글·썸네일·URL이 그대로 유지됐다.
- 본문 그림은 편집기 툴바의 그림 버튼(H1~H4 다음 열 번째 아이콘)으로 올리고, 썸네일과 같은 파일 입력 칸 방식을 쓴다. 올리면 커서 자리에 `![](https://velog.velcdn.com/images/...)`가 들어가니, 커서를 문서 끝에 두고 올린 뒤 그 주소를 원고의 그림 경로에 옮기고 본문 전체를 다시 붙여넣는다.
- 썸네일·프로필의 업로드 버튼은 누를 때마다 파일 입력 칸을 새로 만들어 네이티브 파일 선택 창을 여는데, 그 창은 조작할 수 없다. 버튼을 누르기 전에 아래 코드를 `javascript_tool`로 실행해 두면 선택 창 대신 입력 칸이 페이지에 붙는다. 그다음 버튼을 누르고, `find`로 `claude-upload-target` 입력 칸을 찾아 `file_upload`로 이 폴더 안의 파일을 넣는다.

  ```js
  if (!window.__origClick) {
    window.__origClick = HTMLInputElement.prototype.click;
    HTMLInputElement.prototype.click = function () {
      if (this.type !== 'file') return window.__origClick.call(this);
      if (!this.isConnected) document.body.appendChild(this);
      this.setAttribute('aria-label', 'claude-upload-target');
      Object.assign(this.style, { position: 'fixed', top: '0', left: '0', width: '120px', height: '24px', opacity: '0.01', zIndex: '99999' });
    };
  }
  ```

  업로드가 끝나면 되돌린다.

  ```js
  if (window.__origClick) {
    HTMLInputElement.prototype.click = window.__origClick;
    delete window.__origClick;
  }
  document.querySelectorAll('input[aria-label="claude-upload-target"]').forEach(e => e.remove());
  ```

## 썸네일 만들기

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

`--user-data-dir`를 따로 주는 이유는 사용자가 켜 둔 크롬과 섞이지 않게 하기 위해서다. 프로필은 `images/src/profile.html`을 창 크기 `512,512`로 뽑아 `images/profile.png`로 둔다.

## 현재 상태

- 1편은 2026-12-14에 발행했고, 같은 날 썸네일을 넣었다. 주소는 https://velog.io/@baeheeyeol/AI에게-다-바꿔줘-대신-파일럿-한-화면과-골든셋부터-만든-이유 이고, 편집 주소는 https://velog.io/write?id=c8992bd8-0dc7-4626-bb04-46162a74f762 이다.
- 같은 날 외부 리뷰를 받아 1편 원고를 고치고 발행본에도 반영했다(무엇을 바꿨는지는 1편 작성 메모의 '리뷰 반영'). 관계도 `images/01-agent-skill.png`는 벨로그에 올렸고, 원고의 그림 경로도 그 주소로 바꿔 두었다.
- 시리즈는 아직 지정하지 않았다. 시리즈명(`00-시리즈-개요.md`의 안 A·B·C)을 정하면 1편을 글 수정에서 그 시리즈에 넣고, 썸네일 라벨의 임시 이름 "AI 마이그레이션 기록"도 맞춘다.
- 1편 본문이 뒤 편으로 미룬 이야기는 세 갈래다. 변환 계획서로 Agent를 병렬로 돌린 과정과 검증 Agent의 실제 활용·검증 비용은 2편, 명세가 확정되지 않은 구간은 4편, 요청 처리 계층을 추가한 판단의 회고는 마무리편이다. 그 편을 쓸 때 실제로 다루는지 확인한다. 2편은 앞의 두 갈래를 다뤘다.
- 2편은 2026-12-15에 인터뷰로 초안을 썼고, 제목은 "변환은 금방 끝났고, 시간은 검증에서 갔다"로 정했다. 인터뷰 중 코드맵 이야기가 커져 3편(`03-코드맵-메뉴-이름에서-필요한-줄까지.md`)으로 분리했고, 기존 3편과 마무리편은 파일 번호를 04·05로 밀었다. 3편 파일에는 아직 재료와 채울 것만 있다.
