from schedule import make_ics


def test_committed_ics_is_up_to_date():
    assert make_ics.OUT.read_bytes() == make_ics.build().encode("utf-8")


def test_lines_are_folded_and_crlf():
    text = make_ics.build()
    assert text.endswith("\r\n")
    for line in text.split("\r\n"):
        assert len(line.encode("utf-8")) <= 75


def test_every_event_repeats_on_weekdays_with_alarm():
    text = make_ics.build()
    assert text.count("BEGIN:VEVENT") == len(make_ics.BLOCKS)
    weekday_blocks = [b for b in make_ics.BLOCKS if b[0] not in make_ics.DAYS]
    assert text.count("RRULE:FREQ=WEEKLY;BYDAY=MO,TU,WE,TH,FR") == len(weekday_blocks)
    assert text.count("BEGIN:VALARM") == len(make_ics.BLOCKS)


def test_spark_and_book_share_the_evening_slot_on_alternate_days():
    blocks = {b[0]: b for b in make_ics.BLOCKS}
    assert blocks["spark"][1:3] == blocks["book"][1:3]
    spark_days = set(make_ics.DAYS["spark"].split(","))
    book_days = set(make_ics.DAYS["book"].split(","))
    assert spark_days.isdisjoint(book_days)
    assert spark_days | book_days == set(make_ics.EVENINGS.split(","))
    text = make_ics.build()
    assert "RRULE:FREQ=WEEKLY;BYDAY=MO,WE" in text
    assert "RRULE:FREQ=WEEKLY;BYDAY=TU,TH" in text


def test_first_date_falls_on_a_scheduled_day():
    from datetime import date
    names = ["MO", "TU", "WE", "TH", "FR", "SA", "SU"]
    for uid, *_ in make_ics.BLOCKS:
        first = make_ics.FIRST_DATE.get(uid, make_ics.START_DATE)
        day = names[date(int(first[:4]), int(first[4:6]), int(first[6:])).weekday()]
        assert day in make_ics.DAYS.get(uid, make_ics.WEEKDAYS).split(","), uid


def _minutes(hhmm):
    return int(hhmm[:2]) * 60 + int(hhmm[2:])


def test_schedule_stays_light():
    """每天最多約 4.5 小時、最多 8 個提醒，21:00 前結束，週五晚上不排。"""
    for day in make_ics.WEEKDAYS.split(","):
        todays = [b for b in make_ics.BLOCKS
                  if day in make_ics.DAYS.get(b[0], make_ics.WEEKDAYS).split(",")]
        assert len(todays) <= 8, day
        assert sum(_minutes(e) - _minutes(s) for _, s, e, *_ in todays) <= 4 * 60 + 30, day
        assert max(_minutes(e) for _, _, e, *_ in todays) <= 21 * 60, day
        if day == "FR":
            assert all(_minutes(s) < 18 * 60 for _, s, *_ in todays)
