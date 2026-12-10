import re


def join_with_shared_prefix(a, b, joiner):
    m = a
    i = 0

    # Skip the prefix of b that is shared with a.
    min_len = min(len(m), len(b))
    while i < min_len and ord(m[i]) == ord(b[i]):
        i += 1

    # ...except whitespace! We need that whitespace!
    # Move back until we hit a space or start of string
    while i > 0 and (i > len(b) or (i <= len(b) and b[i - 1] != " ")):
        i -= 1

    return a[:i] + a[i:] + joiner + b[i:]


def and_function(stack, a, b):
    return join_with_shared_prefix(a, b, " și ")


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
    return join_with_shared_prefix("de " + a, b, " până ")


def parenthetical_function(stack, a, b):
    """
    Formats a string with a parenthetical note, with a special case for 'precipitații mixte'.

    Args:
        a (str): The main string.
        b (str): The parenthetical note.

    Returns:
        str: The formatted string.
    """
    return f"{a} ({b}{' de zăpadă)' if a == 'precipitații mixte' else ')'}"


def minutes_function(stack, time):
    """
    Converts minutes into Romanian text format.

    Args:
        min_value (int): The number of minutes.

    Returns:
        str: The formatted minutes string in Romanian.
    """
    min_value = int(time)

    if min_value < 2:
        return "1 minut"
    if min_value < 20:
        return f"{time} minute"
    return f"{time} de minute"


def title_function(stack, s):
    """
    Capitalizes the first letter of every word in the string, except for specific words or patterns.

    Args:
        string (str): The input string.

    Returns:
        str: The transformed string with appropriate capitalization.
    """

    def capitalize_word(word):
        if word in ["și", "de"] or re.search(r"in\.", word) or re.search(r"cm\.", word):
            return word
        return word[0].upper() + word[1:]

    return re.sub(r"\S+", lambda match: capitalize_word(match.group()), s)


def sentence_function(stack, s):
    s = s[0].upper() + s[1:]
    if not s.endswith("."):
        s += "."
    return s


template = {
    "clear": "senin",
    "no-precipitation": "fără precipitații",
    "mixed-precipitation": "precipitații mixte",
    "possible-mixed-precipitation": "posibile precipitații mixte",
    "possible-very-light-precipitation": "posibile precipitații foarte slabe",
    "very-light-precipitation": "precipitații foarte slabe",
    "possible-light-precipitation": "posibile precipitații slabe",
    "light-precipitation": "precipitații slabe",
    "medium-precipitation": "precipitații",
    "heavy-precipitation": "precipitații abundente",
    "possible-very-light-rain": "posibil burniță",
    "very-light-rain": "burniță",
    "possible-light-rain": "posibil ploaie ușoară",
    "light-rain": "ploaie ușoară",
    "medium-rain": "ploaie",
    "heavy-rain": "ploaie torențială",
    "possible-very-light-sleet": "posibil lapoviță",
    "very-light-sleet": "lapoviță",
    "possible-light-sleet": "posibil lapoviță",
    "light-sleet": "lapoviță",
    "medium-sleet": "lapoviță",
    "heavy-sleet": "lapoviță și ninsoare",
    "possible-very-light-snow": "posibil ninsoare slabă",
    "very-light-snow": "ninsoare slabă",
    "possible-light-snow": "posibil ninsoare slabă",
    "light-snow": "ninsoare slabă",
    "medium-snow": "ninsoare",
    "heavy-snow": "ninsoare puternică",
    "possible-thunderstorm": "posibil furtună",
    "thunderstorm": "furtună",
    "possible-medium-precipitation": "posibile precipitații",
    "possible-heavy-precipitation": "posibile precipitații abundente",
    "possible-medium-rain": "posibil ploaie",
    "possible-heavy-rain": "posibil ploaie torențială",
    "possible-medium-sleet": "posibil lapoviță",
    "possible-heavy-sleet": "posibil lapoviță și ninsoare",
    "possible-medium-snow": "posibil ninsoare",
    "possible-heavy-snow": "posibil ninsoare puternică",
    "possible-very-light-freezing-rain": "posibil burniță înghețată",
    "very-light-freezing-rain": "burniță înghețată",
    "possible-light-freezing-rain": "posibil ploaie înghețată ușoară",
    "light-freezing-rain": "ploaie înghețată ușoară",
    "possible-medium-freezing-rain": "posibil ploaie înghețată",
    "medium-freezing-rain": "ploaie înghețată",
    "possible-heavy-freezing-rain": "posibil ploaie înghețată torențială",
    "heavy-freezing-rain": "ploaie înghețată torențială",
    "light-wind": "vânt ușor",
    "medium-wind": "bate vântul",
    "heavy-wind": "vânt puternic",
    "fog": "ceață",
    "very-light-clouds": "predominant senin",
    "light-clouds": "parțial noros",
    "medium-clouds": "predominant noros",
    "heavy-clouds": "noros",
    "today-morning": "dimineață",
    "later-today-morning": "mai târziu în această dimineață",
    "today-afternoon": "după-amiază",
    "later-today-afternoon": "mai târziu în această după-amiază",
    "today-evening": "diseară",
    "later-today-evening": "mai târziu în această seară",
    "today-night": "la noapte",
    "later-today-night": "la noapte",
    "tomorrow-morning": "mâine dimineață",
    "tomorrow-afternoon": "maine după-amiază",
    "tomorrow-evening": "mâine seară",
    "tomorrow-night": "mâine noapte",
    "morning": "dimineață",
    "afternoon": "după-masă",
    "evening": "seara",
    "night": "la noapte",
    "today": "azi",
    "tomorrow": "mâine",
    "sunday": "duminică",
    "monday": "luni",
    "tuesday": "marți",
    "wednesday": "miercuri",
    "thursday": "joi",
    "friday": "vineri",
    "saturday": "sâmbătă",
    "next-sunday": "duminica viitoare",
    "next-monday": "lunea viitoare",
    "next-tuesday": "marțea viitoare",
    "next-wednesday": "miercurea viitoare",
    "next-thursday": "joia viitoare",
    "next-friday": "vinerea viitoare",
    "next-saturday": "sâmbăta viitoare",
    "minutes": minutes_function,
    "fahrenheit": "$1\u00b0F",
    "celsius": "$1\u00b0C",
    "inches": "$1 in.",
    "centimeters": "$1 cm.",
    "less-than": "mai puțin de $1",
    "and": and_function,
    "list": list_function,
    "through": through_function,
    "with": "$1, cu $2",
    "accompanied-by": "$1, cu $2",
    "range": "$1\u2013$2",
    "parenthetical": parenthetical_function,
    "for-hour": "$1 în următoarea oră",
    "starting-in": "$1, în $2",
    "stopping-in": "$1, durează $2",
    "starting-then-stopping-later": "$1 peste $2, durează $3",
    "stopping-then-starting-later": "$1, se oprește în $2, începe din nou $3 mai târziu",
    "for-day": "$1 de-a lungul zilei",
    "for-rest-of-day": "$1 în restul zilei",
    "starting": "$1, începând de $2",
    "until": "$1 până $2",
    "until-starting-again": "$1 până $2, începe din nou $3",
    "starting-continuing-until": "$1 începând de $2 și până $3",
    "during": "$1 $2",
    "for-week": "$1 pe toată durata săptămânii",
    "over-weekend": "$1 în weekend",
    "temperatures-peaking": "temperaturi ce ating un maxim de $1 $2",
    "temperatures-rising": "temperaturi ce urcă până la $1 $2",
    "temperatures-valleying": "temperaturi ce ating un minim de $1 $2",
    "temperatures-falling": "temperaturi ce coboară până la $1 $2",
    "title": title_function,
    "sentence": sentence_function,
    "next-hour-forecast-status": "prognozele pentru următoarea oră sunt $1 din cauza a $2",
    "unavailable": "indisponibil",
    "temporarily-unavailable": "temporar indisponibil",
    "partially-unavailable": "parțial indisponibil",
    "station-offline": "toate stațiile radar din apropiere sunt offline",
    "station-incomplete": "lacune în acoperirea de la stațiile radar din apropiere",
    "smoke": "fum",
    "haze": "ceață",
    "mist": "abur",
    "millimeters": "$1 mm.",
    "multiple-sentences": "$1 $2",
    "of-expected": "se așteaptă $1 de $2",
    "for-night": "$1 pe parcursul nopții",
    "intermittent": "$1 cu intermitențe",
    "occasional": "ocazional $1",
    "periods-of": "perioade cu $1",
    "tapering-off": "$1 în slăbire",
    "to": "$1 până la $2",
    "generally": "în general $1",
    "increasing": "creșterea nebulozității",
    "clearing": "înseninări",
    "becoming": "$1, apoi $2",
    "temperatures-steady": "temperaturi stabile în jur de $1",
}
