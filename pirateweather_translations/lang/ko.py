def join_with_shared_prefix(a, b, joiner):
    i = 0

    # Compare characters until the shared prefix is found
    while i < len(a) and i < len(b) and ord(a[i]) == ord(b[i]):
        i += 1

    # Move i back to the last space (if there is one)
    while i > 0 and ord(a[i - 1]) != 32:
        i -= 1

    # Combine the strings with the shared prefix and joiner
    return a[:i] + a[i:] + joiner + b[i:]


def and_function(stack, a, b):
    joiner = ", "
    return join_with_shared_prefix(a, b, joiner)


def list_function(stack, *items):
    # Join each item to the previous one so shared prefixes are only written once,
    # using "and" before the last item.
    result = items[0]
    for i in range(1, len(items)):
        prev = items[i - 1]
        if i == len(items) - 1:
            joined = and_function(stack, prev, items[i])
        else:
            joined = join_with_shared_prefix(prev, items[i], ", ")
        result += joined[len(prev) :]
    return result


def through_function(stack, a, b):
    return join_with_shared_prefix(a, b, "부터 ")


template = {
    "clear": "맑음",
    "no-precipitation": "강수 없음",
    "mixed-precipitation": "진눈깨비",
    "possible-mixed-precipitation": "진눈깨비 가능성",
    "possible-very-light-precipitation": "아주 약한 강수 가능성",
    "very-light-precipitation": "아주 약한 강수",
    "possible-light-precipitation": "약한 강수 가능성",
    "light-precipitation": "약한 강수",
    "medium-precipitation": "강수",
    "heavy-precipitation": "강한 강수",
    "possible-very-light-rain": "이슬비 가능성",
    "very-light-rain": "이슬비",
    "possible-light-rain": "가랑비 가능성",
    "light-rain": "약한 비",
    "medium-rain": "비",
    "heavy-rain": "강한 비",
    "possible-very-light-sleet": "아주 약한 진눈깨비 가능성",
    "very-light-sleet": "아주 약한 진눈깨비",
    "possible-light-sleet": "약한 진눈깨비 가능성",
    "light-sleet": "약한 진눈깨비",
    "medium-sleet": "진눈깨비",
    "heavy-sleet": "강한 진눈깨비",
    "possible-very-light-snow": "흩뿌리는 눈 가능성",
    "very-light-snow": "아주 약한 눈",
    "possible-light-snow": "약한 눈 가능성",
    "light-snow": "약한 눈",
    "medium-snow": "눈",
    "heavy-snow": "강한 눈",
    "possible-thunderstorm": "뇌우 가능성",
    "thunderstorm": "뇌우",
    "possible-medium-precipitation": "강수 가능성",
    "possible-heavy-precipitation": "강한 강수 가능성",
    "possible-medium-rain": "비 가능성",
    "possible-heavy-rain": "강한 비 가능성",
    "possible-medium-sleet": "진눈깨비 가능성",
    "possible-heavy-sleet": "강한 진눈깨비 가능성",
    "possible-medium-snow": "눈 가능성",
    "possible-heavy-snow": "강한 눈 가능성",
    "possible-very-light-freezing-rain": "얼어붙는 이슬비 가능성",
    "very-light-freezing-rain": "얼어붙는 이슬비",
    "possible-light-freezing-rain": "약한 얼어붙는 비 가능성",
    "light-freezing-rain": "약한 얼어붙는 비",
    "possible-medium-freezing-rain": "얼어붙는 비 가능성",
    "medium-freezing-rain": "얼어붙는 비",
    "possible-heavy-freezing-rain": "강한 얼어붙는 비 가능성",
    "heavy-freezing-rain": "강한 얼어붙는 비 가능성",
    "light-wind": "약한 바람",
    "medium-wind": "바람",
    "heavy-wind": "강한 바람",
    "fog": "안개",
    "very-light-clouds": "대체로 맑음",
    "light-clouds": "약간 흐림",
    "medium-clouds": "흐림",
    "heavy-clouds": "흐림",
    "today-morning": "오늘 아침",
    "later-today-morning": "오늘 오전",
    "today-afternoon": "오늘 오후",
    "later-today-afternoon": "오늘 오후",
    "today-evening": "오늘 저녁",
    "later-today-evening": "오늘 저녁",
    "today-night": "오늘 밤",
    "later-today-night": "오늘 밤",
    "tomorrow-morning": "내일 아침",
    "tomorrow-afternoon": "내일 오후",
    "tomorrow-evening": "내일 저녁",
    "tomorrow-night": "내일 밤",
    "morning": "아침",
    "afternoon": "오후",
    "evening": "저녁",
    "night": "밤",
    "today": "오늘",
    "tomorrow": "내일",
    "sunday": "일요일",
    "monday": "월요일",
    "tuesday": "화요일",
    "wednesday": "수요일",
    "thursday": "목요일",
    "friday": "금요일",
    "saturday": "토요일",
    "next-sunday": "다음주 일요일",
    "next-monday": "다음주 월요일",
    "next-tuesday": "다음주 화요일",
    "next-wednesday": "다음주 수요일",
    "next-thursday": "다음주 목요일",
    "next-friday": "다음주 금요일",
    "next-saturday": "다음주 토요일",
    "minutes": "$1분",
    "fahrenheit": "$1\u00b0F",
    "celsius": "$1\u00b0C",
    "inches": "$1인치",
    "centimeters": "$1cm",
    "less-than": "< $1",
    "and": and_function,
    "list": list_function,
    "through": through_function,
    "with": "$1, $2",
    "accompanied-by": "$1, $2 동반",
    "range": "$1\u2013$2",
    "parenthetical": "$1($2)",
    "for-hour": "한 시간 $1",
    "starting-in": "$2 후 $1 시작",
    "stopping-in": "$2 후 $1 멈춤",
    "starting-then-stopping-later": "$2 후 $1 시작, $3 후 멈춤",
    "stopping-then-starting-later": "$2 후 $1 멈춤, $3 후 다시 시작",
    "for-day": "온종일 $1",
    "for-rest-of-day": "남은 하루 동안 $1",
    "starting": "$2에 $1 시작",
    "until": "$2까지 $1",
    "until-starting-again": "$2까지 $1, $3 다시 시작",
    "starting-continuing-until": "$2 $1 시작, $3까지 이어짐",
    "during": "$2동안 $1",
    "for-week": "일주일 내내 $1",
    "over-weekend": "주말 내내 $1",
    "temperatures-peaking": "$2 최고기온 $1",
    "temperatures-rising": "$2 $1까지 상승",
    "temperatures-valleying": "$2 최저기온 $1",
    "temperatures-falling": "$2 $1까지 하강",
    # Korean doesn't have capitalization
    "title": "$1",
    # The period looks weird in Korean
    "sentence": "$1",
    "next-hour-forecast-status": "다음 시간 예측은 $2로 인해 $1입니다",
    "unavailable": "이용할 수 없는",
    "temporarily-unavailable": "일시적으로 사용할 수 없음",
    "partially-unavailable": "부분적으로 이용 불가",
    "station-offline": "근처 모든 레이더 스테이션이 오프라인 상태임",
    "station-incomplete": "근처 레이더 스테이션의 적용 범위에 격차가 있음",
    "smoke": "연기",
    "haze": "옅은 안개",
    "mist": "안개",
    "millimeters": "$1mm",
    "multiple-sentences": "$1 $2",
    "of-expected": "$2 $1 예상",
    "for-night": "밤새 $1",
    "intermittent": "간헐적인 $1",
    "occasional": "가끔 $1",
    "periods-of": "때때로 $1",
    "tapering-off": "$1 점차 그침",
    "to": "$1에서 $2",
    "generally": "대체로 $1",
    "increasing": "구름 증가",
    "clearing": "맑아짐",
    "becoming": "$1 후 $2",
    "temperatures-steady": "최고 기온 $1 안팎 유지",
}
