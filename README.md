# Gorani Documentation

GitHub Pages에서 Gorani 프로젝트들의 DocC 및 Dokka API 문서를 배포하는 저장소입니다.

## Site

- https://docs.gorani.me

## Documentation

- [LaunchingView](https://docs.gorani.me/LaunchingView/documentation/launchingview/)
- [LaunchingService](https://docs.gorani.me/LaunchingService/documentation/launchingservice/)
- [LaunchingService Android](https://docs.gorani.me/LaunchingService-Android/)
- [KoreanLunarSolarConverter](https://docs.gorani.me/KoreanLunarSolarConverter/documentation/koreanlunarsolarconverter/)
- [JailbreakDetector](https://docs.gorani.me/JailbreakDetector/documentation/jailbreakdetector/)
- [MaterialDesignColor](https://docs.gorani.me/MaterialDesignColor/documentation/materialdesigncolorcore/)
- [AnimateNumberText](https://docs.gorani.me/AnimateNumberText/documentation/animatenumbertext/)
- [KoreanKeyboardCore](https://docs.gorani.me/KoreanKeyboardCore/documentation/koreankeyboardcore/)
- [AppIconChanger](https://docs.gorani.me/AppIconChanger/documentation/appiconchanger/)
- [LocaleSupport](https://docs.gorani.me/LocaleSupport/documentation/localesupport/)
- [OverflowMenuView](https://docs.gorani.me/OverflowMenuView/documentation/overflowmenuui/)
- [ShimmerUI](https://docs.gorani.me/ShimmerUI/documentation/shimmerui/)
- [RecordsCalendarUI](https://docs.gorani.me/RecordsCalendarUI/documentation/recordscalendarui/)
- [BlobBackgroundView](https://docs.gorani.me/BlobBackgroundView/documentation/blobbackgroundview/)
- [MailComposeView](https://docs.gorani.me/MailComposeView/documentation/mailcomposeview/)
- [WidgetGuideView](https://docs.gorani.me/WidgetGuideView/documentation/widgetguideview/)
- [GoogleStyleSwiftUI](https://docs.gorani.me/GoogleStyleSwiftUI/documentation/googlestyleswiftui/)
- [CurvedLabel](https://docs.gorani.me/CurvedLabel/documentation/curvedlabel/)

## Structure

각 프로젝트 문서는 저장소 루트의 프로젝트명 폴더 아래에 배포합니다.

```text
.
|-- index.html
|-- LaunchingView/
|   |-- documentation/
|   |-- data/
|   |-- css/
|   `-- js/
|-- LaunchingService/
|   |-- documentation/
|   |-- data/
|   |-- css/
|   `-- js/
|-- LaunchingService-Android/
|   |-- index.html
|   |-- scripts/
|   |-- styles/
|   `-- images/
|-- KoreanLunarSolarConverter/
|   |-- documentation/
|   |-- data/
|   |-- css/
|   `-- js/
|-- JailbreakDetector/
|   |-- documentation/
|   |-- data/
|   |-- css/
|   `-- js/
|-- MaterialDesignColor/
|   |-- documentation/
|   |-- data/
|   |-- css/
|   `-- js/
|-- AnimateNumberText/
|   |-- documentation/
|   |-- data/
|   |-- css/
|   `-- js/
|-- KoreanKeyboardCore/
|   |-- documentation/
|   |-- data/
|   |-- css/
|   `-- js/
|-- AppIconChanger/
|   |-- documentation/
|   |-- data/
|   |-- css/
|   `-- js/
|-- LocaleSupport/
|   |-- documentation/
|   |-- data/
|   |-- css/
|   `-- js/
|-- OverflowMenuView/
|   |-- documentation/
|   |-- data/
|   |-- css/
|   `-- js/
|-- ShimmerUI/
|   |-- documentation/
|   |-- data/
|   |-- css/
|   `-- js/
|-- RecordsCalendarUI/
|   |-- documentation/
|   |-- data/
|   |-- css/
|   `-- js/
|-- BlobBackgroundView/
|   |-- documentation/
|   |-- data/
|   |-- css/
|   `-- js/
|-- MailComposeView/
|   |-- documentation/
|   |-- data/
|   |-- css/
|   `-- js/
|-- WidgetGuideView/
|   |-- documentation/
|   |-- data/
|   |-- css/
|   `-- js/
|-- GoogleStyleSwiftUI/
|   |-- documentation/
|   |-- data/
|   |-- css/
|   `-- js/
`-- CurvedLabel/
    |-- documentation/
    |-- data/
    |-- css/
    `-- js/
```

루트 `index.html`은 라이브러리 이름과 기능을 검색하고 Swift 및 Android 문서를 필터링할 수 있는 문서 허브입니다.

## 문서 링크 검증

`Documentation links` 워크플로는 `main` 대상 PR과 `main` 푸시에서 실행됩니다. GitHub Actions에서 수동 실행도 가능합니다.

- 루트 `index.html`의 `main` 내부 링크와 이 README의 `Documentation` 목록에 있는 인라인 링크를 검사합니다.
- 디렉터리 링크는 하위 `index.html`로 해석하고, Git 인덱스에 등록된 파일 경로와 대소문자까지 대조합니다. 외부 사이트 응답이나 문서 내부 앵커는 검사하지 않습니다.
- 문서 허브와 README의 진입 파일 경로를 양방향으로 비교합니다. 순서와 URL 표기가 달라도 같은 파일이면 일치합니다. 한쪽에만 있는 문서는 누락된 목록과 반대쪽 링크의 줄 번호를 표시합니다.
- 두 목록에서 모두 빠진 문서와 같은 경로의 중복 등록은 검사하지 않습니다.
- 오류가 나면 로그의 원본 파일과 줄 번호에서 링크를 수정하거나 누락된 문서 파일을 배포합니다.

로컬에서는 새 문서 파일과 삭제 내역을 스테이징한 다음 저장소 루트에서 Python 3.9 이상으로 실행합니다.

```sh
python3 .github/scripts/check_links.py
python3 -B -m unittest discover -s .github/scripts
```

## Notes

- `.nojekyll`을 유지해서 DocC와 Dokka의 정적 파일이 GitHub Pages에서 그대로 제공되게 합니다.
- Swift 패키지는 DocC로, Android 라이브러리는 Dokka로 문서를 생성하며 각 원본 저장소의 배포 워크플로가 이 저장소의 전용 폴더를 갱신합니다.
- 이 저장소는 문서 배포 전용이므로 `.reviewbot.yml`에서 코드 리뷰를 비활성화합니다.
