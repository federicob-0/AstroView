from astroview import check_date, create_apod_object, check_apod_data
import pytest


def test_check_date():
    assert check_date("2017-06-28") == "2017-06-28"
    assert check_date("2008.09.25") == "2008.09.25"
    assert check_date(None) == None
    assert check_date("") == None


def test_check_date_exceptions():
    with pytest.raises(SystemExit):
        check_date("cat")
    with pytest.raises(SystemExit):
        check_date("20120410")


def test_check_apod_data():
    test_data1 = {
        "date": "1999-12-25",
        "explanation": "The Apollo 8 astronauts spent the 1968 Christmas Season orbiting the Moon, returning with striking images of both Moon and Earth from space - pictures which inspired the world. While in lunar orbit in 1994, the prospecting Clementine spacecraft also turned its cameras toward the home world and the result was this mosaic of 70 high resolution images of our planet from a cosmic perspective. The swirling clouds and dramatic colors give the Earth the appearance of a delicate, painted ornament hanging in space. Best Wishes and Seasons Greetings from Astronomy Picture Of The Day!",
        "hdurl": "https://apod.nasa.gov/apod/image/9912/earthmos_clem_big.gif",
        "media_type": "image",
        "service_version": "v1",
        "title": "An Earth Ornament",
        "url": "https://apod.nasa.gov/apod/image/9912/earthmos_clem.jpg",
    }
    test_data2 = {
        "copyright": "Roi Levi",
        "date": "2026-01-01",
        "explanation": "Cycle 25 solar maximum made 2025 a great year for aurora borealis (or aurora australis) on planet Earth. And the high level of solar activity should extend into 2026. So, while you're celebrating the arrival of the new year, check out this spectacular auroral display that erupted in starry night skies over Kirkjufell, Iceland. The awesome auroral corona, energetic curtains of light streaming from directly overhead, was witnessed during a strong geomagnetic storm triggered by intense solar activity near the March 2025 equinox. This boreal skyscape captures the evocative display in a 21 frame panoramic mosaic.",
        "hdurl": "https://apod.nasa.gov/apod/image/2601/AuroraFireworksstormRoiLevi.jpg",
        "media_type": "image",
        "service_version": "v1",
        "title": "Auroral Corona",
        "url": "https://apod.nasa.gov/apod/image/2601/AuroraFireworksstormRoiLevi1024.jpg",
    }
    assert check_apod_data(test_data1) == test_data1
    assert check_apod_data(test_data2) == test_data2


def test_check_apod_data_exceptions():
    with pytest.raises(SystemExit):
        check_apod_data("dog")
    with pytest.raises(SystemExit):
        check_apod_data(150)


def test_create_apod_object():
    apod1 = create_apod_object(
        {
            "date": "2018-10-30",
            "explanation": "The Apollo 8 astronauts spent the 1968 Christmas Season orbiting the Moon, returning with striking images of both Moon and Earth from space - pictures which inspired the world. While in lunar orbit in 1994, the prospecting Clementine spacecraft also turned its cameras toward the home world and the result was this mosaic of 70 high resolution images of our planet from a cosmic perspective. The swirling clouds and dramatic colors give the Earth the appearance of a delicate, painted ornament hanging in space. Best Wishes and Seasons Greetings from Astronomy Picture Of The Day!",
            "media_type": "image",
            "title": "Earth & Moon",
            "hdurl": "https://apod.nasa.gov/apod/image/9912/earthmos_clem_big.gif",
            "url": "https://apod.nasa.gov/apod/image/9912/earthmos_clem.jpg",
        }
    )
    assert apod1.date == "2018-10-30"
    assert apod1.title == "Earth & Moon"
    assert apod1.url == "https://apod.nasa.gov/apod/image/9912/earthmos_clem_big.gif"
    assert apod1.link == "https://apod.nasa.gov/apod/image/9912/earthmos_clem_big.gif"

    apod2 = create_apod_object(
        {
            "date": "1998-07-19",
            "explanation": "Cycle 25 solar maximum made 2025 a great year for aurora borealis (or aurora australis) on planet Earth. And the high level of solar activity should extend into 2026. So, while you're celebrating the arrival of the new year, check out this spectacular auroral display that erupted in starry night skies over Kirkjufell, Iceland. The awesome auroral corona, energetic curtains of light streaming from directly overhead, was witnessed during a strong geomagnetic storm triggered by intense solar activity near the March 2025 equinox. This boreal skyscape captures the evocative display in a 21 frame panoramic mosaic.",
            "media_type": "video",
            "title": "Earthrise",
            "thumbnail_url": "https://img.youtube.com/vi/1R5QqhPq1Ik/0.jpg",
            "url": "https://www.youtube.com/embed/1R5QqhPq1Ik?rel=0",
        }
    )
    assert apod2.date == "1998-07-19"
    assert apod2.title == "Earthrise"
    assert apod2.url == "https://img.youtube.com/vi/1R5QqhPq1Ik/0.jpg"
    assert apod2.link == "https://www.youtube.com/embed/1R5QqhPq1Ik?rel=0"


def test_create_apod_object_exceptions():
    with pytest.raises(SystemExit):
        create_apod_object("horse")
    with pytest.raises(SystemExit):
        create_apod_object([{}])
    with pytest.raises(SystemExit):
        create_apod_object(None)
