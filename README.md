English (EN)

DigitalBreaker – by Neimetrs

Steam DRM unlocking toolkit for research and educational purposes.

---

What this repo uses

· Steamless – removes SteamStub DRM wrapper from game executables (Variant 2 / 3.0 / 3.1, x86/x64)
· Goldberg Emulator – replaces steam_api.dll / steam_api64.dll to emulate Steam client environment
· SmokeAPI – unlocks DLC by spoofing Steamworks SDK ownership responses

---

Typical workflow

1. Detect – check DRM type (SteamStub version, Denuvo, custom checks)
2. Unpack – run Steamless on the main .exe
3. Emulate – swap API DLLs with Goldberg files
4. Unlock – (optional) apply SmokeAPI for DLC content

---

Limitations

· Denuvo is NOT supported – requires separate methods
· Some games have custom Steam API checks – may need manual patching
· Online matchmaking / official servers will NOT work

---

Disclaimer

This project is for educational and archival purposes only. Use only on games you legally own.

---

Русский (RU)

DigitalBreaker – от Neimetrs

Набор инструментов для взлома DRM Steam в исследовательских и образовательных целях.

---

Что используется в репозитории

· Steamless – удаляет упаковщик SteamStub из игровых EXE-файлов (Variant 2 / 3.0 / 3.1, x86/x64)
· Goldberg Emulator – заменяет steam_api.dll / steam_api64.dll, эмулируя среду Steam
· SmokeAPI – разблокирует DLC, подделывая ответы Steamworks SDK о владении контентом

---

Типовой порядок действий

1. Определить – какой тип DRM стоит (версия SteamStub, Denuvo, кастомные проверки)
2. Распаковать – прогнать главный .exe через Steamless
3. Эмулировать – заменить API-библиотеки на файлы Goldberg
4. Разблокировать – (опционально) применить SmokeAPI для DLC

---

Ограничения

· Denuvo НЕ поддерживается – для него нужны другие методы
· Некоторые игры имеют кастомные проверки Steam API – может потребоваться ручной патч
· Онлайн-матчмейкинг и официальные серверы работать НЕ будут

---

Отказ от ответственности

Проект создан только для образовательных целей и архивации. Используйте только на играх, которые у вас есть легально.
