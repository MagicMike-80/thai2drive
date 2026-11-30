"""Offline tests for the student journey memory (no DB, no network)."""
import os
import sys
from datetime import datetime, timedelta, timezone

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import student_journey as sj  # noqa: E402

NOW = datetime(2026, 11, 30, 18, 0, tzinfo=timezone.utc)


def test_time_since_phrase_in_each_language():
    assert sj.time_since_phrase(NOW - timedelta(hours=3), NOW, "no") == "3 timer siden"
    assert sj.time_since_phrase(NOW - timedelta(days=2), NOW, "no") == "2 dager siden"
    assert sj.time_since_phrase(NOW - timedelta(hours=3), NOW, "en") == "3 hours ago"
    assert "ชั่วโมง" in sj.time_since_phrase(NOW - timedelta(hours=3), NOW, "th")
    assert sj.time_since_phrase(NOW - timedelta(minutes=5), NOW, "no") == "for noen minutter siden"


def test_update_records_topic_and_open_question():
    j = sj.update_journey(None, "jeg skjønner ikke vikeplikt", "Se på skiltet. Hvem kommer fra høyre?", "no", NOW)
    assert "vikeplikt" in j["topics"]
    assert j["open_question"] == "Hvem kommer fra høyre?"
    assert j["last_seen"] == NOW
    assert j["lang"] == "no"


def test_update_detects_failed_exam_and_giving_up():
    j = sj.update_journey(None, "jeg strøk på teoriprøven", "Uff. Hva husker du?", "no", NOW)
    assert j["failed_exam"] is True
    j = sj.update_journey(j, "orker ikke mer", "Ok.", "no", NOW)
    assert j["gave_up"] is True
    th = sj.update_journey(None, "สอบตก", "ok", "th", NOW)
    assert th["failed_exam"] is True


def test_topics_are_capped_and_unique():
    j = None
    for word in ["vikeplikt", "rundkjøring", "høyreregel", "skilt", "stopplengde", "forkjørsvei", "vikeplikt"]:
        j = sj.update_journey(j, f"hjelp med {word}", "ok", "no", NOW)
    assert len(j["topics"]) <= 5
    assert len(set(j["topics"])) == len(j["topics"])
    assert j["topics"][-1] == "vikeplikt"


def test_journey_never_stores_long_raw_messages():
    j = sj.update_journey(None, "x" * 1000, "y" * 1000, "no", NOW)
    assert all(len(str(v)) < 400 for v in j.values())


def test_block_contains_time_and_topic_for_returning_student():
    j = sj.update_journey(None, "hjelp med vikeplikt", "Se på skiltet. Hvem kommer fra høyre?", "no", NOW - timedelta(hours=3))
    block = sj.render_journey_block(j, NOW, "no")
    assert "3 timer siden" in block
    assert "vikeplikt" in block
    assert "Hvem kommer fra høyre?" in block


def test_block_without_journey_still_carries_behaviour_rules():
    block = sj.render_journey_block(None, NOW, "no")
    assert "resultatark" in block
    block_th = sj.render_journey_block(None, NOW, "th")
    assert "ผลสอบ" in block_th


def test_block_gives_return_agreement_rule_when_gave_up():
    j = sj.update_journey(None, "orker ikke", "ok", "no", NOW)
    block = sj.render_journey_block(j, NOW, "no")
    assert "avtale" in block.lower()


def test_block_never_invents_biography():
    for lang in ("no", "th", "en"):
        block = sj.render_journey_block(None, NOW, lang).lower()
        assert "frisør" not in block and "hairdress" not in block


def test_student_key_prefers_user_over_device():
    assert sj.student_key("u1", "d1") == "user:u1"
    assert sj.student_key(None, "d1") == "device:d1"
    assert sj.student_key(None, None) is None


def test_current_giving_up_message_triggers_return_agreement_even_for_new_student():
    block = sj.render_journey_block(None, NOW, "no", user_msg="Jeg skjønner ikke vikeplikt, og jeg orker ikke mer")
    assert "NÅ" in block
    assert "avtal" in block.lower()


def test_current_failed_exam_message_triggers_failed_rule_for_new_student():
    block = sj.render_journey_block(None, NOW, "no", user_msg="Jeg strøk i dag")
    assert "NÅ" in block
    th = sj.render_journey_block(None, NOW, "th", user_msg="สอบตก")
    assert "ตอนนี้" in th


def test_neutral_message_adds_no_current_alert():
    block = sj.render_journey_block(None, NOW, "no", user_msg="Hva er vikeplikt?")
    assert "NÅ" not in block


def test_failed_alert_forbids_result_sheet_and_gives_exact_question():
    block = sj.render_journey_block(None, NOW, "no", user_msg="Jeg strøk på teoriprøven i dag")
    assert "Hva husker du at du bommet på?" in block
    assert "Aldri nevn resultatark" in block


def test_phase_and_exam_date_are_remembered_and_rendered():
    j = sj.update_journey(None, "Jeg har oppkjøring 12. desember", "ok", "no", NOW)
    assert j["phase"] == "oppkjøring"
    assert "12. desember" in j["exam_hint"]
    block = sj.render_journey_block(j, NOW + timedelta(hours=2), "no")
    assert "oppkjøring" in block and "12. desember" in block


def test_phase_is_kept_when_later_message_has_none():
    j = sj.update_journey(None, "Jeg øver på øvelseskjøring", "ok", "no", NOW)
    j = sj.update_journey(j, "Hva er vikeplikt?", "ok", "no", NOW)
    assert j["phase"] == "øvelseskjøring"


def test_no_exam_hint_without_date():
    j = sj.update_journey(None, "Jeg har oppkjøring snart", "ok", "no", NOW)
    assert "exam_hint" not in j


def test_failed_alert_proposes_return_time():
    block = sj.render_journey_block(None, NOW, "no", user_msg="Jeg strøk")
    assert "Vi tar det først i morgen" in block
