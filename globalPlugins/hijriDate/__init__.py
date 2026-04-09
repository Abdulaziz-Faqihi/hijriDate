import globalPluginHandler
import ui
import scriptHandler
import languageHandler
import datetime
from .hijridate import Gregorian


class GlobalPlugin(globalPluginHandler.GlobalPlugin):

    @scriptHandler.script(
        description="الإعلان عن التاريخ الهجري اليوم",
        gesture="kb:NVDA+shift+h",
    )
    def script_announceHijriDate(self, gesture):
        today = datetime.date.today()
        gregorian = Gregorian(today.year, today.month, today.day)
        hijri = gregorian.to_hijri()

        lang = languageHandler.getLanguage()[:2]
        if lang != "ar":
            lang = "en"

        day_name = hijri.day_name(lang)
        month_name = hijri.month_name(lang)
        day = hijri.day
        year = hijri.year
        notation = hijri.notation(lang)

        if lang == "ar":
            message = f"{day_name}، {day} {month_name} {year} {notation}"
        else:
            message = f"{day_name}, {day} {month_name} {year} {notation}"
        ui.message(message)
